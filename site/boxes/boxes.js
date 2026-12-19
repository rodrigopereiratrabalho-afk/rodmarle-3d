/* Configurador 3D de boxes para cavalos (Rodmarle). Monta-se em <div id="rm-boxes"></div>.
   Modelos: GLB (Draco) exportados do Fusion "BOXES CAVALOS - MODULOS STANDARD V3". Gerado a partir do protótipo v4. */
(function(){
var cur=document.currentScript,CFG=window.RM_BOXES||{},BASE=CFG.base||(cur?cur.src.replace(/[^\/]*$/,''):'');
var host=document.getElementById(CFG.mount||'rm-boxes');if(!host||host.dataset.on)return;host.dataset.on='1';host.classList.add('rmbx');
var st0=document.createElement('style');st0.textContent=".rmbx{--ink:#14252a;--mut:#56666b;--deep:#0B3039;--acc:#117793;--line:#dfe6e8;--card:#fff;--sel:#eaf5f8;color:var(--ink);font-size:16px;line-height:1.55;text-align:left}\n.rmbx *{box-sizing:border-box;min-width:0}\n.rmbx h2,.rmbx h3{line-height:1.1;margin:0;color:var(--deep);font-weight:700}\n.rmbx h2{font-size:26px}.rmbx h3{font-size:19px}\n.rmbx .bx-app{display:grid;grid-template-columns:minmax(0,1fr) 360px;background:var(--deep);border-radius:10px;overflow:hidden}\n.rmbx .bx-view{position:relative;height:min(72vh,680px);min-height:420px;background:#cfd6d6}\n.rmbx .bx-view canvas{display:block;width:100%;height:100%;touch-action:none;cursor:grab}\n.rmbx .bx-tip{position:absolute;pointer-events:none;background:var(--deep);color:#fff;font-size:14px;padding:6px 10px;border-radius:6px;white-space:nowrap;transform:translate(-50%,-130%);display:none}\n.rmbx .bx-vbar{position:absolute;left:12px;bottom:12px;display:flex;flex-wrap:wrap;gap:6px}\n.rmbx .bx-vbar button{min-height:40px;padding:8px 12px;border-radius:8px;border:0;background:rgba(11,48,57,.85);color:#fff;font:inherit;font-size:14px;font-weight:500;cursor:pointer}\n.rmbx .bx-vbar button[aria-pressed=true]{background:#fff;color:var(--deep)}\n.rmbx .bx-load{position:absolute;inset:0;display:grid;place-items:center;color:var(--deep);font-weight:600;z-index:1;pointer-events:none;padding:16px;text-align:center}\n.rmbx .bx-side{background:var(--card);padding:20px;display:flex;flex-direction:column;gap:18px;max-height:min(72vh,680px);overflow:auto}\n.rmbx .bx-price .bx-big{font-size:clamp(34px,4.6vw,46px);font-weight:700;line-height:1;white-space:nowrap;color:var(--deep)}\n.rmbx .bx-price small{display:block;color:var(--mut);font-size:14px;margin-top:4px}\n.rmbx .bx-grp h3{margin-bottom:8px}\n.rmbx .bx-hint{color:var(--mut);font-size:14px;margin:0 0 8px}\n.rmbx .bx-opts{display:flex;flex-wrap:wrap;gap:6px}\n.rmbx .bx-o{min-height:44px;padding:8px 12px;border:1.5px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);font:inherit;font-size:15px;font-weight:500;cursor:pointer;text-align:left}\n.rmbx .bx-o em{display:block;font-style:normal;color:var(--mut);font-size:13px;font-weight:400}\n.rmbx .bx-o[aria-pressed=true]{border-color:var(--acc);box-shadow:inset 0 0 0 1.5px var(--acc);background:var(--sel)}\n.rmbx .bx-o:disabled{opacity:.45;cursor:default}\n.rmbx button:focus-visible,.rmbx input:focus-visible,.rmbx select:focus-visible,.rmbx textarea:focus-visible{outline:3px solid var(--acc);outline-offset:2px}\n.rmbx .bx-step{display:flex;align-items:center;gap:10px}\n.rmbx .bx-step button{width:44px;height:44px;border-radius:8px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font-size:22px;line-height:1;cursor:pointer}\n.rmbx .bx-step button:disabled{opacity:.4;cursor:default}\n.rmbx .bx-step output{font-size:28px;font-weight:700;min-width:2ch;text-align:center;color:var(--deep)}\n.rmbx .bx-pick{border:1.5px solid var(--acc);border-radius:10px;padding:14px;background:var(--sel)}\n.rmbx .bx-pick[hidden],.rmbx [hidden]{display:none}\n.rmbx .bx-band{padding:clamp(24px,3.5vw,44px) 0 0}\n.rmbx .bx-wrap{max-width:none;margin:0}\n.rmbx .bx-cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px)}\n.rmbx table{width:100%;border-collapse:collapse;font-size:15px}\n.rmbx td,.rmbx th{padding:7px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;background:none}\n.rmbx th{font-weight:600;color:var(--mut);font-size:14px}\n.rmbx td.bx-n,.rmbx th.bx-n{text-align:right;white-space:nowrap;padding-left:10px}\n.rmbx tr.bx-tot td{border-bottom:0;font-weight:700;font-size:17px;padding-top:12px}\n.rmbx .bx-note{font-size:14px;color:var(--mut);margin:10px 0 0}\n.rmbx .bx-f{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:14px}\n.rmbx .bx-f label{display:grid;gap:4px;font-weight:500;font-size:15px;margin:0}\n.rmbx .bx-f .bx-w{grid-column:1/-1}\n.rmbx .bx-f input,.rmbx .bx-f select,.rmbx .bx-f textarea{font:inherit;font-size:16px;padding:10px 12px;border:1.5px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);min-height:44px;width:100%}\n.rmbx .bx-cta{grid-column:1/-1;justify-self:start;min-height:48px;padding:12px 24px;border:0;border-radius:8px;background:var(--deep);color:#fff;font:inherit;font-size:17px;font-weight:600;cursor:pointer}\n.rmbx .bx-cta:disabled{opacity:.6;cursor:default}\n.rmbx .bx-err{color:#b3261e;font-size:14px;grid-column:1/-1;margin:0}\n.rmbx .bx-done{margin-top:16px;background:var(--sel);border:1px solid var(--line);border-radius:10px;padding:16px}\n.rmbx .bx-done p{margin:6px 0 0}\n.rmbx .bx-done pre{background:#fff;padding:12px;border-radius:8px;font-size:13px;overflow-x:auto;white-space:pre-wrap;margin:10px 0 0}\n@media(max-width:980px){.rmbx .bx-app{grid-template-columns:1fr}.rmbx .bx-side{max-height:none}.rmbx .bx-view{height:62vh;min-height:360px}.rmbx .bx-cols{grid-template-columns:1fr}}\n@media(max-width:600px){.rmbx .bx-f{grid-template-columns:1fr}}\n";document.head.appendChild(st0);
host.innerHTML="<div class=\"bx-app\">\n  <div class=\"bx-view\" data-id=\"view\">\n    <div class=\"bx-load\" data-id=\"load\" role=\"status\">A carregar os módulos 3D…</div>\n    <div class=\"bx-tip\" data-id=\"tip\"></div>\n    <div class=\"bx-vbar\">\n      <button type=\"button\" data-v=\"3d\" aria-pressed=\"true\">Vista 3D</button>\n      <button type=\"button\" data-v=\"frente\" aria-pressed=\"false\">Frente</button>\n      <button type=\"button\" data-v=\"cima\" aria-pressed=\"false\">De cima</button>\n      <button type=\"button\" data-id=\"roofEye\" aria-pressed=\"false\">Ver por dentro</button>\n    </div>\n  </div>\n  <aside class=\"bx-side\">\n    <div class=\"bx-price\"><div class=\"bx-big\" data-id=\"pTot\">0 €</div><small data-id=\"pSub\"></small></div>\n    <div class=\"bx-pick\" data-id=\"pick\" hidden>\n      <h3 data-id=\"pickT\">Painel</h3><p class=\"bx-hint\" data-id=\"pickH\"></p>\n      <div class=\"bx-opts\" data-id=\"pickO\"></div>\n    </div>\n    <div class=\"bx-grp\"><h3>Número de boxes</h3>\n      <div class=\"bx-step\"><button type=\"button\" data-id=\"minus\" aria-label=\"Menos uma box\">−</button><output data-id=\"nOut\">3</output><button type=\"button\" data-id=\"plus\" aria-label=\"Mais uma box\">+</button></div></div>\n    <div class=\"bx-grp\"><h3>Tamanho de cada box</h3><p class=\"bx-hint\">Frente × fundo, paredes com 2,5 m de altura. As outras medidas entram quando o modelo estiver pronto.</p><div class=\"bx-opts\" data-id=\"size\"></div></div>\n    <div class=\"bx-grp\" data-id=\"divGrp\"><h3>Divisões entre boxes</h3><p class=\"bx-hint\">Vale para todas as divisões. Para mudar só uma, clique nela na vista «Ver por dentro».</p><div class=\"bx-opts\" data-id=\"divO\"></div></div>\n    <div class=\"bx-grp\"><h3>Incluído em todas as boxes</h3><p class=\"bx-hint\">Estrutura dimensionada para vento de 150 km/h e galvanizada a quente. Telhado fechado em painel sandwich com beiral de 1,0 m à frente e caleira atrás.</p></div>\n    <button type=\"button\" class=\"bx-o\" data-id=\"reset\">Repor painéis de origem</button>\n  </aside>\n</div>\n\n<section class=\"bx-band\"><div class=\"bx-wrap bx-cols\">\n  <div>\n    <h2>A sua montagem</h2>\n    <p class=\"bx-note\" data-id=\"dims\"></p>\n    <table><thead><tr><th>Módulo</th><th class=\"bx-n\">Un.</th><th class=\"bx-n\">Valor</th></tr></thead><tbody data-id=\"rows\"></tbody></table>\n    <p class=\"bx-note\">Preço indicativo sem IVA. Transporte, montagem e base entram no orçamento final, conforme a localização.</p>\n  </div>\n  <div>\n    <h2>Pedir o orçamento final</h2>\n    <p class=\"bx-note\">Respondemos com a proposta completa, desenho técnico e prazo de entrega.</p>\n    <form class=\"bx-f\" data-id=\"req\" novalidate>\n      <label>Nome<input data-id=\"nome\" autocomplete=\"name\"></label>\n      <label>Email<input data-id=\"email\" type=\"email\" autocomplete=\"email\"></label>\n      <label>Telefone<input data-id=\"tel\" type=\"tel\" autocomplete=\"tel\"></label>\n      <label>Localidade da obra<input data-id=\"loc\" placeholder=\"Ex.: Marvão\"></label>\n      <label>Base<select data-id=\"base\"><option>Já tenho laje de betão</option><option>Preciso que façam a base</option><option>Ainda não sei</option></select></label>\n      <label>Montagem<select data-id=\"mont\"><option>Quero com montagem</option><option>Só o material (monto eu)</option></select></label>\n      <label class=\"bx-w\">Notas<textarea data-id=\"notas\" rows=\"3\" placeholder=\"Outra disposição (frente a frente, em L), acesso, prazo…\"></textarea></label>\n      <p class=\"bx-err\" data-id=\"err\" hidden></p>\n      <button class=\"bx-cta\" type=\"submit\">Pedir orçamento</button>\n    </form>\n    <div class=\"bx-done\" data-id=\"done\" hidden></div>\n  </div>\n</div></section>";
var libs=['vendor/three.min.js','vendor/OrbitControls.js','vendor/GLTFLoader.js','vendor/DRACOLoader.js','vendor/RoomEnvironment.js'];
(function next(i){if(i>=libs.length||(i===0&&window.THREE&&window.THREE.DRACOLoader))return start();
  var s=document.createElement('script');s.src=BASE+libs[i];s.onload=function(){next(i+1)};s.onerror=start;document.head.appendChild(s);})(0);
function start(){

// Preços sem IVA PROVISÓRIOS (custo das listas de material x 2, 18/12/2026), por aprovar. Galvanização a quente incluída.
// odoo = product.template; o telhado usa a variante 1063 (3,0 x 3,5 m) do template 547.
const MOD={P150:{t:'Parede P150',d:'Parede cheia 1,5 x 2,5 m',p:612,L:1.5,odoo:541},'P150-F':{t:'Parede P150-F',d:'Parede cheia da frente 1,5 x 2,5 m, com fixação da consola do beiral',p:618,L:1.5,odoo:542},
P200:{t:'Parede P200',d:'Parede cheia 2,0 x 2,5 m',p:763,L:2,odoo:543},PT150:{t:'Porta PT150',d:'Porta bipartida 1,5 x 2,5 m',p:938,L:1.5,odoo:544},
DG150:{t:'Divisória DG150',d:'Tábua até 1,30 m e grade em cima, 1,5 x 2,5 m',p:626,L:1.5,odoo:545},DG200:{t:'Divisória DG200',d:'Tábua até 1,30 m e grade em cima, 2,0 x 2,5 m',p:785,L:2,odoo:546}};
const EXTRA={ROOF:{t:'Telhado por box 3,0 x 3,5 m (sandwich 30 mm, beiral 1,0 m, caleira)',p:1519,odoo:547},LIG:{t:'Peças de ligação entre boxes',p:119,odoo:554},FECHO:{t:'Fecho do fim da fila (empenas de topo e cantos)',p:660,odoo:555}};
const W=3000,D=3530,BEIRAL=1.0;
const SIZES=[{w:3,d:3,e:'brevemente',off:true},{w:3,d:3.5,e:'disponível'},{w:3.5,d:3.5,e:'brevemente',off:true}];
const st={n:3,ov:{}};
try{const o=JSON.parse(localStorage.getItem('rm-boxes-site')||'{}');if(o.n)st.n=o.n;if(o.ov)st.ov=o.ov;}catch(e){}
const $=id=>host.querySelector('[data-id="'+id+'"]');
const eur=v=>v.toLocaleString('pt-PT',{style:'currency',currency:'EUR',maximumFractionDigits:0});
const m=v=>v.toLocaleString('pt-PT',{minimumFractionDigits:1})+' m';
// O painel que segura a consola do beiral (P150-F) não se troca: só ele tem as porcas M10 da consola.
const typesFor=s=>s.def==='P150-F'?['P150-F']:Object.keys(MOD).filter(c=>MOD[c].L===s.len&&c!=='P150-F');

// Posições reais da fila no Fusion (mm): fundo em y=0, frente em y=3530, x ao longo da fila.
// As boxes numeram-se da esquerda para a direita de quem olha de frente (x decresce).
function slots(){
  const n=st.n,L=n*W,out=[];
  const add=(id,nome,rot,tx,ty,len,def)=>{let t=st.ov[id];if(!t||!MOD[t]||MOD[t].L!==len||def==='P150-F'||t==='P150-F')t=def;out.push({id,nome,rot,tx,ty,len,t,def});};
  for(let i=0;i<n;i++){const b=`box ${n-i}`;
    add(`f${i}a`,`Frente da ${b}`,0,i*W,D,1.5,i===0?'P150-F':'P150'); add(`f${i}b`,`Frente da ${b}`,0,i*W+1500,D,1.5,'PT150');
    add(`b${i}a`,`Fundo da ${b}`,180,i*W+1500,30,1.5,'P150'); add(`b${i}b`,`Fundo da ${b}`,180,i*W+3000,30,1.5,'P150');}
  add('s0a','Lateral direita',90,30,30,2,'P200'); add('s0b','Lateral direita',90,30,2030,1.5,'P150');
  add(`s${n}a`,'Lateral esquerda',-90,L-30,2030,2,'P200'); add(`s${n}b`,'Lateral esquerda',-90,L-30,D,1.5,'P150');
  for(let j=1;j<n;j++){const nm=`Divisão entre a box ${n-j} e a ${n-j+1}`;
    add(`s${j}a`,nm,-90,j*W-15,2030,2,'DG200'); add(`s${j}b`,nm,-90,j*W-15,D,1.5,'DG150');}
  return {w:3,d:3.5,L:L/1000,list:out};
}

function radio(box,items,get,set){
  const draw=()=>{box.innerHTML=items.map((it,i)=>`<button type="button" class="bx-o" data-i="${i}" aria-pressed="${it.v===get()}" ${it.off?'disabled':''}>${it.t}${it.e?`<em>${it.e}</em>`:''}</button>`).join('');
    box.querySelectorAll('button').forEach(b=>b.onclick=()=>{set(items[+b.dataset.i].v);draw();rebuild();});};
  draw();
}
radio($('size'),SIZES.map((s,i)=>({v:i,t:`${m(s.w)} × ${m(s.d)}`,e:s.e,off:s.off})),()=>1,()=>{});
$('minus').onclick=()=>{st.n=Math.max(1,st.n-1);sel=null;rebuild();setView(curView);};
$('plus').onclick=()=>{st.n=Math.min(12,st.n+1);rebuild();setView(curView);};
$('reset').onclick=()=>{st.ov={};rebuild();};

let sel=null,lay=null,hover=null,hideRoof=false,curView='3d',ready=false;
const T=window.THREE, view=$('view'), lib={};
const ok3d=!!(T&&T.OrbitControls&&T.GLTFLoader&&T.DRACOLoader);
if(!ok3d){$('load').textContent='Não foi possível carregar a vista 3D neste browser. A lista e o preço continuam a funcionar.';}
if(T&&T.ColorManagement)T.ColorManagement.legacyMode=false;
const renderer=ok3d?new T.WebGLRenderer({antialias:true}):null;
let scene,cam,ctl,root,hits=[],slab,C,Ci,tags=[],flyId=0,flown=false;
if(renderer){
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.shadowMap.enabled=false;
  renderer.outputEncoding=T.sRGBEncoding;view.prepend(renderer.domElement);
  scene=new T.Scene();
  // Céu em degradé e reflexos de ambiente, para o aço galvanizado não ficar baço. Sem sombras projetadas.
  const sky=document.createElement('canvas');sky.width=4;sky.height=256;const sg=sky.getContext('2d'),gr=sg.createLinearGradient(0,0,0,256);
  gr.addColorStop(0,'#9fbdd0');gr.addColorStop(0.5,'#e4eaeb');gr.addColorStop(1,'#e4eaeb');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
  const skyT=new T.CanvasTexture(sky);skyT.encoding=T.sRGBEncoding;scene.background=skyT;scene.fog=new T.Fog('#e4eaeb',45,120);
  renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=0.82;
  if(T.RoomEnvironment&&T.PMREMGenerator){const pm=new T.PMREMGenerator(renderer);scene.environment=pm.fromScene(new T.RoomEnvironment(),0.04).texture;pm.dispose();}
  cam=new T.PerspectiveCamera(38,1,0.1,250);
  ctl=new T.OrbitControls(cam,renderer.domElement);ctl.maxPolarAngle=Math.PI/2-0.04;ctl.minDistance=2;ctl.maxDistance=70;ctl.addEventListener('change',render);
  scene.add(new T.HemisphereLight('#ffffff','#b8ad9c',0.3));
  const sun=new T.DirectionalLight('#fff4e2',1.0);sun.position.set(8,14,-16);scene.add(sun);
  const fill=new T.DirectionalLight('#dfeaf2',0.3);fill.position.set(-10,8,12);scene.add(fill);
  const g=new T.Mesh(new T.PlaneGeometry(260,260),new T.MeshStandardMaterial({color:'#7c8560',roughness:1}));g.rotation.x=-Math.PI/2;g.position.y=-0.101;scene.add(g);
  slab=new T.MeshStandardMaterial({color:'#9c9a95',roughness:0.95});
  // Fusion (mm, Z para cima) -> three (m, Y para cima): (x,y,z) -> (x,z,-y). Os GLB já vêm convertidos.
  C=new T.Matrix4().set(1,0,0,0, 0,0,1,0, 0,-1,0,0, 0,0,0,1);Ci=C.clone().invert();
  new ResizeObserver(()=>{const w=view.clientWidth,h=view.clientHeight;renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();render();}).observe(view);
  const look={'V3 Aco galvanizado':{color:'#aab2b6',metalness:0.7,roughness:0.4,envMapIntensity:0.8},'V3 Tabua plastico reciclado castanho':{color:'#3a291d',metalness:0,roughness:0.8,envMapIntensity:0.5},
    'V3 Painel sandwich cinzento claro':{color:'#b4babc',metalness:0.45,roughness:0.5,envMapIntensity:0.7},'PERFIL PRETO':{color:'#262626',metalness:0.4,roughness:0.5}};
  const mats={};Object.keys(look).forEach(k=>mats[k]=new T.MeshStandardMaterial(look[k]));
  const names=['P150','P150-F','P200','PT150','DG150','DG200','T_BOX','T_ESQ','T_DIR','LIG'],ld=new T.GLTFLoader();let done=0,fail=false;
  const dr=new T.DRACOLoader();dr.setDecoderPath(BASE+'vendor/draco/');ld.setDRACOLoader(dr);
  const bad=()=>{if(!fail){fail=true;$('load').textContent='Não foi possível carregar os modelos 3D. Atualize a página; a lista e o preço continuam a funcionar.';}};
  names.forEach(nm=>ld.load(BASE+'glb/'+nm+'.glb',g=>{
      g.scene.traverse(o=>{if(o.isMesh){o.material=mats[o.material.name]||o.material;o.frustumCulled=false;}});lib[nm]=g.scene;
      done++;$('load').textContent=`A carregar os módulos 3D… ${done} de ${names.length}`;
      if(done===names.length){ready=true;$('load').remove();rebuild();setView('3d');intro();}},undefined,bad));
}
function render(){if(renderer)renderer.render(scene,cam);}
function inst(nm,rot,tx,ty,tz){const o=lib[nm].clone(true);o.matrixAutoUpdate=false;
  const M=new T.Matrix4().makeRotationZ(rot*Math.PI/180).setPosition(tx/1000,ty/1000,tz/1000);
  o.matrix.copy(C).multiply(M).multiply(Ci);root.add(o);o.updateMatrixWorld(true);return o;}

function rebuild(){
  lay=slots();
  if(sel&&!lay.list.find(s=>s.id===sel))sel=null;
  try{localStorage.setItem('rm-boxes-site',JSON.stringify(st))}catch(e){}
  $('nOut').textContent=st.n;$('minus').disabled=st.n<=1;$('plus').disabled=st.n>=12;
  if(renderer&&ready){
    if(root){scene.remove(root);hits.forEach(h=>{h.geometry.dispose();h.material.dispose();});}
    root=new T.Group();hits=[];scene.add(root);
    const L=lay.L,n=st.n;
    const sl=new T.Mesh(new T.BoxGeometry(L+0.6,0.1,5.2),slab);sl.position.set(L/2,-0.05,-2.28);root.add(sl);
    tags.forEach(t=>{t.material.map.dispose();t.material.dispose();});tags=[];
    const ink=new T.MeshBasicMaterial({color:'#0B3039'});
    const rule=(x,z,w,d)=>{const r=new T.Mesh(new T.BoxGeometry(w,0.012,d),ink);r.position.set(x,0.006,z);root.add(r);};
    const tag=(txt,x,z)=>{const cv=document.createElement('canvas');cv.width=256;cv.height=96;const g=cv.getContext('2d');g.fillStyle='#0B3039';
      if(g.roundRect){g.beginPath();g.roundRect(4,12,248,72,36);g.fill();}else g.fillRect(4,12,248,72);
      g.fillStyle='#fff';g.font='600 44px system-ui,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,128,50);
      const tx=new T.CanvasTexture(cv);tx.encoding=T.sRGBEncoding;const sp=new T.Sprite(new T.SpriteMaterial({map:tx,depthTest:false,fog:false,toneMapped:false}));
      sp.scale.set(1.25,0.47,1);sp.position.set(x,0.3,z);sp.renderOrder=3;root.add(sp);tags.push(sp);};
    // Cota da frente (ao longo da fila) e do fundo de cada box, desenhadas na relva junto à laje.
    rule(L/2,-5.25,L,0.03);rule(0,-5.25,0.03,0.3);rule(L,-5.25,0.03,0.3);tag(m(L),L/2,-5.25);
    rule(L+0.65,-D/2000,0.03,D/1000);rule(L+0.65,0,0.3,0.03);rule(L+0.65,-D/1000,0.3,0.03);tag(m(lay.d),L+0.65,-D/2000);
    const bb=new T.Box3(),sz=new T.Vector3(),ct=new T.Vector3();
    lay.list.forEach(s=>{const o=inst(s.t,s.rot,s.tx,s.ty,30);bb.setFromObject(o);bb.getSize(sz);bb.getCenter(ct);
      const hm=new T.Mesh(new T.BoxGeometry(sz.x+0.03,sz.y,sz.z+0.03),new T.MeshBasicMaterial({color:'#3fb6d3',transparent:true,opacity:0,depthWrite:false}));
      hm.position.copy(ct);hm.userData.slot=s.id;hm.renderOrder=2;root.add(hm);hits.push(hm);});
    // Telhado por box: peças próprias de cada box, topos só nas pontas, ligação (empena partilhada) em cada divisória.
    if(!hideRoof){for(let i=0;i<n;i++)inst('T_BOX',0,i*W,0,0);inst('T_ESQ',0,0,0,0);inst('T_DIR',0,(n-1)*W,0,0);}
    for(let j=1;j<n;j++){const o=inst('LIG',0,(j-1)*W,0,0);if(hideRoof)o.visible=true;}
    paintHits();
  }
  pickUI();divUI();summary();render();
}
function paintHits(){hits.forEach(h=>{const id=h.userData.slot;h.material.opacity=id===sel?0.38:id===hover?0.2:0;});render();}

function pickUI(){
  const s=lay&&lay.list.find(x=>x.id===sel),box=$('pick');
  if(!s){box.hidden=true;return;}
  box.hidden=false;$('pickT').textContent=s.nome;$('pickH').textContent=s.def==='P150-F'?'Este painel segura a consola do beiral, por isso fica sempre parede cheia.':`Painel de ${m(s.len)}. Escolha o que quer neste sítio:`;
  $('pickO').innerHTML=typesFor(s).map(c=>`<button type="button" class="bx-o" data-c="${c}" aria-pressed="${c===s.t}">${MOD[c].t}<em>${MOD[c].d}, ${eur(MOD[c].p)}</em></button>`).join('');
  $('pickO').querySelectorAll('button').forEach(b=>b.onclick=()=>{const c=b.dataset.c;if(c===s.def)delete st.ov[s.id];else st.ov[s.id]=c;rebuild();});
}

// Escolha geral das divisões: com grade (tubos) por cima ou parede cheia até acima.
function divUI(){const g=$('divGrp'),ds=lay.list.filter(s=>s.def.indexOf('DG')===0);g.hidden=!ds.length;if(!ds.length)return;
  const it=[['grade','Com grade em cima','Tábua até 1,30 m e tubos por cima, os cavalos veem-se',ds.every(s=>s.t.indexOf('DG')===0)],
    ['cheia','Parede cheia','Tábua até acima, sem contacto entre boxes',ds.every(s=>s.t.indexOf('P')===0)]];
  $('divO').innerHTML=it.map(x=>`<button type="button" class="bx-o" data-k="${x[0]}" aria-pressed="${x[3]}">${x[1]}<em>${x[2]}</em></button>`).join('');
  $('divO').querySelectorAll('button').forEach(b=>b.onclick=()=>{ds.forEach(s=>{if(b.dataset.k==='grade')delete st.ov[s.id];else st.ov[s.id]=s.len===2?'P200':'P150';});rebuild();});}

let last={};
function summary(){
  const cnt={},n=st.n;lay.list.forEach(s=>cnt[s.t]=(cnt[s.t]||0)+1);
  const lines=Object.keys(MOD).filter(c=>cnt[c]).map(c=>({c,odoo:MOD[c].odoo,t:`${MOD[c].t} (${MOD[c].d})`,q:cnt[c],v:cnt[c]*MOD[c].p}));
  lines.push({c:'TELHADO',odoo:EXTRA.ROOF.odoo,t:EXTRA.ROOF.t,q:n,v:n*EXTRA.ROOF.p});
  if(n>1)lines.push({c:'LIGACAO',odoo:EXTRA.LIG.odoo,t:EXTRA.LIG.t,q:n-1,v:(n-1)*EXTRA.LIG.p});
  lines.push({c:'FECHO',odoo:EXTRA.FECHO.odoo,t:EXTRA.FECHO.t,q:1,v:EXTRA.FECHO.p});
  const sub=lines.reduce((a,l)=>a+l.v,0);
  $('rows').innerHTML=lines.map(l=>`<tr><td>${l.t}</td><td class="bx-n">${l.q}</td><td class="bx-n">${eur(l.v)}</td></tr>`).join('')+`<tr class="bx-tot"><td>Total indicativo</td><td></td><td class="bx-n">${eur(sub)}</td></tr>`;
  $('pTot').textContent=eur(sub);$('pSub').textContent=`sem IVA, cerca de ${eur(sub/n)} por box`;
  $('dims').textContent=`${n} ${n>1?'boxes':'box'} de ${m(lay.w)} × ${m(lay.d)} em linha: ${m(lay.L)} de frente, ${(lay.L*lay.d).toLocaleString('pt-PT',{maximumFractionDigits:1})} m² úteis. A laje precisa de ${m(lay.L+0.6)} × 5,2 m.`;
  last={lines,sub};
}

// Vistas, seleção com clique, dica ao passar o rato. A frente das boxes fica do lado -z.
function setView(v){
  if(!renderer||!ready)return;curView=v;const L=lay.L,c=new T.Vector3(L/2,1.3,-1.9),r=Math.max(L*1.15,9.5)*Math.max(1,1.45/cam.aspect);
  const hr=v==='cima';if(hr!==hideRoof){hideRoof=hr;$('roofEye').setAttribute('aria-pressed',hr);rebuild();}
  const p=v==='frente'?[L/2,1.6,-4.6-r*1.15]:v==='cima'?[L/2+0.01,r*1.5,-2.4]:[L/2+r*0.55,r*0.55,-4.6-r*0.95];
  fly(p,c);
  host.querySelectorAll('.bx-vbar [data-v]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));render();
}
// A câmara desliza entre vistas (salta de imediato na primeira vez e com movimento reduzido).
function fly(p,c){const id=++flyId,calm=!flown||matchMedia('(prefers-reduced-motion: reduce)').matches;flown=true;
  if(calm){cam.position.set(...p);ctl.target.copy(c);ctl.update();return;}
  const p0=cam.position.clone(),c0=ctl.target.clone(),p1=new T.Vector3(...p),t0=performance.now();
  (function step(){if(id!==flyId)return;const k=Math.min(1,(performance.now()-t0)/700),e=k*k*(3-2*k);
    cam.position.lerpVectors(p0,p1,e);ctl.target.lerpVectors(c0,c,e);ctl.update();render();if(k<1)requestAnimationFrame(step);})();}
// Ao abrir, a montagem roda devagar até ao primeiro toque, para se perceber que é 3D.
function spin(){if(!ctl||!ctl.autoRotate)return;ctl.update();requestAnimationFrame(spin);}
function intro(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;ctl.autoRotate=true;ctl.autoRotateSpeed=0.7;spin();
  document.addEventListener('pointerdown',()=>{ctl.autoRotate=false;},{capture:true,once:true});}
host.querySelectorAll('.bx-vbar [data-v]').forEach(b=>b.onclick=()=>setView(b.dataset.v));
$('roofEye').onclick=e=>{hideRoof=!hideRoof;e.currentTarget.setAttribute('aria-pressed',hideRoof);rebuild();};
if(renderer){
  const rc=new T.Raycaster(),pt=new T.Vector2(),cv=renderer.domElement,tip=$('tip');let down=null;
  const hit=e=>{if(!ready)return null;const r=cv.getBoundingClientRect();pt.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);rc.setFromCamera(pt,cam);
    const h=rc.intersectObjects(hits,false)[0];return h?{s:lay.list.find(x=>x.id===h.object.userData.slot),x:e.clientX-r.left,y:e.clientY-r.top}:null;};
  cv.addEventListener('pointerdown',e=>down=[e.clientX,e.clientY]);
  cv.addEventListener('pointerup',e=>{if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6)return;const h=hit(e);sel=h?h.s.id:null;paintHits();pickUI();
    if(h&&innerWidth<=980)$('pick').scrollIntoView({behavior:'smooth',block:'nearest'});});
  cv.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;const h=hit(e),id=h?h.s.id:null;
    if(h){tip.style.display='block';tip.style.left=h.x+'px';tip.style.top=h.y+'px';tip.textContent=`${MOD[h.s.t].t}: clique para mudar`;cv.style.cursor='pointer';}
    else{tip.style.display='none';cv.style.cursor='grab';}
    if(id!==hover){hover=id;paintHits();}});
  cv.addEventListener('pointerleave',()=>{tip.style.display='none';hover=null;paintHits();});
}

$('req').addEventListener('submit',e=>{
  e.preventDefault();const v=id=>$(id).value.trim(),err=$('err');
  const miss=[['nome','o nome'],['email','o email'],['loc','a localidade']].filter(([id])=>!v(id)).map(x=>x[1]);
  if(miss.length){err.textContent='Falta indicar '+miss.join(', ')+'.';err.hidden=false;return;}
  if(!/^\S+@\S+\.\S+$/.test(v('email'))){err.textContent='O email não parece válido. Confirme o endereço.';err.hidden=false;return;}
  err.hidden=true;
  const payload={origem:'site / configurador 3D de boxes',cliente:{nome:v('nome'),email:v('email'),telefone:v('tel'),localidade:v('loc')},
    configuracao:{boxes:st.n,tamanho:`${lay.w} x ${lay.d} m`,base:v('base'),montagem:v('mont'),notas:v('notas'),
      paineis:lay.list.map(s=>({posicao:s.nome,modulo:s.t}))},
    linhas_cotacao:last.lines.map(l=>({produto_odoo:l.odoo,modulo:l.c,quantidade:l.q})),total_indicativo_sem_iva:Math.round(last.sub*100)/100};
  const d=$('done'),btn=host.querySelector('.bx-cta');
  const txt=[`Pedido pelo configurador 3D de boxes (${st.n} ${st.n>1?'boxes':'box'} de ${lay.w} x ${lay.d} m)`,`Localidade da obra: ${v('loc')}`,`Base: ${v('base')}`,`Montagem: ${v('mont')}`,
    v('notas')?`Notas: ${v('notas')}`:'','','Módulos:'].concat(last.lines.map(l=>`${l.q} x ${l.t} [produto ${l.odoo}]`),
    ['',`Total indicativo sem IVA: ${eur(last.sub)} (sem transporte, montagem e base)`,'','Painéis:'],lay.list.map(s=>`${s.nome}: ${s.t}`)).filter((x,i,a)=>x!==''||a[i-1]!=='').join('\n');
  const show=(t,p)=>{d.hidden=false;d.innerHTML='<h3></h3><p></p>';d.firstChild.textContent=t;d.lastChild.textContent=p;};
  if(CFG.endpoint===false){show('Pedido registado (simulação)','No site, este pedido cria uma oportunidade no CRM com a configuração.');d.insertAdjacentHTML('beforeend','<pre></pre>');d.querySelector('pre').textContent=txt;return;}
  const fd=new FormData();fd.append('name',`Boxes para cavalos: ${st.n} ${st.n>1?'boxes':'box'} em ${v('loc')}`);fd.append('contact_name',v('nome'));fd.append('email_from',v('email'));
  if(v('tel'))fd.append('phone',v('tel'));fd.append('description',txt);
  const tok=(window.odoo&&window.odoo.csrf_token)||'';if(tok)fd.append('csrf_token',tok);
  btn.disabled=true;btn.textContent='A enviar…';
  fetch(CFG.endpoint||'/website/form/crm.lead',{method:'POST',body:fd,credentials:'same-origin'}).then(r=>r.json()).then(r=>{
    if(!r||!r.id)throw new Error('sem id');host.querySelector('[data-id="req"]').hidden=true;
    show('Pedido enviado','Obrigado. Recebemos o seu pedido e enviamos a proposta completa por email.');
  }).catch(()=>{btn.disabled=false;btn.textContent='Pedir orçamento';err.textContent='Não foi possível enviar o pedido. Tente outra vez ou escreva para geral@rodmarle.com.';err.hidden=false;});
});

rebuild();

}
})();
