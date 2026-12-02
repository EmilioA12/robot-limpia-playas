"""Genera la página de documentación a partir de contenido y datos del proyecto."""
from pathlib import Path
from html.parser import HTMLParser
import json, html, shutil, csv, re
import markdown
from render_pcb_previews import render_previews
ROOT=Path(__file__).resolve().parents[1]
pages=json.loads((ROOT/'datos/navegacion.json').read_text())
criteria=json.loads((ROOT/'datos/criterios.json').read_text())
assert len(criteria)==31 and len({c['id'] for c in criteria})==31
weights=sum(c['peso'] for c in criteria)
esc=html.escape
matrix='''# Matriz de evaluación

Organizamos esta página para cubrir los **31 criterios** de la rúbrica. La estructura nos ayuda a completar la entrega; para acreditar cada criterio debemos incorporar y verificar su evidencia.

<div class="notice"><strong>Estado documental: en desarrollo.</strong> Ya contamos con el CAD y los bocetos originales. Conforme avancemos, incorporaremos las fotografías, los planos, la electrónica, el código y los resultados que aún nos faltan. No asignamos una calificación a este borrador.</div>

[Consultar rúbrica oficial](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html) · [Descargar matriz](assets/matriz_evaluacion.csv)

'''
groups=[('Concepto y definición',1,4),('Mecánica y fabricación',5,12),('Electrónica',13,18),('Programación e interfaz',19,24),('Integración y pruebas',25,29),('Conclusiones y entrega',30,31)]
for title,start,end in groups:
 matrix+=f'## {title}\n\n| Criterio | Apartado | Peso | Evidencia |\n|---|---|---|---|\n'
 for c in criteria[start-1:end]:
  state=c['estado']
  matrix+=f"| {c['id']} | [{c['criterio']}]({c['seccion']}.html#{c['id']}) | {c['peso']} | {state} |\n"
 matrix+='\n'
matrix+=f'Los pesos de la rúbrica suman **{weights} puntos**. Aunque ya incluimos un apartado para cada criterio, debemos revisar y completar la evidencia de la versión que presentemos.\n'
(ROOT/'contenido/evaluacion.md').write_text(matrix)
with (ROOT/'datos/matriz_evaluacion.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=criteria[0].keys(),lineterminator="\n");w.writeheader();w.writerows(criteria)
assets=ROOT/'docs/assets';assets.mkdir(parents=True,exist_ok=True)
for src,name in [('cad/original/Robot_recolector_ensamble_v1.step','Robot_recolector_ensamble_v1.step'),('cad/derivados/modelo.json','modelo.json'),('cad/derivados/inspeccion.json','inspeccion.json'),('datos/matriz_evaluacion.csv','matriz_evaluacion.csv'),('datos/bom_mecanica.csv','bom_mecanica.csv'),('datos/bom_electronica.csv','bom_electronica.csv'),('datos/conexiones.csv','conexiones.csv'),('datos/resultados_pruebas.csv','resultados_pruebas.csv'),('plantillas/registro_prueba.md','registro_prueba.md')]:shutil.copyfile(ROOT/src,assets/name)
evidence_assets=assets/'evidencias';evidence_assets.mkdir(parents=True,exist_ok=True)
for src,name in [
 ('evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf','Integracion_y_Pruebas_Robot_Limpiaplayas.pdf'),
 ('evidencias/Recoleccion_C3_V8.zip','Recoleccion_C3_V8.zip'),
 ('evidencias/Traccion_C3_V8.zip','Traccion_C3_V8.zip'),
 ('evidencias/WhatsApp Image 2026-12-02 at 12.55.40 (1).jpeg','foto-montaje-compartimento.jpeg'),
 *[(f'evidencias/fotos-reporte/{name}',name) for name in [
  'cableado-en-tolva.jpg','ensamble-en-laboratorio.jpg','motor-y-eje-recolector.jpg',
  'prueba-control-orugas.jpg','prueba-recoleccion-lata.jpg'
 ]]
]:shutil.copyfile(ROOT/src,evidence_assets/name)
render_previews(evidence_assets)
class PlainText(HTMLParser):
 def __init__(self): super().__init__();self.parts=[]
 def handle_data(self,data): self.parts.append(data)
search=[]
for i,(slug,title) in enumerate(pages):
 md=markdown.Markdown(extensions=['tables','fenced_code','toc'])
 body=md.convert((ROOT/'contenido'/f'{slug}.md').read_text())
 relevant=[c for c in criteria if c['seccion']==slug]
 chips=''
 if relevant:
  chips='<div class="criterion-links" aria-label="Criterios en esta página"><span>Criterios:</span>'+''.join(f'<a href="#{c["id"]}">{c["id"]}</a>' for c in relevant)+'</div>'
  body+='<section class="evidence-section"><h2 id="evidencias">Evidencias para la evaluación</h2><p>Espacios para documentar cada requisito con los archivos y resultados del robot.</p>'
  for c in relevant:
   body+=f'<section class="evidence-item" id="{c["id"]}"><div class="evidence-heading"><span class="criterion-id">{c["id"]}</span><h3>{esc(c["criterio"])}</h3><span class="pending">{esc(c["estado"])}</span></div><p>{esc(c["documentar"])}</p>'
   if c.get('enlace_evidencia'):
    body+=f'<p class="available">{esc(c["evidencia"])} <a href="{esc(c["enlace_evidencia"],quote=True)}">Consultar documentación</a></p>'
   elif c['id'] in ['B05','B07']:body+='<p class="available">Ya contamos con el <a href="assets/Robot_recolector_ensamble_v1.step">ensamble STEP</a> y el <a href="mecanica.html#ensamble-recibido">visor 3D</a>. Aún debemos incorporar los demás elementos indicados.</p>'
   else:body+='<p class="evidence-placeholder">Aún debemos incorporar esta evidencia.</p>'
   body+='</section>'
  body+='</section>'
 nav=''.join(f'<a href="{s}.html"'+(' aria-current="page"' if s==slug else '')+f'>{esc(t)}</a>' for s,t in pages)
 toc=''.join(f'<a href="#{esc(t["id"])}">{esc(t["name"])}</a>' for t in md.toc_tokens[0].get('children',[]) if t['level']==2) if md.toc_tokens else ''
 if relevant:toc+='<a href="#evidencias">Evidencias por criterio</a>'
 pager='<nav class="pager" aria-label="Páginas del proyecto">'
 for j,label in [(i-1,'Anterior'),(i+1,'Siguiente')]:
  if 0<=j<len(pages):pager+=f'<a href="{pages[j][0]}.html"><small>{label}</small><span>{esc(pages[j][1])}</span></a>'
 pager+='</nav>'
 output=f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Documentación del robot limpia playas: diseño mecánico, electrónica, programación, integración y evidencias de evaluación."><meta name="theme-color" content="#175b59"><title>{esc(title)} · Robot limpia playas</title><link rel="stylesheet" href="assets/style.css"><script src="assets/site.js" defer></script></head>
<body><a class="skip" href="#contenido">Saltar al contenido</a><aside class="sidebar" id="sidebar"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">≈</span><span>ROBOT<strong>Limpia playas</strong></span></a><p class="aside-caption">Integración Mecatrónica</p><nav aria-label="Documentación">{nav}</nav><div class="aside-bottom">Documentación del proyecto<br>Actualizado · 2 diciembre 2026</div></aside>
<div class="page-shell"><header class="topbar"><button class="menu-button" type="button" aria-expanded="false" aria-controls="sidebar">Menú</button><span class="breadcrumb">Documentación / <strong>{esc(title)}</strong></span><div class="top-actions"><button class="search-button" type="button" id="open-search">Buscar</button><a href="https://github.com/EmilioA12/robot-limpia-playas">GitHub</a></div></header><div class="document-layout"><main id="contenido" tabindex="-1"><div class="page-label">PROYECTO DE INTEGRACIÓN</div>{chips}<article>{body}</article>{pager}<footer>Robot limpia playas · Documentación en desarrollo<br>Incorporamos los resultados y las evidencias conforme avanzamos en el proyecto.</footer></main><nav class="page-toc" aria-label="En esta página"><strong>En esta página</strong>{toc}</nav></div></div>
<dialog id="search-dialog" aria-labelledby="search-title"><div class="dialog-heading"><h2 id="search-title">Buscar en la documentación</h2><button type="button" id="close-search" aria-label="Cerrar búsqueda">Cerrar</button></div><label for="search-input">Tema, componente o criterio</label><input id="search-input" type="search" placeholder="Ej. recolección, electrónica, B16" autocomplete="off"><p id="search-status" role="status">Escribe para encontrar una sección.</p><ul id="search-results"></ul></dialog></body></html>'''
 (ROOT/'docs'/f'{slug}.html').write_text(output)
 plain=PlainText();plain.feed(body);search.append({'title':title,'url':f'{slug}.html','text':' '.join(plain.parts)})
 for c in relevant:search.append({'title':c['id']+' · '+c['criterio'],'url':f'{slug}.html#{c["id"]}','text':c['documentar']})
(assets/'search-index.json').write_text(json.dumps(search,ensure_ascii=False,separators=(',',':')))
(ROOT/'docs/.nojekyll').touch()
print(f'Generadas {len(pages)} páginas y {len(criteria)} apartados de evidencia. Pesos: {weights}.')
