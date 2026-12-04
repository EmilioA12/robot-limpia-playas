# =============================================================================
# ROBOT LIMPIAPLAYAS - ESP B: LATAS + ESCOBILLA - PCB V8 / INTEGRACION V8.2
# MicroPython ESP32-C3 / Thonny. Guardar ESTE archivo como main.py en ESP B.
# Esta placa NO anuncia Bluetooth. Recibe las ordenes del ESP A por UART.
#
# TCS230: VCC=5V, GND=GND, S0=GND, S1=3V3, OE=GND (escala 2%).
# S2=GPIO4, S3=GPIO3, OUT mediante Q1/resistencias -> GPIO1.
# E18: marron=5V, azul=GND, negro mediante divisor -> GPIO0, activo LOW.
# Escobilla: GPIO10 -> STBY del TB2. PWMA/AIN1=3V3, AIN2=GND fijos.
# R9/R10 (0 ohmios) deben estar montadas. El GPIO no alimenta el motor.
# =============================================================================
PIN_S2, PIN_S3 = 4, 3
PIN_COLOR, PIN_IR = 1, 0
PIN_ESCOBILLA = 10
COLOR_TIMEOUT_US = 100000  # Igual que Prueba_TCS230_ESP_B.py; limite por fase.
COLOR_ESTABLE_MS = 100     # Espera NO bloqueante tras seleccionar cada filtro.
IR_REBOTE_MS = 60
EVENTO_MAX_MS = 4000        # Tiempo maximo de clasificacion mientras el IR siga ocupado.
CAL_MAX_MS = 4500
# Distancias RMS en el espacio (R/C, G/C, B/C). No son valores RGB 0..255.
COLOR_SEPARACION_MIN = 0.04
COLOR_DISTANCIA_MAX = 0.12
COLOR_MARGEN_MIN = 0.015
COLOR_C_MIN_HZ = 100.0
COLOR_LUZ_RELATIVA_MIN = 0.10
ARCHIVO_CAL = 'calibracion_latas_v8.json'
PERFIL_CAL = 'V8-ESP-B-TCS230-2pct'
DEBUG_ESTADO = True

from machine import Pin, UART, time_pulse_us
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

FILTROS = (('R', 0, 0), ('G', 1, 1), ('B', 0, 1), ('C', 1, 0))
CLAVES = ('R', 'G', 'B', 'C')


class SensorColor:
    """Tres intentos/filtro; minimo dos validos. Conserva errores de pulsos.

    Usa los tiempos del diagnostico que dio PULSOS_OK en el montaje real.
    Esperar el filtro no bloquea UART/IR: paso() retorna hasta que este listo.
    La medicion nativa de pulsos si bloquea brevemente; por eso no se usa un
    timeout de segundos. Un fallo nunca se sustituye por un cero o dato viejo.
    """
    def __init__(self):
        self.s2 = Pin(PIN_S2, Pin.OUT, value=0)
        self.s3 = Pin(PIN_S3, Pin.OUT, value=0)
        self.out = Pin(PIN_COLOR, Pin.IN)
        self.version = 0
        self.ultima = None
        self.ultimo_inicio = self.ultimo_fin = time.ticks_ms()
        self.reiniciar()

    def reiniciar(self):
        self.indice = 0
        self.parcial = {}
        self.diagnostico = {}
        self.inicio_ciclo = time.ticks_ms()
        self.elegir()

    def elegir(self):
        _, a, b = FILTROS[self.indice]
        self.s2.value(a)
        self.s3.value(b)
        self.listo = time.ticks_add(time.ticks_ms(), COLOR_ESTABLE_MS)
        self.muestras = []
        self.intentos = 0

    def pulso(self, nivel):
        # Sincronizar el comienzo para no medir media fase ya iniciada.
        inicio = time.ticks_us()
        while self.out.value() == nivel:
            if time.ticks_diff(time.ticks_us(), inicio) >= COLOR_TIMEOUT_US:
                return -3  # No aparecio la fase opuesta al sincronizar.
        # -2: no empezo el pulso; -1: no termino a tiempo (API MicroPython).
        return time_pulse_us(self.out, nivel, COLOR_TIMEOUT_US)

    def paso(self, ahora):
        if time.ticks_diff(ahora, self.listo) < 0:
            return False
        alto = self.pulso(1)
        bajo = self.pulso(0)
        valido = (alto is not None and bajo is not None and alto > 0 and bajo > 0)
        self.intentos += 1
        if valido:
            self.muestras.append(1000000.0 / (alto + bajo))
        nombre = FILTROS[self.indice][0]
        self.diagnostico[nombre] = (self.out.value(), alto, bajo, len(self.muestras))
        if self.intentos < 3:
            return False
        ordenadas = sorted(self.muestras)
        n = len(ordenadas)
        self.parcial[nombre] = (None if n < 2 else
                                (ordenadas[n // 2] + ordenadas[(n - 1) // 2]) / 2)
        self.indice += 1
        if self.indice < len(FILTROS):
            self.elegir()
            return False
        self.ultima = self.parcial
        self.version += 1
        self.ultimo_inicio = self.inicio_ciclo
        self.ultimo_fin = time.ticks_ms()
        self.indice = 0
        self.parcial = {}
        self.inicio_ciclo = self.ultimo_fin
        self.elegir()
        return True


def lectura_valida(lectura):
    return (isinstance(lectura, dict) and all(
        isinstance(lectura.get(k), (int, float)) and 0 < lectura[k] < 100000
        for k in CLAVES))


def clasificar(lectura, refs):
    """Compara proporciones RGB/C para tolerar variaciones comunes de intensidad.

    Si todos los canales se multiplican por k, R/C, G/C y B/C no cambian.
    Esto no compensa cambios de espectro, sombras parciales entre filtros ni
    una lata mal orientada. Se conserva U ante poca luz, ambiguedad o novedad.
    Las referencias antiguas contienen RGBC en Hz y siguen siendo utilizables.
    """
    if not lectura_valida(lectura):
        return 'SIN_PULSOS'
    a, b = refs['A'], refs['B']
    if not lectura_valida(a) or not lectura_valida(b):
        return 'SIN_CAL'
    def proporcion(x):
        return tuple(x[k] / x['C'] for k in ('R', 'G', 'B'))

    def distancia(x, y):
        return (sum((x[i] - y[i]) ** 2 for i in range(3)) / 3) ** 0.5

    x, pa, pb = proporcion(lectura), proporcion(a), proporcion(b)
    separacion = distancia(pa, pb)
    if separacion < COLOR_SEPARACION_MIN:
        return 'REF_PARECIDAS'
    da, db = distancia(x, pa), distancia(x, pb)
    candidata = a if da < db else b
    if lectura['C'] < max(COLOR_C_MIN_HZ, candidata['C'] * COLOR_LUZ_RELATIVA_MIN):
        return 'SIN_LUZ'
    # El radio depende tambien de la separacion real entre las dos referencias.
    radio = min(COLOR_DISTANCIA_MAX, separacion * 0.45)
    margen = max(COLOR_MARGEN_MIN, separacion * 0.15)
    if min(da, db) > radio or abs(da - db) < margen:
        return 'DUDOSO'
    return 'A' if da < db else 'B'


class ConteoLatas:
    """Un objeto por transicion de IR libre->ocupado; esperar liberacion."""
    def __init__(self, nivel=1):
        ahora = time.ticks_ms()
        self.candidato = nivel
        self.estable = 1
        self.desde = ahora
        self.armado = True
        self.pendiente = None
        self.conteos = {'TOTAL': 0, 'A': 0, 'B': 0, 'U': 0}
        self.ultima = '-'
        self.ultimo_motivo = '-'
        self.motivo_pendiente = 'SIN_LECTURA'

    def reset(self):
        self.conteos = {'TOTAL': 0, 'A': 0, 'B': 0, 'U': 0}
        self.pendiente = None
        self.armado = self.estable == 1
        self.ultima = self.ultimo_motivo = '-'
        self.motivo_pendiente = 'SIN_LECTURA'

    def suspender(self):
        self.pendiente = None
        self.armado = False

    def terminar(self, tipo):
        if self.pendiente is None:
            return
        categoria = tipo if tipo in ('A', 'B') else 'U'
        self.conteos[categoria] += 1
        self.ultima = categoria
        self.ultimo_motivo = 'OK' if categoria in ('A', 'B') else self.motivo_pendiente
        self.pendiente = None
        print('LATA:', categoria, self.conteos, 'MOTIVO:', self.ultimo_motivo)

    def paso(self, nivel, ahora, suspendido=False):
        if suspendido:
            self.suspender()
        if nivel != self.candidato:
            self.candidato = nivel
            self.desde = ahora
        elif nivel != self.estable and time.ticks_diff(ahora, self.desde) >= IR_REBOTE_MS:
            self.estable = nivel
            if nivel == 0:
                if self.armado and not suspendido:
                    self.conteos['TOTAL'] += 1
                    self.pendiente = ahora
                    self.armado = False
                    self.motivo_pendiente = 'SIN_LECTURA'
            else:
                self.terminar('U')
                self.armado = not suspendido
        # Tras CAL o RESET, una lata que ya estaba delante no se cuenta de nuevo.
        if not suspendido and self.estable == 1:
            self.armado = True
        if self.pendiente is not None and time.ticks_diff(ahora, self.pendiente) > EVENTO_MAX_MS:
            self.terminar('U')

    def nueva_lectura(self, lectura, inicio, refs):
        if (self.pendiente is not None and self.estable == 0
                and time.ticks_diff(inicio, self.pendiente) >= 0):
            resultado = clasificar(lectura, refs)
            self.motivo_pendiente = resultado
            if resultado in ('A', 'B'):
                self.terminar(resultado)
            # Si no es concluyente, permitir otro ciclo hasta liberar IR o vencer plazo.


class RobotB:
    def __init__(self, enlace=None, color=None, consola=True):
        self.motor = Pin(PIN_ESCOBILLA, Pin.OUT, value=0)
        self.ir = Pin(PIN_IR, Pin.IN)
        self.color = color if color is not None else SensorColor()
        self.contador = ConteoLatas(self.ir.value())
        self.enlace = enlace if enlace is not None else EnlaceUART()
        self.sesion = nueva_sesion()
        self.sesion_a = ''
        self.seq_a = None
        self.numero = 0
        self.armado = False
        ahora = time.ticks_ms()
        self.ultimo_latido = time.ticks_add(ahora, -10000)
        self.ultimo_estado = time.ticks_add(ahora, -1000)
        self.ultimo_log = ahora
        self.manual_hasta = ahora
        self.manual = 0
        self.orden_motor = 0
        self.refs = {'A': None, 'B': None}
        self.tipo = 'SIN_CAL'
        self.cal = None
        self.cache_ops = []
        self.leer_calibracion()
        self.consola = ConsolaUSB(self.comando_usb) if consola else None

    def leer_calibracion(self):
        try:
            with open(ARCHIVO_CAL) as archivo:
                dato = json.load(archivo)
            if dato.get('perfil') != PERFIL_CAL:
                return
            for k in ('A', 'B'):
                if lectura_valida(dato['refs'].get(k)):
                    self.refs[k] = dato['refs'][k]
        except (OSError, ValueError, KeyError, TypeError):
            pass

    def guardar_calibracion(self):
        try:
            import os
            temporal = ARCHIVO_CAL + '.tmp'
            with open(temporal, 'w') as archivo:
                json.dump({'perfil': PERFIL_CAL, 'refs': self.refs}, archivo)
            os.rename(temporal, ARCHIVO_CAL)
            return True
        except OSError:
            return False

    def enviar(self, tipo, campos=None, reemplazable=False):
        self.numero = (self.numero + 1) & 0x3FFFFFFF
        dato = {'v': 1, 'src': 'B', 'sid': self.sesion, 'n': self.numero, 'k': tipo}
        if campos:
            dato.update(campos)
        return self.enlace.enviar(dato, reemplazable)

    def ack(self, op, status, msg=''):
        self.enviar('ACK', {'to': op['a'], 'id': op['id'], 'status': status, 'msg': msg})

    def terminar_op(self, op, status, msg):
        op['status'], op['msg'] = status, msg
        self.ack(op, status, msg)
        # El ESP B tambien se prueba solo por USB: un ACK UART no se ve en Thonny.
        print('RESULTADO', op.get('op', 'OPERACION'), status, msg)

    def iniciar_cal(self, tipo, op, ahora):
        op.setdefault('op', 'CAL_' + tipo)
        self.motor.value(0)
        self.orden_motor = self.manual = 0
        self.contador.terminar('U')
        self.contador.suspender()
        self.color.reiniciar()
        self.cal = {'tipo': tipo, 'op': op, 'muestras': [], 'inicio': ahora}
        print('CALIBRANDO', tipo, ': mantener la lata inmovil frente al TCS230.')

    def procesar_operacion(self, dato, ahora):
        identificador, nombre = dato.get('id'), dato.get('op')
        if not isinstance(identificador, int) or not 0 <= identificador <= 0x3FFFFFFF:
            return
        if nombre not in ('CAL_A', 'CAL_B', 'RESET'):
            return
        for previa in self.cache_ops:
            if previa['a'] == self.sesion_a and previa['id'] == identificador:
                # Reenviar el resultado; nunca repetir una calibracion o RESET.
                self.ack(previa, previa['status'], previa['msg'])
                return
        op = {'a': self.sesion_a, 'id': identificador, 'status': 'RUN', 'msg': ''}
        self.cache_ops.append(op)
        if len(self.cache_ops) > 8:
            self.cache_ops.pop(0)
        if self.cal is not None:
            self.terminar_op(op, 'ERR', 'OCUPADO')
        elif nombre == 'RESET':
            self.contador.reset()
            self.terminar_op(op, 'OK', 'CONTEOS_CERO')
        else:
            self.iniciar_cal(nombre[-1], op, ahora)

    def recibir_a(self, dato, ahora):
        if (dato.get('src') != 'A' or dato.get('to') != self.sesion
                or not isinstance(dato.get('sid'), str) or not isinstance(dato.get('n'), int)):
            return
        sid, n = dato['sid'], dato['n']
        if not sid or len(sid) > 32 or not 0 <= n <= 0x3FFFFFFF:
            return
        if dato.get('k') == 'H':
            orden = dato.get('b')
            if orden not in (0, 1):
                return
            if sid != self.sesion_a:
                self.motor.value(0)
                self.orden_motor = self.manual = 0
                self.sesion_a = sid
                self.seq_a = None
                self.armado = False
                if self.cal is not None:
                    self.cal = None
                    self.contador.suspender()
                self.cache_ops = []
                print('UART: nueva sesion ESP A. Se necesita primero orden OFF.')
            if not secuencia_nueva(n, self.seq_a):
                return
            self.seq_a = n
            self.ultimo_latido = ahora
            if orden == 0:
                self.armado = True
            self.orden_motor = int(bool(orden and self.armado and self.cal is None))
            self.manual = 0
        elif (dato.get('k') == 'OP' and sid == self.sesion_a and self.armado
              and time.ticks_diff(ahora, self.ultimo_latido) < 1500 and secuencia_nueva(n, self.seq_a)):
            self.seq_a = n
            self.procesar_operacion(dato, ahora)

    def actualizar_motor(self, ahora):
        if time.ticks_diff(ahora, self.ultimo_latido) >= 1500:
            self.armado = False
            self.orden_motor = 0
        por_uart = self.armado and time.ticks_diff(ahora, self.ultimo_latido) < 1500
        por_usb = self.manual and time.ticks_diff(self.manual_hasta, ahora) > 0 and not por_uart
        self.motor.value(int(bool(self.cal is None and ((por_uart and self.orden_motor) or por_usb))))

    def nueva_lectura(self, ahora):
        lectura = self.color.ultima
        self.tipo = clasificar(lectura, self.refs)
        if self.cal is not None:
            if lectura_valida(lectura) and time.ticks_diff(self.color.ultimo_inicio, self.cal['inicio']) >= 0:
                self.cal['muestras'].append(lectura.copy())
            if len(self.cal['muestras']) >= 3:
                tipo, op = self.cal['tipo'], self.cal['op']
                self.refs[tipo] = {k: sorted(m[k] for m in self.cal['muestras'])[1] for k in CLAVES}
                guardada = self.guardar_calibracion()
                self.cal = None
                self.contador.suspender()
                self.terminar_op(op, 'OK', 'CAL_' + tipo + ('_GUARDADA' if guardada else '_SOLO_RAM'))
                print('CALIBRACION', tipo, self.refs[tipo], 'FLASH' if guardada else 'SOLO RAM')
        else:
            self.contador.nueva_lectura(lectura, self.color.ultimo_inicio, self.refs)

    def estado(self, imprimir=False):
        d = self.contador.conteos
        frecuencias = self.color.ultima or {}
        dato = {'a': self.sesion_a, 'ready': int(self.armado), 'total': d['TOTAL'],
                'ca': d['A'], 'cb': d['B'], 'cu': d['U'], 'ir': 1 - self.contador.estable,
                'br': self.motor.value(), 'tipo': self.tipo,
                 'ult': self.contador.ultima, 'mot': self.contador.ultimo_motivo,
                'cal': self.cal['tipo'] if self.cal else '-', 'pend': int(self.contador.pendiente is not None),
                'refs': int(self.refs['A'] is not None) + 2 * int(self.refs['B'] is not None),
                'f': {k: frecuencias.get(k) for k in CLAVES}}
        self.enviar('S', dato, True)
        if imprimir:
            print('IR=%d BR=%d TOTAL=%d A=%d B=%d U=%d TIPO=%s CAL=%s REFS=%d F=%s' % (
                dato['ir'], dato['br'], d['TOTAL'], d['A'], d['B'], d['U'], self.tipo,
                dato['cal'], dato['refs'], dato['f']))
            print('ULT=%s MOT=%s PEND=%d' % (dato['ult'], dato['mot'], dato['pend']))
            if not lectura_valida(frecuencias):
                diagnostico = getattr(self.color, 'diagnostico', {})
                if diagnostico:
                    print('COLOR_DIAG (GPIO1, alto_us, bajo_us, muestras_validas):', diagnostico)

    def comando_usb(self, texto):
        # Prueba local: B:1 dura 3 segundos si A no esta mandando latidos.
        s = texto.strip().upper()
        ahora = time.ticks_ms()
        if s in ('STOP', 'B:0', 'OFF'):
            self.manual = self.orden_motor = 0
            self.armado = False
            self.motor.value(0)
        elif s in ('B:1', 'ON'):
            if self.armado and time.ticks_diff(ahora, self.ultimo_latido) < 1500:
                print('ESP A tiene el control. Usar su app o su consola.')
            else:
                self.manual = 1
                self.manual_hasta = time.ticks_add(ahora, 3000)
        elif s in ('CAL:A', 'CAL:B', 'RESET'):
            if self.armado and time.ticks_diff(ahora, self.ultimo_latido) < 1500:
                print('ESP A tiene el control. Enviar la orden desde A.')
                return
            if self.cal is not None:
                print('Calibracion ocupada.')
                return
            if s == 'RESET':
                self.contador.reset()
                print('CONTEOS_EN_CERO; referencias A/B conservadas.')
            else:
                op = {'a': 'USB', 'id': 0, 'status': 'RUN', 'msg': ''}
                self.iniciar_cal(s[-1], op, ahora)
        elif s == 'INFO':
            self.estado(True)
            print('Calibraciones A/B:', self.refs)
        else:
            print('ESP B: INFO; B:1; B:0; CAL:A; CAL:B; RESET; STOP;')

    def paso(self):
        ahora = time.ticks_ms()
        for dato in self.enlace.recibir():
            self.recibir_a(dato, ahora)
        if self.consola:
            self.consola.atender()
        self.actualizar_motor(ahora)
        self.contador.paso(self.ir.value(), ahora, self.cal is not None)
        if self.color.paso(ahora):
            self.nueva_lectura(time.ticks_ms())
        ahora = time.ticks_ms()
        # Se vuelve a comprobar despues de cualquier medicion de pulsos.
        self.actualizar_motor(ahora)
        if self.cal is not None and time.ticks_diff(ahora, self.cal['inicio']) >= CAL_MAX_MS:
            op = self.cal['op']
            self.cal = None
            self.contador.suspender()
            self.terminar_op(op, 'ERR', 'CAL_SIN_LECTURAS')
        if time.ticks_diff(ahora, self.ultimo_estado) >= 400:
            self.estado(False)
            self.ultimo_estado = ahora
        self.enlace.atender_tx()
        if DEBUG_ESTADO and time.ticks_diff(ahora, self.ultimo_log) >= 1500:
            self.estado(True)
            self.ultimo_log = ahora

    def ejecutar(self):
        print('\nESP B / PCB V8 / INTEGRACION V8.2 | SIN Bluetooth | UART1 TX21 / RX20')
        print('Color S2=4 S3=3 OUT=1 | IR=0 | Escobilla STBY=10')
        print('Color: timeout_us=%d; estabilizacion_ms=%d; 3 intentos/filtro.' % (
            COLOR_TIMEOUT_US, COLOR_ESTABLE_MS))
        print('COLOR_DIAG: -3 sin fase opuesta; -2 sin inicio; -1 sin final del pulso.')
        print('Clasificacion RGB/C; U=desconocida; ULT=ultima categoria contada.')
        print('Calibraciones A/B:', self.refs)
        faltantes = [k for k in ('A', 'B') if self.refs[k] is None]
        if faltantes:
            print('FALTA_CALIBRAR:', ', '.join(faltantes))
        print('Esperando ESP A. INFO; muestra sensores en Thonny.')
        while True:
            self.paso()
            time.sleep_ms(2)

    def cerrar(self):
        self.orden_motor = self.manual = 0
        self.motor.value(0)


if __name__ == '__main__':
    robot = None
    try:
        robot = RobotB()
        robot.ejecutar()
    except KeyboardInterrupt:
        print('ESP B detenido desde Thonny.')
    finally:
        Pin(PIN_ESCOBILLA, Pin.OUT, value=0)
        print('Escobilla apagada.')
