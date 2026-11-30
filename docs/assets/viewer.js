import * as THREE from './vendor/three.module.js';
import { OrbitControls } from './vendor/OrbitControls.js';
const status=document.getElementById('status');
try {
 const host=document.getElementById('viewport');
 const renderer=new THREE.WebGLRenderer({antialias:true});
 renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));host.appendChild(renderer.domElement);
 renderer.setClearColor(0xedf3f1);
 const scene=new THREE.Scene();
 const camera=new THREE.PerspectiveCamera(40,1,0.1,10000);camera.up.set(0,0,1);
 const controls=new OrbitControls(camera,renderer.domElement);controls.enableDamping=true;
 scene.add(new THREE.HemisphereLight(0xffffff,0x6a7a78,2.3));
 const light=new THREE.DirectionalLight(0xffffff,3);light.position.set(300,-400,600);scene.add(light);
 const res=await fetch('modelo.json');if(!res.ok)throw new Error('No se encontró la malla');
 const parts=await res.json();const group=new THREE.Group();
 const material=new THREE.MeshStandardMaterial({color:0x69958b,roughness:.68,metalness:.08,side:THREE.DoubleSide});
 for(const part of parts){const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(part.positions,3));geo.setIndex(part.indices);geo.computeVertexNormals();group.add(new THREE.Mesh(geo,material));}
 scene.add(group);const box=new THREE.Box3().setFromObject(group);const center=box.getCenter(new THREE.Vector3());const size=box.getSize(new THREE.Vector3());const radius=size.length()/2;
 function reset(){controls.target.copy(center);camera.position.copy(center).add(new THREE.Vector3(1,-1,.8).normalize().multiplyScalar(radius*3.1));camera.near=radius/100;camera.far=radius*100;camera.updateProjectionMatrix();controls.update();}
 document.getElementById('reset').addEventListener('click',reset);reset();
 function resize(){const w=host.clientWidth,h=host.clientHeight;renderer.setSize(w,h);camera.aspect=w/h;camera.updateProjectionMatrix();}
 new ResizeObserver(resize).observe(host);resize();
 renderer.setAnimationLoop(()=>{controls.update();renderer.render(scene,camera);});
 status.textContent=`${parts.length} sólidos · STEP recibido · Colores ilustrativos`;
 document.body.dataset.loaded='true';
}catch(error){
 status.textContent='Visor 3D no disponible en este navegador. Se muestra la vista CAD.';
 const host=document.getElementById('viewport');
 host.replaceChildren();
 const fallback=document.createElement('img');
 fallback.src='modelo-cad.png';fallback.alt='Vista del ensamble CAD del robot';
 fallback.style.cssText='width:100%;height:100%;object-fit:contain';host.appendChild(fallback);
 document.getElementById('reset').hidden=true;
 const hint=document.getElementById('hint');hint.textContent='';
 const download=document.createElement('a');download.href='Robot_recolector_ensamble_v1.step';download.textContent='Descargar ensamble STEP';hint.appendChild(download);
 console.error(error);
}

