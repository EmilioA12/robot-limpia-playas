"""Genera los diagramas SVG de electrónica y software del robot.

La asignación de pines se lee de datos/conexiones.csv: si cambia un GPIO,
basta con editar el CSV y volver a ejecutar este script (build_docs.py lo llama).
"""
from pathlib import Path
import csv
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets/diagramas'

INK, ACCENT, MUTED = '#233638', '#175b59', '#59696b'
SIG, V5, V33, VBAT, GND = '#1f7a8c', '#b07d12', '#7b4fa0', '#c0392b', '#6b7778'
FONT = 'font-family="system-ui,-apple-system,Segoe UI,sans-serif"'


def pins():
    """Devuelve {('ESP A','AIN1'): 'GPIO1', ...} desde el CSV de conexiones."""
    m = {}
    with (ROOT / 'datos/conexiones.csv').open(encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            m[(r['placa'], r['senal'])] = r['gpio']
    return m


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc, self.parts = w, h, title, desc, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, anchor='start', weight=400, fill=INK, italic=False):
        st = ' font-style="italic"' if italic else ''
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{st}>{escape(s)}</text>')

    def box(self, x, y, w, h, title, sub=None, fill='#ffffff', stroke=INK, tfill=INK, rx=8, tsize=15, ty=None):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        cy = ty if ty is not None else (y + h / 2 + (-4 if sub else 5))
        self.text(x + w / 2, cy, title, tsize, 'middle', 700, tfill)
        if sub:
            self.text(x + w / 2, cy + 19, sub, 12, 'middle', 400, tfill if tfill != INK else MUTED)

    def wire(self, pts, color=SIG, width=2.2, dash=None, arrow=False):
        d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        mk = ' marker-end="url(#arr)"' if arrow else ''
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{ds}{mk}/>')

    def dot(self, x, y, color=INK):
        self.add(f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>')

    def ground(self, x, y, color=GND):
        self.add(f'<path d="M{x} {y} v8 M{x-11} {y+8} h22 M{x-7} {y+13} h14 M{x-3} {y+18} h6" stroke="{color}" stroke-width="2" fill="none"/>')

    def res_v(self, x, y1, y2, label, color=INK, side='right'):
        """Resistencia vertical entre y1 e y2 (símbolo IEC)."""
        m, h = (y1 + y2) / 2, 30
        self.wire([(x, y1), (x, m - h / 2)], color)
        self.add(f'<rect x="{x-7}" y="{m-h/2}" width="14" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        self.wire([(x, m + h / 2), (x, y2)], color)
        if side == 'right':
            self.text(x + 13, m + 4, label, 12, 'start', 600)
        else:
            self.text(x - 13, m + 4, label, 12, 'end', 600)

    def res_h(self, x1, x2, y, label, color=INK):
        m, w = (x1 + x2) / 2, 34
        self.wire([(x1, y), (m - w / 2, y)], color)
        self.add(f'<rect x="{m-w/2}" y="{y-7}" width="{w}" height="14" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        self.wire([(m + w / 2, y), (x2, y)], color)
        self.text(m, y - 13, label, 12, 'middle', 600)

    def legend(self, y, items):
        x = 30
        for color, label in items:
            self.add(f'<line x1="{x}" y1="{y}" x2="{x+26}" y2="{y}" stroke="{color}" stroke-width="3"/>')
            self.text(x + 33, y + 4, label, 12, fill=MUTED)
            x += 45 + len(label) * 6.6

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d" {FONT}>'
               f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>'
               '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto-start-reverse">'
               f'<path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs>'
               f'<rect width="{self.w}" height="{self.h}" fill="#fbfcfc"/>' + ''.join(self.parts) + '</svg>')
        (OUT / name).write_text(svg, encoding='utf-8')


def pin_row(s, x, y, label, side, color=SIG):
    """Etiqueta de pin junto al borde de un bloque."""
    if side == 'right':
        s.text(x - 10, y + 4, label, 12.5, 'end', 600, color if color != SIG else INK)
    else:
        s.text(x + 10, y + 4, label, 12.5, 'start', 600, color if color != SIG else INK)
    s.add(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')


# ---------------------------------------------------------------- bloques
def bloques():
    s = Svg(1060, 640, 'Diagrama de bloques electrónico',
            'Batería LiPo 3S, interruptor y regulador XL4015 a 5 V; dos ESP32-C3 SuperMini enlazadas por UART; '
            'la placa A recibe órdenes BLE y controla el TB6612FNG de tracción; la placa B lee el sensor IR y el TCS230 '
            'y habilita el TB6612FNG de la escobilla.')
    s.text(30, 40, 'Diagrama de bloques', 20, weight=700)
    s.text(30, 62, 'Hardware instalado (ESP32-C3)', 12.5, fill=MUTED)
    # energía
    s.box(30, 150, 190, 70, 'Batería LiPo 3S', '11.1 V · 3300 mAh · XT60', fill='#fdf0ee')
    s.box(30, 258, 190, 46, 'Interruptor general', fill='#fdf0ee')
    s.box(30, 350, 190, 70, 'XL4015 step-down', 'VBAT → 5.0 V', fill='#fbf4e4')
    s.wire([(125, 220), (125, 258)], VBAT, 3)
    s.wire([(125, 304), (125, 350)], VBAT, 3, arrow=True)
    # VBAT a drivers
    s.dot(125, 327, VBAT)
    s.wire([(125, 327), (270, 327), (270, 352), (318, 352)], VBAT, 3, arrow=True)
    s.dot(270, 352, VBAT)
    s.wire([(270, 352), (270, 438), (560, 438), (560, 352), (598, 352)], VBAT, 3, arrow=True)
    s.text(140, 320, 'VBAT 9.0–12.6 V', 12, fill=VBAT, weight=600)
    # 5 V
    s.wire([(220, 385), (245, 385), (245, 118), (1035, 118), (1035, 270), (1020, 270)], V5, 3)
    s.wire([(380, 118), (380, 150)], V5, 3, arrow=True)
    s.wire([(640, 118), (640, 150)], V5, 3, arrow=True)
    s.wire([(1000, 118), (1000, 140)], V5, 3, arrow=True)
    for x in (380, 640, 1000):
        s.dot(x, 118, V5)
    s.text(255, 112, '+5 V', 12, fill=V5, weight=700)
    # teléfono
    s.box(400, 16, 230, 62, 'Teléfono', 'App Arduino Bluetooth Control', fill='#eef5f9')
    s.wire([(440, 78), (440, 148)], SIG, 2, dash='6 4', arrow=True)
    s.text(448, 100, 'BLE 5.0', 12, fill=SIG, weight=600)
    # placas
    s.box(318, 150, 200, 92, 'ESP32-C3 A', 'Tracción + enlace BLE', fill=ACCENT, stroke=ACCENT, tfill='#fff')
    s.box(598, 150, 200, 92, 'ESP32-C3 B', 'Sensores + escobilla', fill=ACCENT, stroke=ACCENT, tfill='#fff')
    s.wire([(518, 180), (596, 180)], SIG, 2.2, arrow=True)
    s.wire([(598, 212), (520, 212)], SIG, 2.2, arrow=True)
    s.text(558, 173, 'UART', 12, 'middle', 700, SIG)
    s.text(558, 232, '115200 baud', 11, 'middle', fill=MUTED)
    # drivers
    s.box(318, 318, 200, 70, 'TB6612FNG · TB1', 'Puente H doble', fill='#eef4f4')
    s.box(598, 318, 200, 70, 'TB6612FNG · TB2', 'Puente H (canal A)', fill='#eef4f4')
    s.wire([(418, 242), (418, 316)], SIG, 2.2, arrow=True)
    s.text(428, 284, 'AIN1/2 · BIN1/2', 11, fill=MUTED)
    s.text(428, 299, 'PWMA/B · STBY', 11, fill=MUTED)
    s.wire([(698, 242), (698, 316)], SIG, 2.2, arrow=True)
    s.text(708, 290, 'STBY', 11, fill=MUTED)
    # motores
    s.box(300, 490, 110, 62, 'Motor izq.', '12 V · oruga')
    s.box(428, 490, 110, 62, 'Motor der.', '12 V · oruga')
    s.box(620, 490, 160, 62, 'Motorreductor', 'amarillo · escobilla')
    s.wire([(380, 388), (355, 488)], INK, 2.2, arrow=True)
    s.wire([(456, 388), (483, 488)], INK, 2.2, arrow=True)
    s.wire([(698, 388), (698, 488)], INK, 2.2, arrow=True)
    # sensores
    s.box(860, 140, 160, 64, 'E18-D80NK', 'IR · presencia 3–80 cm')
    s.box(860, 240, 160, 64, 'TCS230', 'Sensor de color')
    s.wire([(860, 172), (830, 172), (830, 188), (800, 188)], SIG, 2.2, arrow=True)
    s.text(845, 168, 'divisor', 11, 'end', fill=MUTED)
    s.wire([(860, 262), (820, 262), (820, 205), (800, 205)], SIG, 2.2, arrow=True)
    s.text(826, 258, 'Q1', 11, 'start', fill=MUTED)
    s.wire([(800, 228), (842, 228), (842, 286), (858, 286)], SIG, 2.2, arrow=True)
    s.text(848, 300, 'S2/S3', 11, 'start', fill=MUTED)
    s.text(30, 590, 'GND común a todos los bloques (no dibujado). Cada TB6612FNG toma su lógica (VCC = 3.3 V) de la ESP que lo controla.', 12.5, fill=MUTED)
    s.legend(618, [(SIG, 'Señal / datos'), (V5, '+5 V regulado'), (VBAT, 'VBAT batería'), (INK, 'Salida a motor')])
    s.save('bloques.svg')


# ---------------------------------------------------------------- alimentación
def alimentacion():
    s = Svg(1100, 560, 'Distribución de alimentación',
            'La batería LiPo 3S pasa por el interruptor general y alimenta directamente los pines VM de los dos TB6612FNG '
            'y la entrada del XL4015, ajustado a 5 V para las dos ESP32-C3 y los sensores. Todas las tierras se unen en un punto común.')
    s.text(30, 40, 'Alimentación · rutas de potencia y lógica', 20, weight=700)
    s.box(30, 90, 170, 80, 'Batería LiPo 3S', 'Gens Ace 3300 mAh 50C', fill='#fdf0ee')
    s.text(115, 190, 'Conector XT60', 12, 'middle', fill=MUTED)
    s.box(250, 105, 130, 50, 'Interruptor', fill='#fdf0ee')
    s.wire([(200, 115), (250, 115)], VBAT, 3.2)
    s.text(225, 108, '+', 13, 'middle', 700, VBAT)
    s.wire([(380, 130), (440, 130)], VBAT, 3.2)
    s.dot(440, 130, VBAT)
    s.text(450, 120, 'VBAT 9.0–12.6 V (11.1 V nominal)', 13, weight=700, fill=VBAT)
    # ramas VBAT
    s.wire([(440, 130), (440, 250), (520, 250)], VBAT, 3.2, arrow=True)
    s.wire([(440, 250), (440, 360), (520, 360)], VBAT, 3.2, arrow=True)
    s.wire([(440, 360), (440, 470), (520, 470)], VBAT, 3.2, arrow=True)
    for y in (250, 360):
        s.dot(440, y, VBAT)
    s.box(520, 220, 200, 60, 'TB1 · VM', 'Motores de oruga (2×)', fill='#eef4f4')
    s.box(520, 330, 200, 60, 'TB2 · VM', 'Motor de la escobilla', fill='#eef4f4')
    s.box(520, 440, 200, 60, 'XL4015 · IN+', 'Ajustado a 5.0 V en OUT+', fill='#fbf4e4')
    # 5 V
    s.wire([(720, 470), (790, 470)], V5, 3.2)
    s.dot(790, 470, V5)
    s.text(732, 462, '+5 V', 13, weight=700, fill=V5)
    ys = [(150, 'ESP32-C3 A · pin 5V'), (230, 'ESP32-C3 B · pin 5V'), (310, 'TCS230 · VCC'), (390, 'E18-D80NK · marrón')]
    s.wire([(790, 470), (790, 150)], V5, 3.2)
    for y, lab in ys:
        s.wire([(790, y), (850, y)], V5, 3.2, arrow=True)
        s.dot(790, y, V5)
        s.box(850, y - 26, 220, 52, lab, fill='#fff')
    s.text(30, 300, 'Retornos (GND)', 15, weight=700)
    for i, t in enumerate(['Negativo de batería = GND común.',
                           'Retornos de motores (PGND de TB1/TB2)',
                           'con cable directo al negativo, no por',
                           'la tarjeta de control.',
                           'GND de XL4015, ESP A, ESP B y sensores',
                           'al mismo punto común.']):
        s.text(30, 326 + i * 20, t, 12.5, fill=MUTED)
    s.ground(115, 460)
    s.text(115, 505, 'Punto común', 12, 'middle', fill=MUTED)
    s.text(30, 540, 'Lógica 3.3 V: cada ESP32-C3 entrega su 3V3 al VCC de su TB6612FNG. Los 3V3 de las dos placas no se unen entre sí.', 12.5, fill=V33)
    s.save('alimentacion.svg')


# ---------------------------------------------------------------- tracción
def traccion(p):
    s = Svg(1120, 640, 'Conexiones de la placa A (tracción)',
            'Conexión de la ESP32-C3 A con el TB6612FNG de tracción y los dos motores de oruga, incluido el enlace UART con la placa B.')
    s.text(30, 40, 'Placa A · tracción y enlace BLE', 20, weight=700)
    s.text(30, 62, 'Conectar por número de GPIO impreso en la placa, no por la posición del dibujo.', 12.5, fill=MUTED)
    ex, ey, ew, eh = 300, 110, 220, 440
    tx, tw = 650, 210
    s.box(ex, ey, ew, eh, 'ESP32-C3 SuperMini A', fill='#eef4f4', ty=ey + 28, tsize=14)
    s.box(tx, ey, tw, eh, 'TB6612FNG · TB1', fill='#fff', ty=ey + 28, tsize=14)
    rows = ['AIN1', 'AIN2', 'PWMA', 'BIN1', 'BIN2', 'PWMB', 'STBY']
    y0 = 165
    for i, sig in enumerate(rows):
        y = y0 + i * 34
        gp = p[('ESP A', sig)]
        pin_row(s, ex + ew, y, gp, 'right')
        pin_row(s, tx, y, sig, 'left')
        s.wire([(ex + ew, y), (tx, y)], SIG)
    ystb = y0 + 6 * 34
    s.dot(590, ystb)
    s.res_v(590, ystb, ystb + 62, 'R 10 kΩ', INK, 'left')
    s.ground(590, ystb + 62)
    yv = 515
    pin_row(s, ex + ew, yv - 30, '3V3', 'right', V33)
    pin_row(s, tx, yv - 30, 'VCC', 'left', V33)
    s.wire([(ex + ew, yv - 30), (tx, yv - 30)], V33)
    pin_row(s, ex + ew, yv, 'GND', 'right', GND)
    pin_row(s, tx, yv, 'GND', 'left', GND)
    s.wire([(ex + ew, yv), (tx, yv)], GND)
    s.text(585, yv - 36, '3.3 V lógica', 11, 'middle', fill=V33)
    # VM y salidas
    pin_row(s, tx + tw, 165, 'VM', 'right', VBAT)
    s.wire([(tx + tw, 165), (900, 165), (900, 90)], VBAT, 3)
    s.text(908, 86, 'VBAT (después del interruptor)', 12, fill=VBAT, weight=600)
    outs = [('AO1', 230), ('AO2', 264), ('BO1', 350), ('BO2', 384)]
    for name, y in outs:
        pin_row(s, tx + tw, y, name, 'right', INK)
        s.wire([(tx + tw, y), (950, y)], INK, 2.6)
    s.box(950, 214, 140, 66, 'Motor izq.', '12 V · oruga')
    s.box(950, 334, 140, 66, 'Motor der.', '12 V · oruga')
    pin_row(s, tx + tw, 515, 'PGND', 'right', GND)
    s.wire([(tx + tw, 515), (920, 515), (920, 527)], GND, 2.6)
    s.ground(920, 527)
    s.text(935, 545, 'cable directo al negativo', 11, fill=MUTED)
    # 5 V y GND de la placa
    s.text(ex + 30, ey - 26, '+5 V (XL4015)', 12, fill=V5, weight=700)
    s.wire([(ex + 40, ey - 18), (ex + 40, ey)], V5, 3, arrow=True)
    s.text(ex + 52, ey + 54, 'pin 5V', 11.5, fill=V5)
    # UART
    ua, ub = p[('ESP A', 'TX')], p[('ESP A', 'RX')]
    yt, yr = 260, 330
    pin_row(s, ex, yt, f'{ua} · TX', 'left')
    pin_row(s, ex, yr, f'{ub} · RX', 'left')
    s.res_h(150, ex, yt, '220 Ω')
    s.wire([(150, yt), (40, yt)], SIG, arrow=True)
    s.wire([(40, yr), (ex - 2, yr)], SIG, arrow=True)
    s.text(40, yt + 22, f"a ESP B {p[('ESP B', 'RX')]} (RX)", 12, fill=SIG, weight=600)
    s.text(40, yr - 12, f"de ESP B {p[('ESP B', 'TX')]} (TX)", 12, fill=SIG, weight=600)
    s.text(40, yr + 22, 'GND de ambas placas unido', 11.5, fill=MUTED)
    s.legend(605, [(SIG, 'Señal 3.3 V'), (V33, '3V3 lógica'), (V5, '+5 V'), (VBAT, 'VBAT'), (GND, 'GND'), (INK, 'Salida a motor')])
    s.save('conexiones-traccion.svg')


# ---------------------------------------------------------------- recolección
def recoleccion(p):
    s = Svg(1160, 640, 'Conexiones de la placa B (sensores y escobilla)',
            'Conexión de la ESP32-C3 B con el sensor infrarrojo E18-D80NK, el sensor de color TCS230 y el TB6612FNG que acciona el motor de la escobilla.')
    s.text(30, 40, 'Placa B · sensores y escobilla', 20, weight=700)
    s.text(30, 62, 'Las salidas de 5 V de los sensores entran al ESP por adaptadores (ver figura de adaptación de señales).', 12.5, fill=MUTED)
    ex, ey, ew, eh = 470, 100, 220, 440
    s.box(ex, ey, ew, eh, 'ESP32-C3 SuperMini B', fill='#eef4f4', ty=ey + 28, tsize=14)
    s.text(ex + 30, ey - 22, '+5 V (XL4015)', 12, fill=V5, weight=700)
    s.wire([(ex + 40, ey - 14), (ex + 40, ey)], V5, 3, arrow=True)
    # E18
    s.box(30, 110, 170, 96, 'E18-D80NK', 'IR · salida NPN', fill='#fff', ty=140)
    s.text(40, 190, 'marrón +5 V · azul GND', 11.5, fill=MUTED)
    s.wire([(200, 160), (270, 160)], SIG)
    s.text(208, 152, 'negro OUT', 11.5, fill=MUTED)
    s.box(270, 136, 130, 48, 'Divisor', 'R5 · R6 · R7', fill='#fbf7ee', tsize=13)
    yir = 160
    s.wire([(400, yir), (ex, yir)], SIG, arrow=True)
    pin_row(s, ex, yir, f"{p[('ESP B', 'IR')]} · IR", 'left')
    # TCS230
    s.box(30, 240, 170, 260, 'TCS230', 'módulo de color', fill='#fff', ty=268)
    ycol, ys2, ys3 = 320, 380, 420
    pin_row(s, 200, ycol, 'OUT', 'right')
    s.wire([(200, ycol), (270, ycol)], SIG)
    s.box(270, 296, 130, 48, 'Adaptador Q1', '2N3904 · R2 R3 R4', fill='#fbf7ee', tsize=13)
    s.wire([(400, ycol), (ex, ycol)], SIG, arrow=True)
    pin_row(s, ex, ycol, f"{p[('ESP B', 'COLOR')]} · COLOR", 'left')
    for sig, y in (('S2', ys2), ('S3', ys3)):
        pin_row(s, 200, y, sig, 'right')
        pin_row(s, ex, y, f"{p[('ESP B', sig)]} · {sig}", 'left')
        s.wire([(ex, y), (202, y)], SIG, arrow=True)
    s.text(40, 458, 'VCC +5 V · GND', 11.5, fill=MUTED)
    s.text(40, 476, 'S0 = GND · OE = GND', 11.5, fill=MUTED)
    s.text(40, 494, 'S1 = 3V3 → escala 2 %', 11.5, fill=V33)
    # TB2
    tx, ty, tw, th = 820, 100, 190, 330
    s.box(tx, ty, tw, th, 'TB6612FNG · TB2', fill='#fff', ty=ty + 28, tsize=14)
    ystb = 160
    pin_row(s, ex + ew, ystb, f"{p[('ESP B', 'STBY')]} · STBY", 'right')
    pin_row(s, tx, ystb, 'STBY', 'left')
    s.wire([(ex + ew, ystb), (tx, ystb)], SIG)
    s.dot(735, ystb)
    s.res_v(735, ystb, ystb + 56, 'R 10 kΩ', INK, 'left')
    s.ground(735, ystb + 56)
    y33 = 270
    pin_row(s, ex + ew, y33, '3V3', 'right', V33)
    s.wire([(ex + ew, y33), (785, y33)], V33)
    for lab, y in (('VCC', 240), ('AIN1', 270), ('PWMA', 300)):
        pin_row(s, tx, y, lab, 'left', V33)
        s.wire([(785, y), (tx, y)], V33)
    s.wire([(785, 240), (785, 300)], V33)
    s.dot(785, 270, V33)
    pin_row(s, tx, 340, 'AIN2', 'left', GND)
    pin_row(s, tx, 380, 'GND', 'left', GND)
    s.wire([(tx, 340), (795, 340), (795, 380), (tx, 380)], GND)
    s.wire([(795, 380), (795, 400)], GND)
    s.ground(795, 400)
    s.text(tx + 10, 418, 'BIN1 · BIN2 · PWMB a GND', 11, fill=MUTED)
    pin_row(s, tx + tw, 140, 'VM', 'right', VBAT)
    s.wire([(tx + tw, 140), (1060, 140), (1060, 84)], VBAT, 3)
    s.text(1050, 78, 'VBAT', 12, 'end', fill=VBAT, weight=700)
    for lab, y in (('AO1', 230), ('AO2', 270)):
        pin_row(s, tx + tw, y, lab, 'right', INK)
        s.wire([(tx + tw, y), (1040, y)], INK, 2.6)
    s.box(1040, 214, 110, 72, 'Motor', 'escobilla')
    # UART y GND
    yt, yr = 470, 505
    pin_row(s, ex + ew, yt, f"{p[('ESP B', 'TX')]} · TX", 'right')
    pin_row(s, ex + ew, yr, f"{p[('ESP B', 'RX')]} · RX", 'right')
    s.res_h(ex + ew, 840, yt, '220 Ω')
    s.wire([(840, yt), (930, yt)], SIG, arrow=True)
    s.wire([(930, yr), (ex + ew + 2, yr)], SIG, arrow=True)
    s.text(940, yt + 4, f"a ESP A {p[('ESP A', 'RX')]} (RX)", 12, fill=SIG, weight=600)
    s.text(940, yr + 4, f"de ESP A {p[('ESP A', 'TX')]} (TX)", 12, fill=SIG, weight=600)
    s.text(ex + 10, ey + eh - 14, 'GND común', 11.5, fill=GND, weight=600)
    s.legend(605, [(SIG, 'Señal 3.3 V'), (V33, '3V3 lógica'), (V5, '+5 V'), (VBAT, 'VBAT'), (GND, 'GND'), (INK, 'Salida a motor')])
    s.save('conexiones-recoleccion.svg')


# ---------------------------------------------------------------- adaptación
def adaptacion(p):
    s = Svg(1100, 470, 'Adaptación de señales de 5 V a 3.3 V',
            'Izquierda: divisor resistivo R5, R6 y R7 para la salida NPN del E18-D80NK. Derecha: transistor 2N3904 que '
            'convierte la salida de frecuencia de 5 V del TCS230 a un pulso invertido de 3.3 V.')
    s.text(30, 40, 'Adaptación de niveles (5 V → 3.3 V)', 20, weight=700)
    # IR
    s.text(40, 80, 'a) Sensor IR E18-D80NK', 15, weight=700)
    x = 200
    s.text(x, 112, '+5 V', 12.5, 'middle', 700, V5)
    s.res_v(x, 118, 210, 'R5 10 kΩ 1 %')
    s.dot(x, 210)
    s.text(x - 12, 206, 'IR_RAW', 11.5, 'end', fill=MUTED)
    s.wire([(x, 210), (x, 250)], SIG)
    s.box(x - 70, 250, 140, 56, 'E18 OUT', 'colector abierto NPN', fill='#fff', tsize=13)
    s.wire([(x, 306), (x, 330)], GND)
    s.ground(x, 330)
    s.res_h(x, 400, 210, 'R6 100 kΩ 1 %')
    s.dot(400, 210)
    s.res_v(400, 210, 320, 'R7 150 kΩ 1 %')
    s.ground(400, 320)
    s.wire([(400, 210), (500, 210)], SIG, arrow=True)
    s.text(505, 214, f"{p[('ESP B', 'IR')]}", 13, weight=700, fill=SIG)
    s.text(40, 386, 'Sin objeto: V = 5 V · 250/260 · 150/250 ≈ 2.88 V → HIGH', 12.5)
    s.text(40, 406, 'Con objeto: el NPN conduce → ≈ 0 V → LOW', 12.5)
    s.text(40, 426, 'La salida directa del sensor (hasta 5 V) nunca llega al ESP.', 12.5, fill=MUTED)
    # TCS
    ox = 580
    s.text(ox, 80, 'b) Sensor de color TCS230', 15, weight=700)
    s.text(ox + 10, 214, 'TCS OUT', 12.5, weight=700)
    s.text(ox + 10, 230, '0–5 V', 11.5, fill=MUTED)
    s.res_h(ox + 80, ox + 220, 210, 'R2 47 kΩ')
    s.dot(ox + 220, 210)
    s.res_v(ox + 220, 210, 320, 'R4 100 kΩ', side='left')
    s.ground(ox + 220, 320)
    # transistor
    bx, by = ox + 300, 210
    s.wire([(ox + 220, by), (bx, by)], INK)
    s.add(f'<circle cx="{bx+22}" cy="{by}" r="30" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
    s.add(f'<path d="M{bx} {by} h10 M{bx+10} {by-16} v32 M{bx+10} {by-7} L{bx+34} {by-26} M{bx+10} {by+7} L{bx+34} {by+26}" stroke="{INK}" stroke-width="2" fill="none"/>')
    s.add(f'<path d="M{bx+34} {by+26} l-9 -1 l4 -7 z" fill="{INK}"/>')
    s.text(bx + 60, by + 4, 'Q1 2N3904', 12, weight=700)
    s.wire([(bx + 34, by + 26), (bx + 34, 320)], GND)
    s.ground(bx + 34, 320)
    s.wire([(bx + 34, by - 26), (bx + 34, 150)], INK)
    s.dot(bx + 34, 150)
    s.res_v(bx + 34, 100, 150, 'R3 10 kΩ')
    s.text(bx + 34, 94, '+3.3 V (ESP B)', 12.5, 'middle', 700, V33)
    s.wire([(bx + 34, 150), (bx + 150, 150)], SIG, arrow=True)
    s.text(bx + 156, 154, f"{p[('ESP B', 'COLOR')]}", 13, weight=700, fill=SIG)
    s.text(ox, 386, 'Entrada 5 V → Q1 satura → GPIO en LOW; entrada 0 V → GPIO en HIGH (3.3 V).', 12.5)
    s.text(ox, 406, 'El pulso queda invertido pero conserva la frecuencia, que es lo que se mide.', 12.5)
    s.text(ox, 426, 'Corriente de base ≈ (5 − 0.7)/47k − 0.7/100k ≈ 84 µA; Ic = 3.3/10k = 0.33 mA.', 12.5, fill=MUTED)
    s.save('adaptacion-senales.svg')


# ---------------------------------------------------------------- software
def software():
    s = Svg(1100, 540, 'Arquitectura del software',
            'La app envía órdenes de texto por BLE (servicio HM-10 FFE0/FFE1) a la placa A. La placa A mezcla la conducción '
            'diferencial, aplica rampas a los motores de TB1 y envía a la placa B un latido con la orden de escobilla por UART '
            '(tramas JSON con CRC16). La placa B responde con su estado: sensor IR, escobilla, color y conteo de latas.')
    s.text(30, 40, 'Arquitectura del software (dos nodos)', 20, weight=700)
    s.box(30, 210, 180, 90, 'App Arduino', 'Bluetooth Control · BLE', fill='#eef5f9')
    s.box(290, 80, 360, 380, 'Placa A · firmware V8.2', fill='#eef4f4', ty=108, tsize=15)
    s.box(790, 80, 280, 380, 'Placa B · firmware V8.2', fill='#eef4f4', ty=108, tsize=15)
    for i, (t, sub) in enumerate([('EnlaceBLE', 'servicio FFE0 / FFE1 · 1 teléfono'),
                                  ('comando()', 'D:F; · B:1; · V:55; · STOP; …'),
                                  ('mezclar() + MotorSuave', 'conducción diferencial con rampas'),
                                  ('EnlaceUART', 'tramas @JSON*CRC16 · 115200'),
                                  ('estado()', 'resumen para la app cada 1 s')]):
        s.box(310, 135 + i * 62, 320, 52, t, sub, fill='#fff', tsize=13.5)
    for i, (t, sub) in enumerate([('RobotB.recibir_a', 'latido H · operaciones OP'),
                                  ('actualizar_motor', 'STBY de TB2 con latido < 1.5 s'),
                                  ('ConteoLatas', 'flanco del IR → evento de lata'),
                                  ('SensorColor + clasificar', 'R G B C → tipo A / B / U'),
                                  ('Calibración', 'CAL_A · CAL_B en flash · RESET')]):
        s.box(810, 135 + i * 62, 240, 52, t, sub, fill='#fff', tsize=13.5)
    s.wire([(210, 240), (308, 161)], SIG, 2.2, dash='6 4', arrow=True)
    s.text(222, 190, 'órdenes', 12, weight=700, fill=SIG)
    s.wire([(308, 409), (210, 280)], SIG, 2.2, dash='6 4', arrow=True)
    s.text(196, 360, 'estado', 12, weight=600, fill=SIG)
    s.wire([(630, 305), (808, 305)], SIG, 2.2, arrow=True)
    s.text(719, 297, 'H (b) · OP', 12, 'middle', 700, SIG)
    s.wire([(808, 345), (632, 345)], SIG, 2.2, arrow=True)
    s.text(719, 337, 'S (estado) · ACK', 12, 'middle', 700, SIG)
    s.text(719, 368, 'UART 115200', 11, 'middle', fill=MUTED)
    s.text(30, 500, 'Seguridad: la escobilla solo se enciende si hay operador conectado y la placa B está lista; cualquier '
           'conexión, desconexión o desborde BLE detiene todo.', 12.5, fill=MUTED)
    s.save('arquitectura-software.svg')


def _flujo(nombre, titulo, desc, inicio, steps, pie, H=960):
    s = Svg(1000, H, titulo, desc)
    s.text(30, 40, titulo, 20, weight=700)

    def term(x, y, t):
        s.add(f'<rect x="{x-100}" y="{y-20}" width="200" height="40" rx="20" fill="{ACCENT}"/>')
        s.text(x, y + 5, t, 13.5, 'middle', 700, '#fff')

    def proc(x, y, t, w=300):
        s.add(f'<rect x="{x-w/2}" y="{y-22}" width="{w}" height="44" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        s.text(x, y + 5, t, 13, 'middle')

    def dec(x, y, t, w=290, h=74):
        s.add(f'<path d="M{x} {y-h/2} L{x+w/2} {y} L{x} {y+h/2} L{x-w/2} {y} Z" fill="#fbf4e4" stroke="{INK}" stroke-width="1.6"/>')
        s.text(x, y + 5, t, 12.5, 'middle', 600)

    def arrow(pts):
        s.wire(pts, INK, 1.8, arrow=True)

    X, X2 = 330, 760
    term(X, 90, 'Inicio')
    proc(X, 160, inicio, 380)
    arrow([(X, 110), (X, 138)])
    arrow([(X, 182), (X, 233)])
    prev = None
    y = 270
    for kind, t, side, si in steps:
        if kind == 'd':
            dec(X, y, t)
            top, bot = y - 37, y + 37
        else:
            proc(X, y, t, 380)
            top, bot = y - 22, y + 22
        if prev is not None:
            arrow([(X, prev), (X, top - 2)])
        prev = bot
        if side:
            proc(X2, y, side, 300)
            arrow([(X + 145, y), (X2 - 152, y)])
            s.text(X + 175, y - 8, si, 12, weight=700, fill=MUTED)
            s.text(X + 12, y + 56, 'no' if si == 'sí' else 'sí', 12, weight=700, fill=MUTED)
            s.wire([(X2, y + 22), (X2, y + 62), (X, y + 62)], INK, 1.8)
            s.dot(X, y + 62)
        y += 118 if kind == 'd' else 80
    s.wire([(X, prev), (X, y - 10), (60, y - 10), (60, 233), (X - 2, 233)], INK, 1.8, arrow=True)
    s.dot(X, 233)
    s.text(70, y + 15, pie, 12, fill=MUTED)
    s.save(nombre)


def flujo():
    _flujo('flujo-firmware.svg', 'Diagrama de flujo · placa A (RobotA.paso)',
           'Inicio y configuración; luego un lazo cada 2 ms: parar si cambia la conexión BLE, procesar órdenes, recibir tramas '
           'de B, apagar la escobilla si B no está listo o no hay operador, enviar latido, controlar motores cada 10 ms y '
           'publicar estado cada segundo.',
           'Crear motores, UART, BLE y consola; STBY = 0',
           [('d', '¿Cambio de conexión BLE o desborde?', 'Parar orugas y escobilla', 'sí'),
            ('p', 'Procesar hasta 6 órdenes BLE y consola → comando()', None, None),
            ('p', 'Recibir tramas de B (estado S, ACK)', None, None),
            ('d', '¿B listo y operador conectado?', 'Escobilla deseada = 0', 'no'),
            ('p', 'Latido H a B cada 200 ms (orden de escobilla)', None, None),
            ('d', '¿Pasaron 10 ms?', 'Mezcla diferencial + rampas → TB1', 'sí'),
            ('d', '¿Pasó 1 s?', 'Enviar estado a la app', 'sí')],
           'Pausa de 2 ms y repetir.', H=1090)
    _flujo('flujo-firmware-b.svg', 'Diagrama de flujo · placa B (RobotB.paso)',
           'Inicio: leer la calibración guardada y apagar la escobilla. Lazo cada 2 ms: recibir latidos y operaciones de A, '
           'actualizar la escobilla, contar latas con el IR, clasificar con el sensor de color o calibrar, cerrar eventos '
           'vencidos y enviar el estado a A cada 400 ms.',
           'Leer calibración de flash; escobilla OFF',
           [('p', 'Recibir tramas de A (latido H, operación OP)', None, None),
            ('d', '¿Latido < 1.5 s, orden = 1 y sin calibrar?', 'Escobilla ON (si no, OFF)', 'sí'),
            ('d', '¿IR pasa de libre a ocupado (60 ms)?', 'TOTAL + 1; abrir evento de lata', 'sí'),
            ('d', '¿Terminó ciclo de color R G B C?', 'Calibrar o clasificar (A / B)', 'sí'),
            ('d', '¿Evento > 4 s o IR libre sin tipo?', 'Contar como U (desconocida)', 'sí'),
            ('d', '¿Pasaron 400 ms?', 'Enviar estado S a la placa A', 'sí')],
           'Pausa de 2 ms y repetir. Sin latido por 1.5 s, la escobilla se apaga.', H=1000)


# ---------------------------------------------------------------- arquitectura general
def arquitectura():
    s = Svg(1060, 560, 'Arquitectura general del robot',
            'El operador manda órdenes al subsistema de control. El control acciona la movilidad por orugas y la recolección por '
            'rampa y escobilla; la percepción (IR y color) informa al control. La recolección deposita las latas en la tolva. '
            'La energía alimenta control, actuadores y sensores; la estructura impresa en PLA soporta todo el conjunto.')
    s.text(30, 40, 'Arquitectura general · subsistemas y relaciones', 20, weight=700)
    s.box(30, 230, 170, 80, 'Operador', 'app en el teléfono', fill='#eef5f9')
    s.box(300, 210, 220, 120, 'Control', '2 × ESP32-C3 · BLE · UART', fill=ACCENT, stroke=ACCENT, tfill='#fff')
    s.box(640, 90, 230, 90, 'Movilidad', 'orugas · 2 motores 12 V · TB1')
    s.box(640, 230, 230, 90, 'Recolección', 'rampa de barras · escobilla · TB2')
    s.box(640, 370, 230, 90, 'Percepción', 'IR E18-D80NK · color TCS230')
    s.box(930, 230, 110, 90, 'Tolva', '2 latas')
    s.box(300, 420, 220, 70, 'Energía', 'LiPo 3S · XL4015 5 V', fill='#fdf0ee')
    s.box(30, 90, 170, 80, 'Estructura', 'PLA + chasis aluminio', fill='#f3f3ee')
    s.wire([(200, 270), (298, 270)], SIG, 2.2, dash='6 4', arrow=True)
    s.text(249, 262, 'órdenes', 12, 'middle', 600, SIG)
    s.wire([(520, 240), (580, 240), (580, 135), (638, 135)], SIG, 2.2, arrow=True)
    s.wire([(520, 275), (638, 275)], SIG, 2.2, arrow=True)
    s.wire([(638, 415), (580, 415), (580, 305), (522, 305)], SIG, 2.2, arrow=True)
    s.text(588, 128, 'PWM', 12, fill=SIG, weight=600)
    s.text(588, 268, 'on/off', 12, fill=SIG, weight=600)
    s.text(588, 408, 'estado', 12, fill=SIG, weight=600)
    s.wire([(870, 275), (928, 275)], INK, 2.6, arrow=True)
    s.text(899, 267, 'latas', 12, 'middle', 600)
    s.wire([(985, 320), (985, 415), (872, 415)], INK, 1.8, dash='4 4', arrow=True)
    s.text(978, 440, 'color de la lata', 11.5, 'end', fill=MUTED)
    s.wire([(410, 420), (410, 332)], VBAT, 3, arrow=True)
    s.wire([(520, 455), (610, 455), (610, 160), (638, 160)], VBAT, 3, arrow=True)
    s.wire([(610, 300), (638, 300)], VBAT, 3, arrow=True)
    s.wire([(610, 440), (638, 440)], VBAT, 3, arrow=True)
    s.text(530, 477, 'energía', 12, fill=VBAT, weight=600)
    s.wire([(115, 170), (115, 200), (250, 200), (250, 60), (755, 60), (755, 88)], '#8b8b7a', 2, dash='3 4')
    s.text(260, 78, 'soporte mecánico de todos los subsistemas', 11.5, fill=MUTED)
    s.legend(530, [(SIG, 'Información / control'), (VBAT, 'Energía'), (INK, 'Flujo de material')])
    s.save('arquitectura-general.svg')


def main():
    p = pins()
    arquitectura()
    bloques()
    alimentacion()
    traccion(p)
    recoleccion(p)
    adaptacion(p)
    software()
    flujo()
    print('Diagramas generados en', OUT.relative_to(ROOT))


if __name__ == '__main__':
    main()
