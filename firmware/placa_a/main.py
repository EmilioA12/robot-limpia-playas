# =============================================================================
# ROBOT LIMPIAPLAYAS - ESP A: TRACCION + BLE - PCB V8 / INTEGRACION V8.2
# MicroPython ESP32-C3 / Thonny. Guardar ESTE archivo como main.py en ESP A.
# ESP B lleva el OTRO main.py. No hacen falta librerias externas.
#
# APP: Arduino Bluetooth Control de BroxCode, modo BLE, HM-10 FFE0 / FFE1.
# Conserva el protocolo V6.1: D:F; D:B; D:L; D:R; D:FL; D:FR; D:BL; D:BR;
# Centro: S;   Escobilla: B:1; / B:0;   Velocidad: V:55;
# CAL:A; / CAL:B; / RESET; / INFO; / STOP; tambien funcionan desde Thonny.
# Las consignas cambian suavemente; no es un regulador de corriente ni de RPM.
# =============================================================================

# ---------------- CONFIGURACION QUE PUEDE AJUSTAR EL EQUIPO --------------------
NOMBRE_BLE = 'PLAYA-C3-A'
TRACCION_VALIDADA = False  # Falta confirmar corrientes de los 33GB-520-18.7F a 12 V.
# Poner True solo al validar el driver con esos motores. La bandera no limita
# corriente. El telefono, sensores, conteo y escobilla funcionan con False.
PINES_IZQ = (0, 1, 3)       # AIN1, AIN2, PWMA. VCC del TB = 3.3 V.
PINES_DER = (5, 6, 10)      # BIN1, BIN2, PWMB.
PIN_STBY = 4               # A:R2 10k a GND ya esta en la PCB.
INVERTIR_IZQ = False
INVERTIR_DER = False
VELOCIDAD_INICIAL = 0.55    # Consigna maxima inicial: 55 %.
GANANCIA_GIRO = 0.75
ZONA_MUERTA = 0.08
ACELERACION = 0.85         # Consigna / segundo.
DECELERACION = 1.80
PWM_HZ = 20000
PAD_TIMEOUT_MS = 600       # El joystick D: debe repetir cada 80-100 ms al sostenerlo.
FLECHAS_TIMEOUT_MS = 350
JOY_TIMEOUT_MS = 800
JOY_RANGO = 100.0          # Para J:x,y y JSON {x,y}; DroidPad ya viene en -1..1.
SIGNO_Y = 1
DEBUG_RX = True
BLE_UN_MENSAJE_POR_ESCRITURA = True
# Los numeros 1/2/3/4 del formulario original no tenian orientacion confirmada.
# Dejar vacio y usar D:F, etc. Si se mide la correspondencia se puede completar.
MAPA_NUMEROS = {}          # Ejemplo, solo si se comprobo: {'1': 'F', ...}.

from machine import Pin, PWM, UART
import time
import sys
try:
    import json
except ImportError:
    import ujson as json
try:
    import select
except ImportError:
    import uselect as select
import bluetooth

# -----------------------------------------------------------------------------
# ENLACE ENTRE PLACAS: UART1, 115200 bit/s, TX=GPIO21, RX=GPIO20, GND comun.
# Trama: @JSON*CRC16\n. CRC descarta ruido, no es cifrado/autenticacion.
# La cola de transmision conserva escrituras parciales; nunca bloquea esperando RX.
# -----------------------------------------------------------------------------
class EnlaceUART:
    MAX_TRAMA = 768

    def __init__(self, puerto=None):
        self.uart = puerto if puerto is not None else UART(
            1, baudrate=115200, tx=Pin(21), rx=Pin(20),
            rxbuf=2048, txbuf=1024, timeout=0, timeout_char=0)
        self.rx = bytearray()
        self.capturando = False
        self.tx = []
        self.actual = None
        self.posicion = 0
        self.errores = 0

    @staticmethod
    def crc(datos):
        valor = 0xFFFF
        for b in datos:
            valor ^= b << 8
            for _ in range(8):
                valor = ((valor << 1) ^ 0x1021) & 0xFFFF if valor & 0x8000 else (valor << 1) & 0xFFFF
        return valor

    def enviar(self, dato, reemplazable=False):
        cuerpo = json.dumps(dato).encode()
        if len(cuerpo) > self.MAX_TRAMA - 8:
            raise ValueError('Paquete UART demasiado largo')
        trama = b'@' + cuerpo + b'*%04X\n' % self.crc(cuerpo)
        if reemplazable:
            # Sustituir el estado/latido en espera, no uno a medio transmitir.
            self.tx = [x for x in self.tx if not x[1]]
        if len(self.tx) >= 12:
            return False
        self.tx.append((trama, reemplazable))
        return True

    def atender_tx(self):
        if self.actual is None and self.tx:
            self.actual = self.tx.pop(0)[0]
            self.posicion = 0
        if self.actual is not None:
            try:
                n = self.uart.write(self.actual[self.posicion:])
                if n:
                    self.posicion += n
                if self.posicion >= len(self.actual):
                    self.actual = None
            except OSError:
                self.errores += 1

    def recibir(self):
        salida = []
        cantidad = self.uart.any()
        datos = self.uart.read(512) if cantidad else None
        for b in datos or b'':
            if b == 64:  # '@': resincronizar, incluso tras un arranque a mitad de trama.
                self.rx = bytearray()
                self.capturando = True
            elif self.capturando and b == 10:
                try:
                    cuerpo, comprobacion = bytes(self.rx).rsplit(b'*', 1)
                    if len(comprobacion) != 4 or self.crc(cuerpo) != int(comprobacion, 16):
                        raise ValueError('CRC')
                    objeto = json.loads(cuerpo)
                    if not isinstance(objeto, dict) or objeto.get('v') != 1:
                        raise ValueError('Version')
                    salida.append(objeto)
                except (ValueError, TypeError, UnicodeError):
                    self.errores += 1
                self.capturando = False
                self.rx = bytearray()
            elif self.capturando:
                if len(self.rx) < self.MAX_TRAMA:
                    self.rx.append(b)
                else:
                    self.capturando = False
                    self.rx = bytearray()
                    self.errores += 1
        return salida


def nueva_sesion():
    # Cambia en cada arranque: un mensaje viejo no reactiva la escobilla.
    try:
        import os
        return ''.join('%02x' % x for x in os.urandom(6))
    except (ImportError, AttributeError, OSError):
        return '%x' % time.ticks_us()


def secuencia_nueva(nueva, anterior):
    return anterior is None or 0 < ((nueva - anterior) & 0x3FFFFFFF) < 0x20000000


def limitar(v, minimo=-1.0, maximo=1.0):
    return max(minimo, min(maximo, v))


def numero(texto):
    v = float(texto)
    if v != v or abs(v) > 100000:
        raise ValueError('Numero no finito/fuera de rango')
    return v


class ConsolaUSB:
    """Recibe texto por Thonny sin interrumpir el bucle de control."""
    def __init__(self, funcion):
        self.funcion = funcion
        self.buf = ''
        self.poll = select.poll()
        self.poll.register(sys.stdin, select.POLLIN)

    def atender(self):
        for _ in range(64):
            if not self.poll.poll(0):
                break
            c = sys.stdin.read(1)
            if not c:
                break
            if c in '\r\n;':
                if self.buf:
                    self.funcion(self.buf)
                self.buf = ''
            else:
                self.buf += c
                if len(self.buf) > 256:
                    self.buf = ''

# -------------------------- CONDUCCION DIFERENCIAL ----------------------------
def zona_muerta(v):
    v = limitar(v)
    if abs(v) <= ZONA_MUERTA:
        return 0.0
    return (1 if v > 0 else -1) * (abs(v) - ZONA_MUERTA) / (1 - ZONA_MUERTA)


def mezclar(x, y, limite):
    x, y = zona_muerta(x) * GANANCIA_GIRO, zona_muerta(y)
    izquierda, derecha = y + x, y - x
    escala = max(1.0, abs(izquierda), abs(derecha))
    return izquierda / escala * limite, derecha / escala * limite


class MotorSuave:
    """PWM con aceleracion, desaceleracion y paso por cero al invertir."""
    def __init__(self, pines, invertir=False):
        self.in1 = Pin(pines[0], Pin.OUT, value=0)
        self.in2 = Pin(pines[1], Pin.OUT, value=0)
        salida = Pin(pines[2], Pin.OUT, value=0)
        try:
            self.pwm = PWM(salida, freq=PWM_HZ, duty_u16=0)
        except TypeError:
            self.pwm = PWM(salida, freq=PWM_HZ, duty=0)
        self.u16 = hasattr(self.pwm, 'duty_u16')
        self.invertir = invertir
        self.actual = 0.0
        self.signo_hw = None
        self.pausa_hasta = time.ticks_ms()
        self.escribir(0)

    def duty(self, valor):
        if self.u16:
            self.pwm.duty_u16(int(limitar(valor, 0, 1) * 65535))
        else:
            self.pwm.duty(int(limitar(valor, 0, 1) * 1023))

    def escribir(self, valor):
        valor = -valor if self.invertir else valor
        signo = 0 if abs(valor) < 0.00001 else (1 if valor > 0 else -1)
        if signo != self.signo_hw:
            self.duty(0)
            self.in1.value(1 if signo > 0 else 0)
            self.in2.value(1 if signo < 0 else 0)
            self.signo_hw = signo
        # TB6612: IN1=IN2=0 y PWM=1 significa salida libre (alta impedancia).
        self.duty(1 if signo == 0 else abs(valor))

    def detener(self):
        self.actual = 0.0
        self.pausa_hasta = time.ticks_ms()
        self.escribir(0)

    def actualizar(self, objetivo, dt, ahora):
        if time.ticks_diff(ahora, self.pausa_hasta) < 0:
            self.escribir(0)
            return
        if objetivo * self.actual < 0:
            objetivo = 0.0
        tasa = ACELERACION if abs(objetivo) > abs(self.actual) else DECELERACION
        paso = tasa * dt
        anterior = self.actual
        self.actual = min(objetivo, anterior + paso) if objetivo > anterior else max(objetivo, anterior - paso)
        if self.actual == 0 and anterior != 0:
            self.pausa_hasta = time.ticks_add(ahora, 50)
        self.escribir(self.actual)


class EnlaceBLE:
    """Un solo telefono conectado. Cola RX limitada y notificaciones <=20 bytes."""
    def __init__(self, nombre):
        # Todos los atributos existen ANTES de activar interrupciones.
        self.conn = None
        self.paquetes = []
        self.tx = []
        self.reiniciar_control = False
        self.overflow = False
        self.reanunciar = False
        self.ultimo_envio = time.ticks_ms()
        self.ble = bluetooth.BLE()
        self.ble.active(True)
        self.ble.config(gap_name=nombre)
        banderas = bluetooth.FLAG_READ | bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE | bluetooth.FLAG_NOTIFY
        servicio = (bluetooth.UUID(0xFFE0), ((bluetooth.UUID(0xFFE1), banderas),))
        ((self.handle,),) = self.ble.gatts_register_services((servicio,))
        self.ble.gatts_set_buffer(self.handle, 256, True)
        n = nombre.encode()
        self.anuncio = b'\x02\x01\x06\x03\x03\xe0\xff' + bytes((len(n) + 1, 9)) + n
        self.ble.irq(self.irq)
        self.anunciar()

    def anunciar(self):
        self.ble.gap_advertise(100000, adv_data=self.anuncio)

    def irq(self, evento, datos):
        if evento == 1:
            if self.conn is not None:
                self.ble.gap_disconnect(datos[0])
                return
            self.conn = datos[0]
            self.paquetes = []
            self.tx = []
            self.reiniciar_control = True
        elif evento == 2 and datos[0] == self.conn:
            self.conn = None
            self.paquetes = []
            self.tx = []
            self.reiniciar_control = True
            self.reanunciar = True
        elif evento == 3 and datos[0] == self.conn and datos[1] == self.handle:
            datos_rx = bytes(self.ble.gatts_read(self.handle))
            if len(self.paquetes) < 24:
                self.paquetes.append(datos_rx)
            else:
                self.overflow = True

    def poner(self, lineas):
        if self.conn is None:
            return
        # Cada instantanea reemplaza la anterior, evita datos atrasados.
        self.tx = [(s + '\n').encode() for s in lineas if len((s + '\n').encode()) <= 20]

    def atender(self, ahora):
        if self.reanunciar:
            self.reanunciar = False
            self.anunciar()
        if self.conn is not None and self.tx and time.ticks_diff(ahora, self.ultimo_envio) >= 25:
            try:
                self.ble.gatts_notify(self.conn, self.handle, self.tx[0])
                self.tx.pop(0)
                self.ultimo_envio = ahora
            except OSError:
                pass

    def cerrar(self):
        try:
            self.ble.gap_advertise(None)
            self.ble.active(False)
        except OSError:
            pass


class RobotA:
    """Control local de ruedas y puente entre el telefono y la placa B."""
    def __init__(self, enlace=None, radio=None, consola=True):
        self.stby = Pin(PIN_STBY, Pin.OUT, value=0)
        self.izq = MotorSuave(PINES_IZQ, INVERTIR_IZQ)
        self.der = MotorSuave(PINES_DER, INVERTIR_DER)
        self.enlace = enlace if enlace is not None else EnlaceUART()
        self.sesion = nueva_sesion()
        self.numero = 0
        self.sesion_b = None
        self.seq_b = None
        self.estado_b = {}
        ahora = time.ticks_ms()
        self.ultimo_b = time.ticks_add(ahora, -10000)
        self.ultimo_latido = time.ticks_add(ahora, -1000)
        self.ultimo_control = ahora
        self.ultimo_estado = ahora
        self.ultimo_log = time.ticks_add(ahora, -1000)
        self.ultima_orden = ahora
        self.ultima_x = self.ultima_y = ahora
        self.x = self.y = 0.0
        self.modo = 'pad'
        self.limite = VELOCIDAD_INICIAL
        self.escobilla_deseada = 0
        self.mensaje = 'INICIO'
        self.operacion = None
        self.siguiente_op = 0
        self.cal_bloqueada = False
        self.usb_hasta = ahora
        self.buf_ble = ''
        self.ultimo_fragmento = ahora
        self.bt = radio if radio is not None else EnlaceBLE(NOMBRE_BLE)
        self.consola = ConsolaUSB(lambda s: self.comando(s, 'USB')) if consola else None

    def b_listo(self, ahora=None):
        ahora = time.ticks_ms() if ahora is None else ahora
        return (self.sesion_b is not None and time.ticks_diff(ahora, self.ultimo_b) < 1800
                and self.estado_b.get('a') == self.sesion and self.estado_b.get('ready') == 1)

    def enviar_b(self, tipo, campos=None, reemplazable=False):
        if self.sesion_b is None:
            return False
        self.numero = (self.numero + 1) & 0x3FFFFFFF
        dato = {'v': 1, 'src': 'A', 'sid': self.sesion, 'to': self.sesion_b, 'n': self.numero, 'k': tipo}
        if campos:
            dato.update(campos)
        return self.enlace.enviar(dato, reemplazable)

    def latido(self, ahora, forzar=False):
        if forzar or time.ticks_diff(ahora, self.ultimo_latido) >= 200:
            # Desde USB se puede probar sin un telefono, durante una ventana finita.
            operador = self.bt.conn is not None or time.ticks_diff(self.usb_hasta, ahora) > 0
            orden = int(bool(self.escobilla_deseada and operador and self.b_listo(ahora) and not self.cal_bloqueada))
            self.enviar_b('H', {'b': orden}, True)
            self.ultimo_latido = ahora

    def detener_llantas(self, inmediato=False):
        self.x = self.y = 0.0
        self.modo = 'pad'
        if inmediato:
            self.stby.value(0)
            self.izq.detener()
            self.der.detener()

    def parar(self):
        self.detener_llantas(True)
        self.escobilla_deseada = 0
        self.latido(time.ticks_ms(), True)

    def recibir_b(self, dato, ahora):
        if dato.get('src') != 'B' or not isinstance(dato.get('sid'), str):
            return
        tipo = dato.get('k')
        if tipo == 'S':
            nueva = dato['sid'] != self.sesion_b
            if nueva:
                self.sesion_b = dato['sid']
                self.seq_b = None
                self.escobilla_deseada = 0
                self.operacion = None
                self.cal_bloqueada = False
                print('UART: ESP B detectado/reiniciado; escobilla apagada.')
            n = dato.get('n')
            if not isinstance(n, int) or not secuencia_nueva(n, self.seq_b):
                return
            self.seq_b = n
            self.estado_b = dato
            self.ultimo_b = ahora
            if nueva:
                self.latido(ahora, True)
        elif (tipo == 'ACK' and dato['sid'] == self.sesion_b and dato.get('to') == self.sesion
              and self.operacion is not None and dato.get('id') == self.operacion['id']):
            if dato.get('status') == 'RUN':
                return
            es_cal = self.operacion['op'].startswith('CAL_')
            self.mensaje = self.operacion['op'] + '_' + str(dato.get('status', 'ERR'))
            print('ESP B:', self.operacion['op'], dato.get('status'), dato.get('msg', ''))
            self.operacion = None
            self.cal_bloqueada = False
            if es_cal:
                self.detener_llantas(True)

    def pedir_operacion(self, op, ahora):
        if not self.b_listo(ahora):
            print('ESP B no listo: revisar TX/RX cruzados y GND.')
            return
        if self.operacion is not None:
            print('Esperar a que termine:', self.operacion['op'])
            return
        if op.startswith('CAL_'):
            self.parar()
        self.siguiente_op += 1
        self.operacion = {'id': self.siguiente_op, 'op': op, 'inicio': ahora,
                          'ultimo': time.ticks_add(ahora, -1000)}
        self.cal_bloqueada = op.startswith('CAL_')

    def actualizar_operacion(self, ahora):
        if self.operacion is None:
            return
        if time.ticks_diff(ahora, self.operacion['inicio']) > 6500:
            print('Sin respuesta a', self.operacion['op'], '; orden cancelada en A.')
            es_cal = self.operacion['op'].startswith('CAL_')
            self.operacion = None
            self.cal_bloqueada = False
            if es_cal:
                self.parar()
        elif time.ticks_diff(ahora, self.operacion['ultimo']) >= 400:
            self.enviar_b('OP', {'id': self.operacion['id'], 'op': self.operacion['op']})
            self.operacion['ultimo'] = ahora

    def mando_joystick(self, x, y, ahora):
        if self.cal_bloqueada:
            return
        self.x, self.y = limitar(x), limitar(y)
        self.modo = 'joystick'
        self.ultima_orden = ahora

    def mando_pad(self, direccion, ahora):
        vectores = {'F': (0, 1), 'B': (0, -1), 'L': (-1, 0), 'R': (1, 0),
                    'FL': (-0.6, 0.8), 'FR': (0.6, 0.8),
                    'BL': (-0.6, -0.8), 'BR': (0.6, -0.8)}
        if direccion not in vectores:
            raise ValueError('Direccion')
        if self.cal_bloqueada:
            return
        self.x, self.y = vectores[direccion]
        self.modo = 'pad'
        self.ultima_orden = ahora

    def comando(self, texto, origen='BLE'):
        s = texto.strip()
        if not s:
            return
        u = s.upper()
        ahora = time.ticks_ms()
        if origen == 'USB':
            self.usb_hasta = time.ticks_add(ahora, 10000)
        try:
            if u in MAPA_NUMEROS:
                self.mando_pad(MAPA_NUMEROS[u], ahora)
            elif s.startswith('{'):
                d = json.loads(s)
                self.mando_joystick(numero(d['x']) / JOY_RANGO, numero(d['y']) / JOY_RANGO * SIGNO_Y, ahora)
            elif u.startswith(('J:', 'JOY:', 'JOYSTICK:')):
                xy = u.split(':', 1)[1].split(',')
                if len(xy) != 2:
                    raise ValueError('Faltan X,Y')
                self.mando_joystick(numero(xy[0]) / JOY_RANGO, numero(xy[1]) / JOY_RANGO * SIGNO_Y, ahora)
            elif u in ('STOP', 'ALLSTOP'):
                self.parar()
            elif u in ('S', '0', 'D:S', 'D:0', 'CENTER', 'NEUTRAL'):
                self.detener_llantas()  # Soltar el mando NO apaga la escobilla.
            elif u.startswith('D:'):
                self.mando_pad(u[2:], ahora)
            elif u in ('B:1', 'B1', 'ON', 'B:0', 'B0', 'OFF'):
                encender = u in ('B:1', 'B1', 'ON')
                if not encender:
                    self.escobilla_deseada = 0
                elif not self.b_listo(ahora):
                    print('Escobilla sin activar: ESP B no listo.')
                elif not self.cal_bloqueada:
                    self.escobilla_deseada = 1
                self.latido(ahora, True)
            elif u.startswith('V:'):
                v = numero(u[2:])
                if not 0 <= v <= 100:
                    raise ValueError('Velocidad 0..100')
                self.limite = v / 100.0
            elif u in ('CAL:A', 'CAL:B', 'RESET'):
                self.pedir_operacion(u.replace(':', '_'), ahora)
            elif u == 'INFO':
                self.estado(True)
            elif u in ('F', 'B', 'L', 'R', 'FL', 'FR', 'BL', 'BR'):
                # Flechas antiguas: pueden combinar avance y giro al repetirse.
                if self.cal_bloqueada:
                    return
                if self.modo != 'flechas':
                    self.x = self.y = 0.0
                self.modo = 'flechas'
                if 'F' in u or 'B' in u:
                    self.y = 1.0 if 'F' in u else -1.0
                    self.ultima_y = ahora
                if 'L' in u or 'R' in u:
                    self.x = -1.0 if 'L' in u else 1.0
                    self.ultima_x = ahora
            else:
                partes = u.split(',')
                if len(partes) == 4 and partes[1] == 'JOYSTICK':
                    self.mando_joystick(numero(partes[2]), numero(partes[3]) * SIGNO_Y, ahora)
                elif len(partes) == 2 and ':' not in u:
                    self.mando_joystick(numero(partes[0]) / JOY_RANGO, numero(partes[1]) / JOY_RANGO * SIGNO_Y, ahora)
                else:
                    print('COMANDO NO RECONOCIDO:', repr(s))
        except (ValueError, KeyError, TypeError, IndexError):
            print('COMANDO INVALIDO:', repr(s))

    def recibir_ble(self, datos, ahora):
        if DEBUG_RX and time.ticks_diff(ahora, self.ultimo_log) >= 150:
            print('RX BLE', repr(datos[:100]))
            self.ultimo_log = ahora
        try:
            texto = datos.decode()
        except UnicodeError:
            self.parar()
            return
        # Misma compatibilidad que V6.1: una orden completa por escritura GATT.
        # Usar ';' permite reconstruir mensajes fragmentados sin suponer limites.
        if BLE_UN_MENSAJE_POR_ESCRITURA and not self.buf_ble and not any(c in texto for c in '\r\n;'):
            self.comando(texto)
            return
        for c in texto:
            if c in '\r\n;':
                self.comando(self.buf_ble)
                self.buf_ble = ''
            else:
                self.buf_ble += c
                if len(self.buf_ble) > 256:
                    self.buf_ble = ''
                    self.parar()
        self.ultimo_fragmento = ahora

    def controlar(self, ahora):
        if self.modo == 'flechas':
            if time.ticks_diff(ahora, self.ultima_x) > FLECHAS_TIMEOUT_MS:
                self.x = 0.0
            if time.ticks_diff(ahora, self.ultima_y) > FLECHAS_TIMEOUT_MS:
                self.y = 0.0
        else:
            limite_ms = PAD_TIMEOUT_MS if self.modo == 'pad' else JOY_TIMEOUT_MS
            if time.ticks_diff(ahora, self.ultima_orden) > limite_ms:
                self.x = self.y = 0.0
        l, r = mezclar(self.x, self.y, self.limite)
        if not TRACCION_VALIDADA or self.cal_bloqueada:
            l = r = 0.0
        dt = min(0.05, max(0, time.ticks_diff(ahora, self.ultimo_control) / 1000.0))
        self.ultimo_control = ahora
        if not TRACCION_VALIDADA:
            self.stby.value(0)
        else:
            # Deshabilitar ambos canales cuando ambas consignas llegaron a cero.
            self.stby.value(int(bool(l or r or self.izq.actual or self.der.actual)))
        self.izq.actualizar(l, dt, ahora)
        self.der.actualizar(r, dt, ahora)

    def estado(self, imprimir=False):
        d = self.estado_b
        listo = self.b_listo()
        lineas = ['TOTAL:%d' % d.get('total', 0), 'A:%d' % d.get('ca', 0),
                  'B:%d' % d.get('cb', 0), 'U:%d' % d.get('cu', 0),
                  'IR:%d' % (d.get('ir', 0) if listo else 0),
                  'BR:%d' % (d.get('br', 0) if listo else 0),
                  'VL:%d' % int(self.izq.actual * 100), 'VR:%d' % int(self.der.actual * 100),
                  'TIPO:' + (d.get('tipo', 'SIN_DATOS') if listo else 'SIN_ESP_B'),
                  'VALIDADA:%d' % TRACCION_VALIDADA, 'LINK_B:%d' % listo,
                  'CAL:' + d.get('cal', '-'), 'PEND:%d' % d.get('pend', 0),
                  'REFS:%d' % d.get('refs', 0), 'MSG:' + self.mensaje]
        lineas.extend(['ULT:' + (d.get('ult', '-') if listo else '-'),
                       'MOT:' + (d.get('mot', '-') if listo else 'SIN_ESP_B')])
        f = d.get('f', {}) if listo else {}
        for k in ('R', 'G', 'B', 'C'):
            valor = f.get(k)
            lineas.append('F%s:%s' % (k, 'ERR' if valor is None else '%.1f' % valor))
        self.bt.poner(lineas)
        if imprimir:
            print(' | '.join(lineas))

    def paso(self):
        ahora = time.ticks_ms()
        if self.bt.reiniciar_control or self.bt.overflow:
            self.parar()
            self.buf_ble = ''
            self.bt.paquetes = []
            self.bt.reiniciar_control = self.bt.overflow = False
        for _ in range(6):
            if not self.bt.paquetes:
                break
            self.recibir_ble(self.bt.paquetes.pop(0), ahora)
        if self.consola:
            self.consola.atender()
        # Un fragmento delimitado que queda incompleto se descarta, no se ejecuta.
        if self.buf_ble and time.ticks_diff(ahora, self.ultimo_fragmento) > 300:
            self.buf_ble = ''
        for dato in self.enlace.recibir():
            self.recibir_b(dato, ahora)
        operador = self.bt.conn is not None or time.ticks_diff(self.usb_hasta, ahora) > 0
        if not self.b_listo(ahora) or not operador:
            self.escobilla_deseada = 0
        self.actualizar_operacion(ahora)
        self.latido(ahora)
        self.enlace.atender_tx()
        if time.ticks_diff(ahora, self.ultimo_control) >= 10:
            self.controlar(ahora)
        if time.ticks_diff(ahora, self.ultimo_estado) >= 1000:
            self.estado(DEBUG_RX)
            self.ultimo_estado = ahora
        self.bt.atender(ahora)

    def ejecutar(self):
        print('\nESP A / PCB V8 / INTEGRACION V8.2 | BLE:', NOMBRE_BLE, '| FFE0 / FFE1')
        print('UART1 TX21 / RX20 | STBY ruedas GPIO4')
        print('TRACCION_VALIDADA =', TRACCION_VALIDADA)
        if not TRACCION_VALIDADA:
            print('Ruedas bloqueadas: falta validar corriente de motores/driver.')
        print('Comandos V6.1 conservados. INFO; muestra estado. STOP; apaga todo.')
        while True:
            self.paso()
            time.sleep_ms(2)

    def cerrar(self):
        self.parar()
        # Dar una oportunidad al ultimo B:0 antes de detener el programa.
        for _ in range(20):
            self.enlace.atender_tx()
            time.sleep_ms(3)
        self.bt.cerrar()
        self.izq.pwm.deinit()
        self.der.pwm.deinit()
        self.stby.value(0)


if __name__ == '__main__':
    robot = None
    try:
        robot = RobotA()
        robot.ejecutar()
    except KeyboardInterrupt:
        print('ESP A detenido desde Thonny.')
    finally:
        if robot is not None:
            robot.cerrar()
        else:
            Pin(PIN_STBY, Pin.OUT, value=0)
        print('Ruedas deshabilitadas; escobilla ordenada OFF.')