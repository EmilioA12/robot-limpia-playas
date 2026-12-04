"""Genera vistas geométricas (no fotografías) de los STEP de las piezas recibidas."""
from pathlib import Path
import json
import cadquery as cq,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection,Line3DCollection
ROOT=Path(__file__).resolve().parents[1];folder=ROOT/'cad/vistas'
for item in json.loads((folder/'inspeccion-piezas.json').read_text()):
 shape=cq.importers.importStep(str(ROOT/'cad/piezas'/Path(item['step_web']).name))
 fig=plt.figure(figsize=(9,5),dpi=110,facecolor='#f3f7f7');ax=fig.add_subplot(111,projection='3d',computed_zorder=False);ax.set_facecolor('#f3f7f7')
 triangles=[]
 for solid in shape.solids().vals():
  verts,faces=solid.tessellate(.25,.15);arr=np.array([v.toTuple() for v in verts]);triangles.extend(arr[np.array(faces)])
 triangles=np.array(triangles);norm=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-8)
 light=np.array([-1,-2,3]);light=light/np.linalg.norm(light);brightness=.65+.35*np.abs(norm@light);base=np.array([.20,.49,.47]);colors=brightness[:,None]*base+.13
 ax.add_collection3d(Poly3DCollection(triangles,facecolors=colors,edgecolors='none',zorder=1))
 lines=[]
 for edge in shape.edges().vals():
  pts=edge.sample(20)[0] if edge.geomType()!='LINE' else [edge.startPoint(),edge.endPoint()]
  points=[p.toTuple() for p in pts]
  lines.extend([[a,b] for a,b in zip(points,points[1:])])
 ax.add_collection3d(Line3DCollection(lines,colors='#244c4d',linewidths=.55,alpha=.65,zorder=2))
 b=item['bounds_xyz_mm'];dims=np.array(item['dimensions_xyz_mm']);center=np.array([(b[0]+b[1])/2,(b[2]+b[3])/2,(b[4]+b[5])/2]);limits=np.maximum(dims,dims.max()*.08)*1.12
 for setter,cen,dim in zip([ax.set_xlim,ax.set_ylim,ax.set_zlim],center,limits):setter(cen-dim/2,cen+dim/2)
 ax.set_box_aspect(limits);ax.set_proj_type('ortho');ax.view_init(elev=65 if item['id']=='rampa' else 26,azim=-45 if item['id']=='rampa' else (-55 if item['id']!='eje' else -75));ax.set_axis_off();fig.subplots_adjust(0,0,1,1)
 fig.savefig(folder/(item['id']+'-cad.png'),facecolor=fig.get_facecolor(),bbox_inches='tight',pad_inches=.05);plt.close(fig)
 print(item['id'],flush=True)
