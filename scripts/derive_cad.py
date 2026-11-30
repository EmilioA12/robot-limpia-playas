"""Regenera solo malla e inspección. Requiere cadquery==2.7.0.
La vista PNG es un recurso de presentación y se conserva por separado.
"""
from pathlib import Path
import hashlib,json
import cadquery as cq
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'cad/original/Robot_recolector_ensamble_v1.step'
shape=cq.importers.importStep(str(source));box=shape.val().BoundingBox();meshes=[]
for solid in shape.solids().vals():
 vertices,faces=solid.tessellate(.6,.2)
 meshes.append({'positions':[round(c,4) for v in vertices for c in v.toTuple()],'indices':[i for f in faces for i in f]})
out=ROOT/'cad/derivados';out.mkdir(parents=True,exist_ok=True)
(out/'modelo.json').write_text(json.dumps(meshes,separators=(',',':')),encoding='utf-8')
report={'archivo':source.name,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'unidad':'mm','solidos':len(meshes),'extension_x_mm':box.xlen,'extension_y_mm':box.ylen,'extension_z_mm':box.zlen,'nota':'Extensiones en ejes CAD; no mediciones físicas. Verificar la unidad declarada en cualquier STEP nuevo antes de usar este script.'}
(out/'inspeccion.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
print('Derivados actualizados. Reconstruir docs con build_docs.py.')
