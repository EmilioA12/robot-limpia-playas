# Robot limpia playas · Placa A (tracción + enlace BLE)
# MicroPython v1.29 · ESP32-S3 SuperMini (firmware ESP32_GENERIC_S3)
#
# Recibe órdenes de un carácter desde la app "Arduino Bluetooth Control"
# (modo BLE, servicio UART tipo Nordic), mueve las dos orugas con el TB6612FNG
# de tracción (TB1) y reenvía por UART a la placa B las órdenes de la escobilla.
#
# Órdenes:  F adelante · B atrás · L giro izq. · R giro der. · S parar orugas
#           1–9 velocidad (20 % … 100 %) · C escobilla ON · c escobilla OFF
#           X paro total (también se ejecuta al perder la conexión BLE)

from machine import Pin, PWM, UART
from micropython import const
import bluetooth
import time

NOMBRE_BLE = 'LimpiaPlayas'

# --- Asignación de pines (debe coincidir con datos/conexiones.csv) ---------
AIN1, AIN2, PWMA = 1, 2, 4        # motor izquierdo
BIN1, BIN2, PWMB = 5, 6, 7        # motor derecho
STBY = 8                          # habilitación de TB1 (R 10 kΩ a GND)
UART_TX, UART_RX = 12, 13         # enlace con la placa B
FREQ_PWM = 1000                   # Hz
VEL_INICIAL = 70                  # %
INVERTIR_IZQ = False              # cambiar si una oruga gira al revés
INVERTIR_DER = False


class Motor:
    """Un canal del TB6612FNG: dos pines de sentido y uno de PWM."""

    def __init__(self, in1, in2, pwm, invertido=False):
        self.in1 = Pin(in1, Pin.OUT, value=0)
        self.in2 = Pin(in2, Pin.OUT, value=0)
        self.pwm = PWM(Pin(pwm), freq=FREQ_PWM, duty_u16=0)
        self.invertido = invertido

    def mover(self, vel):
        """vel en %: positivo adelante, negativo atrás, 0 libre."""
        if self.invertido:
            vel = -vel
        self.in1.value(1 if vel > 0 else 0)
        self.in2.value(1 if vel < 0 else 0)
        self.pwm.duty_u16(min(abs(vel), 100) * 65535 // 100)


class Traccion:
    """Par de orugas en configuración diferencial."""

    def __init__(self):
        self.stby = Pin(STBY, Pin.OUT, value=0)
        self.izq = Motor(AIN1, AIN2, PWMA, INVERTIR_IZQ)
        self.der = Motor(BIN1, BIN2, PWMB, INVERTIR_DER)
        self.vel = VEL_INICIAL
        self.ultima = 'S'

    def aplicar(self, izq, der):
        self.stby.value(1 if (izq or der) else 0)
        self.izq.mover(izq)
        self.der.mover(der)

    def orden(self, c):
        self.ultima = c
        v = self.vel
        tabla = {'F': (v, v), 'B': (-v, -v), 'L': (-v, v), 'R': (v, -v), 'S': (0, 0)}
        self.aplicar(*tabla[c])


# --- Servicio BLE tipo UART (Nordic UART Service) --------------------------
_IRQ_CONECTAR = const(1)
_IRQ_DESCONECTAR = const(2)
_IRQ_ESCRITURA = const(3)
_SERVICIO = (
    bluetooth.UUID('6E400001-B5A3-F393-E0A9-E50E24DCCA9E'),
    (
        (bluetooth.UUID('6E400003-B5A3-F393-E0A9-E50E24DCCA9E'),
         bluetooth.FLAG_READ | bluetooth.FLAG_NOTIFY),                 # TX → app
        (bluetooth.UUID('6E400002-B5A3-F393-E0A9-E50E24DCCA9E'),
         bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE),     # RX ← app
    ),
)


class EnlaceBLE:
    def __init__(self, nombre):
        self.ble = bluetooth.BLE()
        self.ble.active(True)
        self.ble.irq(self._irq)
        ((self.h_tx, self.h_rx),) = self.ble.gatts_register_services((_SERVICIO,))
        self.ble.gatts_set_buffer(self.h_rx, 64, True)
        self.conexiones = set()
        self.cola = []
        n = nombre.encode()
        self.anuncio = bytes((2, 0x01, 0x06, len(n) + 1, 0x09)) + n
        self.anunciar()

    def anunciar(self):
        self.ble.gap_advertise(100000, adv_data=self.anuncio)

    def _irq(self, evento, datos):
        if evento == _IRQ_CONECTAR:
            self.conexiones.add(datos[0])
        elif evento == _IRQ_DESCONECTAR:
            self.conexiones.discard(datos[0])
            self.cola.append('X')            # seguridad: paro total
            self.anunciar()
        elif evento == _IRQ_ESCRITURA and datos[1] == self.h_rx:
            for b in self.ble.gatts_read(self.h_rx):
                self.cola.append(chr(b))

    def enviar(self, texto):
        for c in self.conexiones:
            self.ble.gatts_notify(c, self.h_tx, texto[:20])


def procesar(c, traccion, uart, ble):
    """Ejecuta una orden de un carácter."""
    if c in 'FBLRS':
        traccion.orden(c)
    elif c in '123456789':
        traccion.vel = 20 + (int(c) - 1) * 10
        traccion.orden(traccion.ultima)          # aplica la nueva velocidad
        ble.enviar('VEL:%d\n' % traccion.vel)
    elif c in 'Cc':
        uart.write(c)
    elif c == 'X':
        traccion.orden('S')
        uart.write('X')
    # Otros caracteres (\r, \n, espacios) se ignoran.


def main():
    traccion = Traccion()
    uart = UART(1, baudrate=9600, tx=UART_TX, rx=UART_RX)
    ble = EnlaceBLE(NOMBRE_BLE)
    linea = b''
    print('Placa A lista:', NOMBRE_BLE)
    while True:
        while ble.cola:
            procesar(ble.cola.pop(0), traccion, uart, ble)
        while uart.any():                      # mensajes de la placa B
            b = uart.read(1)
            if b == b'\n':
                if linea:
                    ble.enviar(linea.decode() + '\n')
                linea = b''
            elif len(linea) < 19:
                linea += b
        time.sleep_ms(5)


main()
