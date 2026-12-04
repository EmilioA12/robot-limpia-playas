"""Render lightweight SVG previews from KiCad PCB files stored in ZIP archives."""
from __future__ import annotations

import html
import json
import math
import re
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOARDS = (
    (
        "electronica/kicad/Traccion_C3_V8.zip",
        "Traccion_C3_V8/Traccion_C3_V8.kicad_pcb",
        "Tracción · control de orugas",
        "pcb-traccion-c3-v8.svg",
    ),
    (
        "electronica/kicad/Recoleccion_C3_V8.zip",
        "Recoleccion_C3_V8/Recoleccion_C3_V8.kicad_pcb",
        "Recolección · sensores y motor",
        "pcb-recoleccion-c3-v8.svg",
    ),
)


def parse_sexpr(source: str) -> list:
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', source)
    position = 0

    def parse_item():
        nonlocal position
        token = tokens[position]
        position += 1
        if token != "(":
            return json.loads(token) if token.startswith('"') else token
        values = []
        while tokens[position] != ")":
            values.append(parse_item())
        position += 1
        return values

    return parse_item()


def items(node: list, key: str) -> list[list]:
    return [
        item for item in node
        if isinstance(item, list) and item and item[0] == key
    ]


def item(node: list, key: str) -> list | None:
    return next(iter(items(node, key)), None)


def point(node: list, key: str) -> tuple[float, float]:
    value = item(node, key)
    return float(value[1]), float(value[2])


def rotate(x: float, y: float, degrees: float) -> tuple[float, float]:
    angle = math.radians(degrees)
    return (
        x * math.cos(angle) - y * math.sin(angle),
        x * math.sin(angle) + y * math.cos(angle),
    )


def stitch_outline(edges: list[list]) -> list[tuple[float, float]]:
    pending = [(point(edge, "start"), point(edge, "end")) for edge in edges]
    if not pending:
        raise ValueError("PCB layout is missing an Edge.Cuts outline")
    first_edge = pending.pop(0)
    outline = [first_edge[0], first_edge[1]]
    while pending:
        last = outline[-1]
        for index, (start, end) in enumerate(pending):
            if math.dist(last, start) < 0.02:
                outline.append(end)
                pending.pop(index)
                break
            if math.dist(last, end) < 0.02:
                outline.append(start)
                pending.pop(index)
                break
        else:
            raise ValueError("PCB Edge.Cuts outline is not a continuous loop")
    if math.dist(outline[-1], outline[0]) < 0.02:
        outline.pop()
    return outline


def render_board(source: str, title: str) -> str:
    board = parse_sexpr(source)
    edge_lines = [
        line for line in items(board, "gr_line")
        if item(line, "layer") and item(line, "layer")[1] == "Edge.Cuts"
    ]
    outline = stitch_outline(edge_lines)
    min_x = min(x for x, _ in outline)
    max_x = max(x for x, _ in outline)
    min_y = min(y for _, y in outline)
    max_y = max(y for _, y in outline)

    width, height = 1000, 770
    left, top, bottom = 76, 118, 92
    scale = min(
        (width - 2 * left) / (max_x - min_x),
        (height - top - bottom) / (max_y - min_y),
    )

    def svg_point(x: float, y: float) -> tuple[float, float]:
        return left + (x - min_x) * scale, top + (y - min_y) * scale

    path = "M " + " L ".join(
        f"{svg_point(x, y)[0]:.2f} {svg_point(x, y)[1]:.2f}"
        for x, y in outline
    ) + " Z"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        "<title id=\"title\">" + html.escape(title) + "</title>",
        '<desc id="description">Vista superior vectorial del diseño de PCB, generada desde su archivo KiCad. Diseño preliminar, no fabricado.</desc>',
        '<rect width="1000" height="770" rx="22" fill="#f3f6f5"/>',
        '<text x="54" y="52" fill="#123d3b" font-family="system-ui,sans-serif" font-size="26" font-weight="700">'
        + html.escape(title) + "</text>",
        '<rect x="705" y="27" width="240" height="34" rx="17" fill="#fff1d6"/>',
        '<text x="825" y="49" text-anchor="middle" fill="#8b5a11" font-family="system-ui,sans-serif" font-size="13" font-weight="700">DISEÑO PRELIMINAR · NO FABRICADO</text>',
        f'<defs><clipPath id="board-clip"><path d="{path}"/></clipPath></defs>',
        f'<path d="{path}" fill="#174f45" stroke="#0f342f" stroke-width="3"/>',
        '<g clip-path="url(#board-clip)">',
    ]

    for segment in items(board, "segment"):
        layer = item(segment, "layer")
        if not layer or layer[1] != "F.Cu":
            continue
        x1, y1 = svg_point(*point(segment, "start"))
        x2, y2 = svg_point(*point(segment, "end"))
        track_width = float(item(segment, "width")[1]) * scale
        out.append(
            f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" '
            f'fill="none" stroke="#e1ae53" stroke-width="{max(track_width, 1.4):.2f}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        )

    for footprint in items(board, "footprint"):
        anchor = item(footprint, "at")
        fx, fy = float(anchor[1]), float(anchor[2])
        rotation = float(anchor[3]) if len(anchor) > 3 else 0
        reference_property = next(
            (
                prop for prop in items(footprint, "property")
                if prop[1] == "Reference"
            ),
            None,
        )
        reference = reference_property[2] if reference_property else ""

        for fp_line in items(footprint, "fp_line"):
            layer = item(fp_line, "layer")
            if not layer or layer[1] not in ("F.Fab", "B.Fab"):
                continue
            local_start = point(fp_line, "start")
            local_end = point(fp_line, "end")
            sx, sy = rotate(*local_start, rotation)
            ex, ey = rotate(*local_end, rotation)
            x1, y1 = svg_point(fx + sx, fy + sy)
            x2, y2 = svg_point(fx + ex, fy + ey)
            out.append(
                f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" '
                'fill="none" stroke="#74a79a" stroke-width="1.2" opacity=".8"/>'
            )

        for pad in items(footprint, "pad"):
            local_x, local_y = point(pad, "at")
            px, py = rotate(local_x, local_y, rotation)
            cx, cy = svg_point(fx + px, fy + py)
            pad_size = item(pad, "size")
            pad_width, pad_height = float(pad_size[1]) * scale, float(pad_size[2]) * scale
            shape = pad[3]
            pad_at = item(pad, "at")
            angle = rotation + (float(pad_at[3]) if len(pad_at) > 3 else 0)
            if shape == "circle":
                out.append(
                    f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{min(pad_width, pad_height) / 2:.2f}" '
                    'fill="#e1ae53" stroke="#ffe0a0" stroke-width="1.2"/>'
                )
            else:
                out.append(
                    f'<rect x="{cx-pad_width/2:.2f}" y="{cy-pad_height/2:.2f}" '
                    f'width="{pad_width:.2f}" height="{pad_height:.2f}" '
                    f'rx="{min(pad_height / 2, 5):.2f}" transform="rotate({angle:.2f} {cx:.2f} {cy:.2f})" '
                    'fill="#e1ae53" stroke="#ffe0a0" stroke-width="1.2"/>'
                )
            if item(pad, "drill"):
                drill = float(item(pad, "drill")[1]) * scale
                out.append(
                    f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{drill/2:.2f}" fill="#174f45"/>'
                )

        if reference and reference != "H1":
            rx, ry = 0, -2.0
            if reference_property:
                prop_at = item(reference_property, "at")
                rx, ry = float(prop_at[1]), float(prop_at[2])
            rx, ry = rotate(rx, ry, rotation)
            tx, ty = svg_point(fx + rx, fy + ry)
            out.append(
                f'<text x="{tx:.2f}" y="{ty:.2f}" text-anchor="middle" '
                'fill="#f4f2dc" font-family="system-ui,sans-serif" font-size="11" font-weight="600">'
                + html.escape(reference) + "</text>"
            )

    out.extend([
        "</g>",
        '<path d="' + path + '" fill="none" stroke="#b2cec3" stroke-width="2"/>',
        '<text x="54" y="714" fill="#345b56" font-family="system-ui,sans-serif" font-size="15">Vista vectorial basada en el archivo .kicad_pcb incluido en el ZIP.</text>',
        '<text x="54" y="741" fill="#607b77" font-family="system-ui,sans-serif" font-size="13">Representa el diseño digital; no indica fabricación, montaje ni pruebas eléctricas.</text>',
        "</svg>",
    ])
    return "\n".join(out)


def render_previews(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for archive_name, pcb_name, title, output_name in BOARDS:
        with zipfile.ZipFile(ROOT / archive_name) as archive:
            pcb = archive.read(pcb_name).decode("utf-8")
        (output_dir / output_name).write_text(
            render_board(pcb, title), encoding="utf-8"
        )


if __name__ == "__main__":
    render_previews(ROOT / "docs/assets/evidencias")
