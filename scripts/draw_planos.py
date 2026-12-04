"""Planos de fabricación acotados a partir de los STEP de cad/piezas.

Proyecta cada pieza con eliminación de líneas ocultas (OpenCascade HLR),
coloca las vistas en una hoja A4 horizontal (tercer ángulo), agrega cotas y
cuadro de rótulo, y exporta SVG (docs/assets/planos). build_docs.py no lo
llama porque requiere CadQuery; ejecutarlo a mano tras cambiar un STEP:

    pip install cadquery playwright
    python scripts/draw_planos.py
"""
from pathlib import Path
import math
import numpy as np
import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from OCP.BRepLib import BRepLib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets/planos'
W, H = 297, 210
FECHA = '04/12/2026'
FONT = 'font-family="Arial,Helvetica,sans-serif"'


def norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def hlr(shape, N, X):
    algo = HLRBRep_Algo()
    algo.Add(shape.wrapped)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*N), gp_Dir(*X))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    out = {'v': [], 'h': []}
    for key, comps in (('v', [h.VCompound(), h.OutLineVCompound()]), ('h', [h.HCompound(), h.OutLineHCompound()])):
        for c in comps:
            if c.IsNull():
                continue
            BRepLib.BuildCurves3d_s(c)
            for e in cq.Shape.cast(c).Edges():
                n = 2 if e.geomType() == 'LINE' else 48
                try:
                    pts = [e.positionAt(t) for t in np.linspace(0, 1, n)]
                except Exception:
                    try:
                        pts = [e.positionAt(t, mode='parameter') for t in np.linspace(0, 1, n)]
                    except Exception:
                        continue
                out[key].append([(p.x, p.y) for p in pts])
    return out


class View:
    """Vista proyectada: N = dirección hacia el observador, X = eje horizontal."""

    def __init__(self, shape, N, X, scale, left, top, label, clip=None, lab=9):
        self.N, self.X = norm(N), norm(X)
        self.Y = cross(self.N, self.X)
        self.s, self.label = scale, label
        self.lines = hlr(shape, self.N, self.X)
        pts = [p for pl in self.lines['v'] + self.lines['h'] for p in pl]
        self.umin = min(p[0] for p in pts)
        self.umax = max(p[0] for p in pts)
        self.vmin = min(p[1] for p in pts)
        self.vmax = max(p[1] for p in pts)
        self.clip = clip
        self.lab = lab
        if clip:
            self.umin, self.umax, self.vmin, self.vmax = clip
        self.left = left
        self.bottom = top + (self.vmax - self.vmin) * scale

    def uv(self, P):
        return dot(P, self.X), dot(P, self.Y)

    def sheet(self, u, v):
        return self.left + (u - self.umin) * self.s, self.bottom - (v - self.vmin) * self.s

    def p(self, P):
        return self.sheet(*self.uv(P))

    @property
    def size(self):
        return (self.umax - self.umin) * self.s, (self.vmax - self.vmin) * self.s

    def svg(self, uid):
        parts = []
        clip = ''
        if self.clip:
            x0, y1 = self.sheet(self.umin, self.vmin)
            x1, y0 = self.sheet(self.umax, self.vmax)
            parts.append(f'<clipPath id="c{uid}"><rect x="{x0:.2f}" y="{y0:.2f}" width="{x1-x0:.2f}" height="{y1-y0:.2f}"/></clipPath>')
            clip = f' clip-path="url(#c{uid})"'
            parts.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1-x0:.2f}" height="{y1-y0:.2f}" fill="none" stroke="#000" stroke-width="0.25" stroke-dasharray="4 1 1 1"/>')
        parts.append(f'<g{clip}>')
        for key, attrs in (('h', 'stroke="#555" stroke-width="0.22" stroke-dasharray="1.6 0.8"'), ('v', 'stroke="#000" stroke-width="0.45"')):
            for pl in self.lines[key]:
                d = 'M' + ' L'.join('%.2f %.2f' % self.sheet(u, v) for u, v in pl)
                parts.append(f'<path d="{d}" fill="none" {attrs} stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append('</g>')
        w, h = self.size
        parts.append(f'<text x="{self.left + w/2:.1f}" y="{self.bottom + self.lab:.1f}" font-size="3.2" text-anchor="middle" font-weight="bold">{self.label}</text>')
        return ''.join(parts)


# ---------------------------------------------------------------- cotas
def fmt(x):
    return ('%.2f' % x).rstrip('0').rstrip('.')


def arrow(x, y, ang):
    a1, a2 = ang + math.radians(160), ang - math.radians(160)
    L = 2.2
    return (f'<path d="M{x:.2f} {y:.2f} L{x + L*math.cos(a1):.2f} {y + L*math.sin(a1):.2f} '
            f'L{x + L*math.cos(a2):.2f} {y + L*math.sin(a2):.2f} Z" fill="#000"/>')


def dim(view, P1, P2, kind, off, text=None):
    """Cota lineal. kind: 'h' horizontal, 'v' vertical. off en mm de hoja
    (h: positivo = hacia abajo; v: positivo = hacia la derecha)."""
    x1, y1 = view.p(P1)
    x2, y2 = view.p(P2)
    u1, v1 = view.uv(P1)
    u2, v2 = view.uv(P2)
    out = []
    st = 'stroke="#000" stroke-width="0.18"'
    if kind == 'h':
        yd = (max(y1, y2) if off > 0 else min(y1, y2)) + off
        val = abs(u2 - u1)
        for x, y in ((x1, y1), (x2, y2)):
            out.append(f'<line x1="{x:.2f}" y1="{y + math.copysign(0.8, off):.2f}" x2="{x:.2f}" y2="{yd + math.copysign(1.5, off):.2f}" {st}/>')
        a, b = sorted((x1, x2))
        out.append(f'<line x1="{a:.2f}" y1="{yd:.2f}" x2="{b:.2f}" y2="{yd:.2f}" {st}/>')
        if b - a > 6:
            out += [arrow(a, yd, math.pi), arrow(b, yd, 0)]
        else:
            out += [arrow(a, yd, 0), arrow(b, yd, math.pi)]
            out.append(f'<line x1="{a-5:.2f}" y1="{yd:.2f}" x2="{b+5:.2f}" y2="{yd:.2f}" {st}/>')
        tx = (a + b) / 2 if b - a > 9 else b + 2.5 + len(text or fmt(val)) * 1.0
        out.append(f'<text x="{tx:.2f}" y="{yd - 0.9:.2f}" font-size="2.8" text-anchor="middle">{text or fmt(val)}</text>')
    else:
        xd = (max(x1, x2) if off > 0 else min(x1, x2)) + off
        val = abs(v2 - v1)
        for x, y in ((x1, y1), (x2, y2)):
            out.append(f'<line x1="{x + math.copysign(0.8, off):.2f}" y1="{y:.2f}" x2="{xd + math.copysign(1.5, off):.2f}" y2="{y:.2f}" {st}/>')
        a, b = sorted((y1, y2))
        out.append(f'<line x1="{xd:.2f}" y1="{a:.2f}" x2="{xd:.2f}" y2="{b:.2f}" {st}/>')
        if b - a > 6:
            out += [arrow(xd, a, -math.pi / 2), arrow(xd, b, math.pi / 2)]
        else:
            out += [arrow(xd, a, math.pi / 2), arrow(xd, b, -math.pi / 2)]
            out.append(f'<line x1="{xd:.2f}" y1="{a-5:.2f}" x2="{xd:.2f}" y2="{b+5:.2f}" {st}/>')
        ty = (a + b) / 2
        out.append(f'<text x="{xd - 0.9:.2f}" y="{ty:.2f}" font-size="2.8" text-anchor="middle" transform="rotate(-90 {xd - 0.9:.2f} {ty:.2f})">{text or fmt(val)}</text>')
    return ''.join(out)


def angle(view, V, A, B, r, text):
    """Cota angular con vértice V y rayos hacia A y B (puntos 3D)."""
    xv, yv = view.p(V)
    xa, ya = view.p(A)
    xb, yb = view.p(B)
    t1 = math.atan2(ya - yv, xa - xv)
    t2 = math.atan2(yb - yv, xb - xv)
    st = 'stroke="#000" stroke-width="0.18" fill="none"'
    p1 = (xv + r * math.cos(t1), yv + r * math.sin(t1))
    p2 = (xv + r * math.cos(t2), yv + r * math.sin(t2))
    sweep = 1 if ((t2 - t1) % (2 * math.pi)) < math.pi else 0
    out = [f'<path d="M{p1[0]:.2f} {p1[1]:.2f} A{r} {r} 0 0 {sweep} {p2[0]:.2f} {p2[1]:.2f}" {st}/>']
    for t in (t1, t2):
        out.append(f'<line x1="{xv:.2f}" y1="{yv:.2f}" x2="{xv + (r+2)*math.cos(t):.2f}" y2="{yv + (r+2)*math.sin(t):.2f}" stroke="#000" stroke-width="0.18"/>')
    tm = t1 + (((t2 - t1) % (2 * math.pi)) if sweep else -((t1 - t2) % (2 * math.pi))) / 2
    out.append(f'<text x="{xv + (r+4.5)*math.cos(tm):.2f}" y="{yv + (r+4.5)*math.sin(tm) + 1:.2f}" font-size="2.8" text-anchor="middle">{text}</text>')
    return ''.join(out)


def note(view, P, dx, dy, text):
    x, y = view.p(P)
    tx, ty = x + dx, y + dy
    anchor = 'start' if dx >= 0 else 'end'
    st = 'stroke="#000" stroke-width="0.18"'
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.5" fill="#000"/>'
            f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{tx:.2f}" y2="{ty:.2f}" {st}/>'
            f'<line x1="{tx:.2f}" y1="{ty:.2f}" x2="{tx + (12 if dx >= 0 else -12):.2f}" y2="{ty:.2f}" {st}/>'
            f'<text x="{tx + (1 if dx >= 0 else -1):.2f}" y="{ty - 0.9:.2f}" font-size="2.8" text-anchor="{anchor}">{text}</text>')


# ---------------------------------------------------------------- hoja
def sheet(num, total, title, codigo, material, escala, masa, notas, body):
    tb_x, tb_y, tb_w, tb_h = W - 10 - 120, H - 10 - 34, 120, 34
    rows = [
        ('Proyecto', 'Robot limpia playas · Integración Mecatrónica'),
        ('Pieza', title),
        ('Material', material),
        ('Escala', escala),
    ]
    tb = [f'<rect x="{tb_x}" y="{tb_y}" width="{tb_w}" height="{tb_h}" fill="#fff" stroke="#000" stroke-width="0.5"/>']
    for i, (k, v) in enumerate(rows):
        y = tb_y + i * 6.5
        tb.append(f'<line x1="{tb_x}" y1="{y + 6.5}" x2="{tb_x + tb_w}" y2="{y + 6.5}" stroke="#000" stroke-width="0.25"/>')
        tb.append(f'<text x="{tb_x + 2}" y="{y + 4.5}" font-size="2.4" fill="#444">{k}</text>')
        tb.append(f'<text x="{tb_x + 20}" y="{y + 4.6}" font-size="3.1" font-weight="{"bold" if k == "Pieza" else "normal"}">{v}</text>')
    y = tb_y + 26
    tb.append(f'<line x1="{tb_x + 20}" y1="{tb_y}" x2="{tb_x + 20}" y2="{y}" stroke="#000" stroke-width="0.25"/>')
    cells = [('Código', codigo, 30), ('Unidades', 'mm', 18), ('Masa sólida PLA', masa, 24), ('Fecha', FECHA, 24), ('Hoja', f'{num}/{total}', 24)]
    x = tb_x
    for k, v, w in cells:
        tb.append(f'<rect x="{x}" y="{y}" width="{w}" height="8" fill="none" stroke="#000" stroke-width="0.25"/>')
        tb.append(f'<text x="{x + 1.5}" y="{y + 3}" font-size="2.2" fill="#444">{k}</text>')
        tb.append(f'<text x="{x + 1.5}" y="{y + 6.8}" font-size="3">{v}</text>')
        x += w
    # símbolo de tercer ángulo
    sx, sy = tb_x - 26, H - 20
    tb.append(f'<g stroke="#000" stroke-width="0.3" fill="none"><path d="M{sx} {sy-3} L{sx+8} {sy-5} L{sx+8} {sy+5} L{sx} {sy+3} Z"/>'
              f'<line x1="{sx-2}" y1="{sy}" x2="{sx+10}" y2="{sy}" stroke-dasharray="2 0.6 0.6 0.6"/>'
              f'<circle cx="{sx+17}" cy="{sy}" r="5"/><circle cx="{sx+17}" cy="{sy}" r="3"/></g>'
              f'<text x="{sx+7}" y="{sy+9}" font-size="2.3" text-anchor="middle">Tercer ángulo</text>')
    nt = [f'<text x="12" y="{H - 10 - 4.2*len(notas) - 3}" font-size="2.8" font-weight="bold">Notas</text>']
    for i, n in enumerate(notas):
        nt.append(f'<text x="12" y="{H - 10 - 4.2*(len(notas) - i - 1) - 1.5}" font-size="2.7">{i + 1}. {n}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm" {FONT}>'
            f'<title>Plano {codigo} · {title}</title>'
            f'<rect width="{W}" height="{H}" fill="#fff"/>'
            f'<rect x="5" y="5" width="{W-10}" height="{H-10}" fill="none" stroke="#000" stroke-width="0.7"/>'
            + body + ''.join(nt) + ''.join(tb) + '</svg>')


def load(name):
    return cq.importers.importStep(str(ROOT / f'cad/piezas/{name}.step')).val()


def masa(shape, rho=1.24):
    return f'{shape.Volume() / 1000 * rho:.0f} g'


# ---------------------------------------------------------------- piezas
def carroceria(n, total):
    sh = load('Carroceria_RC_190x200x120_v1')
    s = 1 / 3
    T = View(sh, (0, 0, 1), (1, 0, 0), s, 30, 18, 'VISTA SUPERIOR')
    P = View(sh, (0, -1, 0), (1, 0, 0), s, 30, 106, 'VISTA LATERAL', lab=21)
    R = View(sh, (1, 0, 0), (0, 1, 0), s, 128, 106, 'VISTA POSTERIOR')
    I = View(sh, (-1, -1, 1), (1, -1, 0), 0.32, 180, 18, 'ISOMÉTRICO (1:3.1)')
    b = [v.svg(i) for i, v in enumerate((P, T, R, I))]
    y0 = -100
    b += [dim(P, (0, y0, 0), (190, y0, 0), 'h', 14),
          dim(P, (0, y0, 0), (52, y0, 0), 'h', 7),
          dim(P, (0, y0, 12), (75, y0, 120), 'h', -6),
          dim(P, (75, y0, 120), (125, y0, 120), 'h', -6),
          dim(P, (125, y0, 120), (155, y0, 65), 'h', -6),
          dim(P, (155, y0, 65), (190, y0, 65), 'h', -6),
          dim(P, (190, y0, 0), (190, y0, 65), 'v', 6),
          dim(P, (190, y0, 0), (125, y0, 120), 'v', 14),
          dim(P, (0, y0, 0), (0, y0, 12), 'v', -5),
          angle(P, (0, y0, 12), (40, y0, 12), (75, y0, 120), 10, '55.2°'),
          angle(P, (155, y0, 65), (125, y0, 120), (128, y0, 65), 9, '61.4°'),
          dim(T, (190, -100, 0), (190, 100, 0), 'v', 6),
          dim(T, (190, -97, 0), (190, 97, 0), 'v', 14),
          note(T, (30, 98.5, 0), 12, -6, 'Pared lateral e = 3'),
          dim(R, (0, -100, 120), (0, 100, 120), 'h', -6),
          dim(R, (0, 100, 117), (0, 100, 120), 'v', 6),
          dim(R, (190, 100, 0), (190, 100, 5), 'v', 6)]
    notas = ['Pieza de PLA por impresión FDM. Tolerancia general ±0.3 salvo indicación.',
             'Espesores: paredes laterales, techo y respaldo 3; piso 5 (desde x = 52).',
             'Frente abierto: hueco para la rampa y entrada de latas a la tolva.',
             'Líneas discontinuas: aristas ocultas.']
    return sheet(n, total, 'Carrocería con tolva', 'RLP-01', 'PLA', '1:3', masa(sh), notas, ''.join(b))


def base(n, total):
    sh = load('Base_hueca_RC_138x72x20_v1')
    s = 1
    T = View(sh, (0, 0, 1), (1, 0, 0), s, 30, 22, 'VISTA SUPERIOR')
    P = View(sh, (0, -1, 0), (1, 0, 0), s, 30, 128, 'VISTA LATERAL', lab=21)
    R = View(sh, (1, 0, 0), (0, 1, 0), s, 205, 128, 'VISTA POSTERIOR')
    I = View(sh, (-1, -1, 1), (1, -1, 0), 0.6, 190, 22, 'ISOMÉTRICO (1:1.7)')
    b = [v.svg(i) for i, v in enumerate((P, T, R, I))]
    b += [dim(P, (0, -36, 0), (138, -36, 0), 'h', 12),
          dim(P, (136, -36, 20), (138, -36, 20), 'h', -6, '2'),
          dim(P, (0, -36, 0), (0, -36, 20), 'v', -6),
          dim(T, (138, -36, 20), (138, 36, 20), 'v', 7),
          dim(R, (0, -36, 20), (0, 36, 20), 'h', -6),
          dim(R, (0, 36, 0), (0, 36, 20), 'v', 6),
          note(P, (60, -36, 2), 20, 22, 'Cavidad interior 136 × 68 × 16, pared 2')]
    notas = ['Pieza de PLA por impresión FDM. Tolerancia general ±0.3 salvo indicación.',
             'Tubo rectangular de pared 2, abierto en el extremo x = 0 y cerrado en x = 138.',
             'Une el panel del chasis de orugas con la carrocería.',
             'Líneas discontinuas: aristas ocultas.']
    return sheet(n, total, 'Base hueca', 'RLP-02', 'PLA', '1:1', masa(sh), notas, ''.join(b))


def rampa(n, total):
    sh = load('Rampa_peine_6_barras_35grados_v1')
    s = 0.5
    T = View(sh, (0, 0, 1), (0, -1, 0), s, 30, 25, 'VISTA SUPERIOR')
    F = View(sh, (-1, 0, 0), (0, -1, 0), s, 30, 108, 'VISTA FRONTAL', lab=21)
    L = View(sh, (0, -1, 0), (1, 0, 0), s, 150, 108, 'VISTA LATERAL', lab=21)
    D = View(sh, (0, -1, 0), (1, 0, 0), 2, 145, 22, 'DETALLE A (2:1)', clip=(84, 118, 47, 72))
    I = View(sh, (-1, -1, 1), (1, -1, 0), 0.28, 222, 22, 'ISOMÉTRICO (1:3.6)')
    b = [v.svg(i) for i, v in enumerate((F, T, L, D, I))]
    b += [dim(F, (0, 95, 0), (0, -95, 0), 'h', 12),
          dim(F, (0, -95, 0), (0, -95, 70), 'v', 6),
          dim(T, (40, 87.5, 0), (40, 52.5, 0), 'h', -8, '35'),
          dim(T, (40, -83.5, 0), (40, -91.5, 0), 'h', -16, '8'),
          dim(T, (40, -56.5, 0), (40, -83.5, 0), 'h', -16, '27'),
          dim(T, (116.26, 95, 0), (116.26, 40, 0), 'h', -6, '55'),
          dim(T, (116.26, 40, 0), (116.26, -40, 0), 'h', -6, '80'),
          dim(T, (0, -95, 0), (116.26, -95, 0), 'v', 7),
          dim(T, (0, -95, 0), (86.26, -95, 0), 'v', 15),
          dim(L, (0, -95, 0), (116.26, -95, 0), 'h', 12, '116.26'),
          angle(L, (0, -95, 0), (40, -95, 0), (60, -95, 42.0), 14, '35°'),
          dim(D, (86.26, -95, 70), (98.26, -95, 70), 'h', -5, '12'),
          dim(D, (98.26, -95, 65), (116.26, -95, 65), 'h', -12, '18'),
          dim(D, (116.26, -95, 61), (116.26, -95, 65), 'v', 5, '4'),
          dim(D, (86.26, -95, 49.39), (86.26, -95, 70), 'v', -5, '20.61')]
    notas = ['Pieza de PLA por impresión FDM. Tolerancia general ±0.3 salvo indicación.',
             'Barra: ancho 6.4 en la punta, 8 en el tramo central y 12 en la raíz; espesor 8 normal a la pendiente.',
             'Pestañas de montaje de 55 × 18 × 4 en ambos lados, esquinas R2.',
             'Separación libre entre barras: 27 en el tramo central. Puntas con redondeo R0.6.']
    return sheet(n, total, 'Rampa de 6 barras a 35°', 'RLP-03', 'PLA', '1:2', masa(sh), notas, ''.join(b))


def eje(n, total):
    sh = load('Eje_recolector_200mm_v1')
    P = View(sh, (0, -1, 0), (1, 0, 0), 1, 40, 40, 'VISTA FRONTAL (1:1)', lab=24)
    A = View(sh, (-1, 0, 0), (0, -1, 0), 5, 30, 95, 'VISTA A (5:1)')
    D = View(sh, (0, -1, 0), (1, 0, 0), 4, 120, 95, 'DETALLE B (4:1)', clip=(-1, 18, -7, 7))
    E = View(sh, (0, -1, 0), (1, 0, 0), 4, 210, 95, 'DETALLE C (4:1)', clip=(183, 201, -7, 7))
    b = [v.svg(i) for i, v in enumerate((P, A, D, E))]
    y = 0
    b += [dim(P, (0, y, -6), (200, y, -6), 'h', 16),
          dim(P, (0, y, -5), (12, y, -5), 'h', 8),
          dim(P, (15, y, -6), (187, y, -6), 'h', 8, '172'),
          dim(P, (190, y, -3), (200, y, -3), 'h', 8),
          note(P, (100, y, 6), 8, -10, 'Ø12'),
          dim(A, (0, -2.2, -2.06), (0, 2.2, -2.06), 'h', 14, '4.4'),
          dim(A, (0, 5, 0), (0, -5, 0), 'h', -8, 'Ø10'),
          note(A, (0, -2.13, 2.13), 12, -14, 'Ø6.03'),
          dim(D, (0, y, 5), (9, y, 3.02), 'h', -9, '9'),
          dim(D, (12, y, -5), (15, y, -6), 'h', 9, '3'),
          dim(D, (17, y, -6), (17, y, 6), 'v', 6, 'Ø12'),
          dim(D, (4, y, -5), (4, y, 5), 'v', -12, 'Ø10'),
          dim(E, (187, y, -6), (190, y, -3), 'h', 9, '3'),
          dim(E, (195, y, -3), (195, y, 3), 'v', 30, 'Ø6'),
          note(E, (200, y, 2.7), -4, -16, '0.3 × 45°'),
          note(E, (188.5, y, 4.5), -8, -10, '3 × 45°')]
    notas = ['Pieza de PLA por impresión FDM. Tolerancia general ±0.3; Ø6 y alojamiento: ±0.1.',
             'Alojamiento doble D (Ø6.03, entre caras 4.4, profundidad 9) para el eje del motorreductor TT.',
             'Extremo Ø6 × 10 apoya en la carrocería. Cono de transición Ø10 → Ø12 en 3.',
             'Los haces de cerdas se fijan sobre el tramo Ø12 de 172.']
    return sheet(n, total, 'Eje de la escobilla', 'RLP-04', 'PLA', '1:1 (detalles indicados)', masa(sh), notas, ''.join(b))


def ensamble(n, total):
    sh = cq.importers.importStep(str(ROOT / 'cad/original/Robot_recolector_ensamble_v1.step')).val()
    bb = sh.BoundingBox()
    T = View(sh, (0, 0, 1), (1, 0, 0), 0.25, 30, 20, 'VISTA SUPERIOR (1:4)')
    P = View(sh, (0, -1, 0), (1, 0, 0), 0.25, 30, 100, 'VISTA LATERAL (1:4)', lab=19)
    I = View(sh, (-1, -1, 1), (1, -1, 0), 0.28, 172, 68, 'ISOMÉTRICO (1:3.6)')
    b = [v.svg(i) for i, v in enumerate((I, P, T))]
    b += [dim(P, (bb.xmin, bb.ymin, bb.zmin), (bb.xmax, bb.ymin, bb.zmin), 'h', 10, f'{bb.xlen:.1f}'),
          dim(P, (bb.xmax, bb.ymin, bb.zmin), (bb.xmax, bb.ymin, bb.zmax), 'v', 6, f'{bb.zlen:.1f}'),
          dim(T, (bb.xmax, bb.ymin, bb.zmax), (bb.xmax, bb.ymax, bb.zmax), 'v', 6, f'{bb.ylen:.1f}')]
    lista = [('RLP-01', 'Carrocería con tolva', 'PLA', 1), ('RLP-02', 'Base hueca', 'PLA', 1),
             ('RLP-03', 'Rampa de 6 barras a 35°', 'PLA', 1), ('RLP-04', 'Eje de la escobilla', 'PLA', 1),
             ('—', 'Chasis de orugas con panel', 'Aluminio 2 mm', 1), ('—', 'Motorreductor 33GB-520 12 V', 'Comercial', 2),
             ('—', 'Motorreductor TT', 'Comercial', 1)]
    x0, y0 = 160, 16
    rows = [f'<text x="{x0}" y="{y0}" font-size="3.2" font-weight="bold">Lista de piezas</text>']
    for i, r in enumerate([('Código', 'Descripción', 'Material', 'Cant.')] + lista):
        y = y0 + 5 + i * 5
        for (x, t) in zip((x0, x0 + 18, x0 + 70, x0 + 100), r):
            rows.append(f'<text x="{x}" y="{y}" font-size="2.7" font-weight="{"bold" if i == 0 else "normal"}">{t}</text>')
        rows.append(f'<line x1="{x0}" y1="{y + 1.4}" x2="{x0 + 112}" y2="{y + 1.4}" stroke="#000" stroke-width="0.15"/>')
    notas = ['Envolvente del ensamble CAD de referencia; cabe en el cubo de 500 del reglamento TMR.',
             'El ensamble conserva un eje de referencia de 230; la pieza fabricada es RLP-04 (200).',
             'Electrónica y batería no se muestran.']
    return sheet(n, total, 'Ensamble general', 'RLP-00', 'Varios', 'Indicada en cada vista', '—', notas, ''.join(b + rows))


SHEETS = [('RLP-00-ensamble', ensamble), ('RLP-01-carroceria', carroceria), ('RLP-02-base', base),
          ('RLP-03-rampa', rampa), ('RLP-04-eje', eje)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []
    for i, (name, fn) in enumerate(SHEETS, 1):
        svg = fn(i, len(SHEETS))
        (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')
        files.append(OUT / f'{name}.svg')
        print('plano', name)
    export(files)
    copia = ROOT / 'cad/planos'
    copia.mkdir(exist_ok=True)
    (copia / 'planos-robot-limpia-playas.pdf').write_bytes((OUT / 'planos-robot-limpia-playas.pdf').read_bytes())


def export(files):
    """PDF de todas las hojas y PNG de vista previa (Chrome headless vía Playwright)."""
    from playwright.sync_api import sync_playwright
    pages = ''.join(f'<div class="p">{f.read_text(encoding="utf-8")}</div>' for f in files)
    html = ('<html><head><style>@page{size:297mm 210mm;margin:0}body{margin:0}'
            '.p{width:297mm;height:210mm;page-break-after:always;overflow:hidden}.p svg{display:block}</style></head>'
            f'<body>{pages}</body></html>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--headless=new'])
        pg = b.new_page(viewport={'width': 1403, 'height': 992})
        pg.set_content(html)
        pg.pdf(path=str(OUT / 'planos-robot-limpia-playas.pdf'), width='297mm', height='210mm', print_background=True)
        for f in files:
            pg.set_content(f'<html><body style="margin:0">{f.read_text(encoding="utf-8").replace("297mm", "1403px").replace("210mm", "992px")}</body></html>')
            pg.locator('svg').screenshot(path=str(OUT / f'{f.stem}.png'))
        b.close()


if __name__ == '__main__':
    main()
