"""Construye documentación estática; ejecutar desde cualquier directorio."""
from pathlib import Path
import json, html, shutil, csv
import markdown
ROOT = Path(__file__).resolve().parents[1]
pages=json.loads((ROOT/'datos/navegacion.json').read_text(encoding='utf-8'))
criteria=json.loads((ROOT/'datos/criterios.json').read_text(encoding='utf-8'))
assert len(criteria)==31 and len({x['id'] for x in criteria})==31
weights=sum(x['peso'] for x in criteria)
text='''# Matriz de evaluación

Se han organizado los **31 criterios obligatorios** de la rúbrica resumida v1.0.0. Esta tabla es un seguimiento documental, no una calificación otorgada. Ningún criterio se declara cumplido en esta entrega inicial.

Los pesos suman **%s puntos**. La puntuación ponderada solo debe calcularse con criterios totalmente verificados: 100 × suma de pesos cumplidos / suma de pesos obligatorios. Un borrador, una plantilla o un render no acreditan por sí mismos el criterio.

[Descargar matriz CSV](assets/matriz_evaluacion.csv) · [Rúbrica oficial](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html)

| ID | Criterio | Peso | Documentación | Estado / evidencia |
|---|---|---|---|---|
''' % weights
for c in criteria:
 text+=f"| {c['id']} | {c['criterio']} | {c['peso']} | [Abrir]({c['seccion']}.html) | {c['estado']}. {c['evidencia']} |\n"
text+='''
## Cómo actualizar

Editar `datos/criterios.json`, identificando responsable, versión física y enlace de evidencia. Reconstruir la documentación para actualizar el CSV y esta página. Mantener el estado pendiente mientras falte cualquier elemento exigido por el criterio.

Antes de la entrega, contrastar cada fila con el texto completo de la rúbrica oficial. Confirmar específicamente las versiones físicas, la tarjeta fabricada y los modos de operación requeridos.
'''
(ROOT/'contenido/evaluacion.md').write_text(text,encoding='utf-8')
with (ROOT/'datos/matriz_evaluacion.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=criteria[0].keys());w.writeheader();w.writerows(criteria)
assets=ROOT/'docs/assets'; assets.mkdir(parents=True,exist_ok=True)
for src,name in [('cad/original/Robot_recolector_ensamble_v1.step','Robot_recolector_ensamble_v1.step'),('cad/derivados/modelo.json','modelo.json'),('cad/derivados/inspeccion.json','inspeccion.json'),('datos/matriz_evaluacion.csv','matriz_evaluacion.csv')]:shutil.copyfile(ROOT/src,assets/name)
for slug,title in pages:
 body=markdown.markdown((ROOT/'contenido'/f'{slug}.md').read_text(encoding='utf-8'),extensions=['tables','fenced_code','toc'])
 nav=''.join(f'<a href="{s}.html"'+(' aria-current="page"' if s==slug else '')+f'>{html.escape(t)}</a>' for s,t in pages)
 output=f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Documentación del proyecto robot limpia playas: diseño, electrónica, programación y evaluación."><title>{html.escape(title)} · Robot limpia playas</title><link rel="stylesheet" href="assets/style.css"></head>
<body><a class="skip" href="#contenido">Saltar al contenido</a><aside><a class="brand" href="index.html"><span class="brand-icon">≈</span> ROBOT<br><strong>LIMPIA PLAYAS</strong></a><p class="aside-caption">INTEGRACIÓN MECATRÓNICA</p><nav aria-label="Documentación">{nav}</nav><div class="aside-bottom">v0.1 · En desarrollo<br>Actualizado: 30 noviembre 2026</div></aside><main id="contenido"><header class="topbar"><a href="https://github.com/EmilioA12/robot-limpia-playas">Repositorio en GitHub</a><span class="pill">Borrador técnico</span></header><article>{body}</article><footer>Robot limpia playas · Evidencias pendientes de validación · v0.1</footer></main></body></html>'''
 (ROOT/'docs'/f'{slug}.html').write_text(output,encoding='utf-8')
print(f'Generadas {len(pages)} páginas. {len(criteria)} criterios; suma de pesos {weights}.')
