const menu=document.querySelector('.menu-button');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));document.body.classList.toggle('menu-open',open);});
const dialog=document.querySelector('#search-dialog'),input=document.querySelector('#search-input'),results=document.querySelector('#search-results'),status=document.querySelector('#search-status');
let searchIndex=null;
const normalize=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function search(){
 results.replaceChildren();const query=normalize(input.value.trim());
 if(!query){status.textContent='Escribe para encontrar una sección.';return;}
 if(!searchIndex)return;
 const words=query.split(/\s+/);
 const matches=searchIndex.filter(item=>words.every(w=>normalize(item.title+' '+item.text).includes(w))).sort((a,b)=>Number(normalize(b.title).includes(query))-Number(normalize(a.title).includes(query))).slice(0,12);
 status.textContent=matches.length?`${matches.length} resultados`:'Sin resultados. Prueba otra palabra o un criterio de B01 a B31.';
 for(const item of matches){const li=document.createElement('li'),a=document.createElement('a');a.href=item.url;a.textContent=item.title;a.addEventListener('click',()=>dialog.close());li.appendChild(a);results.appendChild(li);}
}
document.querySelector('#open-search')?.addEventListener('click',async()=>{
 dialog.showModal();input.focus();
 if(!searchIndex){status.textContent='Cargando índice…';try{const response=await fetch('assets/search-index.json');if(!response.ok)throw new Error('Índice no disponible');searchIndex=await response.json();search();}catch{status.textContent='La búsqueda no está disponible. Utiliza el menú de capítulos.';}}
});
document.querySelector('#close-search')?.addEventListener('click',()=>dialog.close());
input?.addEventListener('input',search);
dialog?.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close();}});
