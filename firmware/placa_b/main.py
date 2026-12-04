# Robot limpia playas · Placa B (sensores + escobilla)
# MicroPython v1.29 · ESP32-S3 SuperMini (firmware ESP32_GENERIC_S3)
#
# Atiende las órdenes que llegan por UART desde la placa A, enciende o apaga
# el motor de la escobilla (STBY del TB2), lee el sensor IR E18-D80NK y el
# sensor de color TCS230, y avisa a la placa A cuando cambia su estado.
#
# UART recibido:  C escobilla ON · c escobilla OFF · X paro total
# UART enviado:   IR:1 objeto detectado / IR:0 libre
#                 COL:A lata con franja amarilla / COL:N lata negra

from machine import Pin, UART, time_pulse_us
import time

# --- Asignación de pines (debe coincidir con datos/conexiones.csv) ---------
IR_PIN = 1            # E18-D80NK por divisor; LOW = objeto
COLOR_PIN = 2         # TCS230 OUT por adaptador Q1 (pulso invertido)
S2_PIN, S3_PIN = 4, 5 # selección de filtro del TCS230
STBY_PIN = 6          # TB2: alto = escobilla girando
UART_TX, UART_RX = 12, 13

# --- Calibración del color (ajustar con latas reales, ver README) ----------
UMBRAL_AMARILLO = 1.6     # (R + G) / 2 / B por encima → franja amarilla
PERIODO_COLOR_MS = 1000
FILTROS = {'R': (0, 0), 'B': (0, 1), 'G': (1, 1)}   # (S2, S3)


def frecuencia(pin, n=4, timeout=50000):
    """Frecuencia media en Hz a partir de n periodos completos."""
    total = 0
    for _ in range(n):
        alto = time_pulse_us(pin, 1, timeout)
        bajo = time_pulse_us(pin, 0, timeout)
        if alto < 0 or bajo < 0:
            return 0
        total += alto + bajo
    return n * 1000000 // total if total else 0


def leer_color(salida, s2, s3):
    """Devuelve las frecuencias (R, G, B) del TCS230."""
    valores = {}
    for canal, (a, b) in FILTROS.items():
        s2.value(a)
        s3.value(b)
        time.sleep_ms(5)
        valores[canal] = frecuencia(salida)
    return valores['R'], valores['G'], valores['B']


def clasificar(r, g, b):
    if b == 0:
        return '?'
    return 'A' if (r + g) / 2 / b > UMBRAL_AMARILLO else 'N'


def main():
    ir = Pin(IR_PIN, Pin.IN)
    color = Pin(COLOR_PIN, Pin.IN)
    s2 = Pin(S2_PIN, Pin.OUT, value=0)
    s3 = Pin(S3_PIN, Pin.OUT, value=0)
    escobilla = Pin(STBY_PIN, Pin.OUT, value=0)
    uart = UART(1, baudrate=9600, tx=UART_TX, rx=UART_RX)
    ir_previo = clase_previa = None
    t_color = time.ticks_ms()
    print('Placa B lista')
    while True:
        while uart.any():                      # órdenes de la placa A
            c = uart.read(1)
            if c == b'C':
                escobilla.value(1)
            elif c in (b'c', b'X'):
                escobilla.value(0)

        objeto = 1 if ir.value() == 0 else 0
        if objeto != ir_previo:
            uart.write('IR:%d\n' % objeto)
            ir_previo = objeto

        if time.ticks_diff(time.ticks_ms(), t_color) >= PERIODO_COLOR_MS:
            t_color = time.ticks_ms()
            r, g, b = leer_color(color, s2, s3)
            clase = clasificar(r, g, b)
            print('R=%d G=%d B=%d -> %s' % (r, g, b, clase))   # consola para calibrar
            if clase != clase_previa:
                uart.write('COL:%s\n' % clase)
                clase_previa = clase
        time.sleep_ms(20)


main()
