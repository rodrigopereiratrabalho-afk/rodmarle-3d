/* RODMARLE - visualizador 3D e RA na ficha de produto (modelo do Banco 8A). Config por produto em site/cfg/<id>.json */
(function(){var MARKUP="<div class=\"rm3d-stage\">\n    <span class=\"rm3d-badge\">3D</span>\n    <button type=\"button\" class=\"rm3d-reset\" title=\"Repor vista\" aria-label=\"Repor vista\">↺</button>\n    <model-viewer class=\"rm3d-main\" camera-controls=\"\" touch-action=\"pan-y\" auto-rotate=\"\" auto-rotate-delay=\"3000\" rotation-per-second=\"15deg\" interaction-prompt=\"none\" shadow-intensity=\"0\" exposure=\"1.1\" environment-image=\"legacy\" tone-mapping=\"aces\" min-camera-orbit=\"auto 10deg auto\" max-camera-orbit=\"auto 95deg auto\" field-of-view=\"20deg\">\n      <div class=\"rm3d-tools\"><button type=\"button\" class=\"on\" data-g=\"b\">Produto</button><button type=\"button\" data-g=\"d\">Dimensões</button><button type=\"button\" data-g=\"m\">Fixação</button></div>\n    </model-viewer>\n    <model-viewer class=\"rm3d-arv\" loading=\"eager\" ar=\"\" ar-scale=\"fixed\" ar-placement=\"floor\" ar-modes=\"scene-viewer quick-look webxr\"><span slot=\"ar-button\" style=\"display:none\"></span></model-viewer>\n    <button type=\"button\" class=\"rm3d-ar\" style=\"display:none\">Ver no seu espaço (tamanho real)</button>\n    <div class=\"rm3d-warn\" hidden=\"\"><div class=\"rm3d-warn-box\"><b>Atenção às medidas</b><p>Pode haver um erro de 1 a 2 cm em todas as medidas. Confirme sempre com fita métrica.</p><p class=\"s\">Aponte o telemóvel para o chão, com boa luz, e mexa-o devagar.</p><button type=\"button\" class=\"rm3d-warn-ok\">OK</button></div></div>\n    <div class=\"rm3d-hint\">Arraste para rodar · toque nos números</div>\n  </div>\n  <div class=\"rm3d-notes\"></div>\n  <details class=\"rfp-extra-info rm3d-mont\"><summary>Como se fixa<span class=\"rfp-extra-info-toggle\" aria-hidden=\"true\">+</span></summary><div class=\"rfp-extra-info-content\">\n    <div class=\"rm3d-fixtabs\"></div>\n    <model-viewer class=\"rm3d-mv2\" camera-controls=\"\" touch-action=\"pan-y\" interaction-prompt=\"none\" shadow-intensity=\"0\" exposure=\"1.1\" environment-image=\"legacy\" tone-mapping=\"aces\" field-of-view=\"22deg\" min-camera-orbit=\"auto 10deg 0.4m\" max-camera-orbit=\"auto 95deg auto\"></model-viewer>\n    <ol class=\"rm3d-steps\"></ol>\n    <button type=\"button\" class=\"rm3d-replay\">↺ Ver de novo</button>\n    <div class=\"rm3d-req\"></div>\n    <p class=\"rm3d-mont-note\">Toque num passo para o ver.</p>\n  </div></details>";

      var holder=document.getElementById('rm3d'); if(!holder){return;}
      var me=document.currentScript, CR=me.src.replace(/site\/rm3d\.js.*$/,'');
      var ver=(CR.match(/rodmarle-3d@([^/]+)\//)||[0,'main'])[1], RR='https://raw.githubusercontent.com/rodrigopereiratrabalho-afk/rodmarle-3d/'+ver+'/';
      var CDN=CR+'glb/', RAW=RR+'glb/', cf='site/cfg/'+holder.getAttribute('data-pid')+'.json';
      var lk=document.createElement('link'); lk.rel='stylesheet'; lk.href=CR+'site/rm3d.css'; document.head.appendChild(lk);
      if(!customElements.get('model-viewer')){var sm=document.createElement('script'); sm.type='module'; sm.src='https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js'; document.head.appendChild(sm);}
      holder.innerHTML=MARKUP;
      function getJ(u){return fetch(u).then(function(r){if(!r.ok){throw new Error(u);}return r.json();});}
      Promise.all([getJ(CR+cf).catch(function(){return getJ(RR+cf);}), customElements.whenDefined('model-viewer')]).then(function(x){init(x[0]);},function(){/* sem 3D ainda: mostra a pagina normal */var w=document.getElementById('wrap'); if(w){w.style.visibility='visible';} document.body.classList.add('rm3d-show'); holder.remove();});
      function init(C){
      var stage=holder.querySelector('.rm3d-stage'), mv=stage.querySelector('model-viewer.rm3d-main'), mvAR=stage.querySelector('model-viewer.rm3d-arv');
      var notes=holder.querySelector('.rm3d-notes'), mont=holder.querySelector('.rm3d-mont'), mv2=mont.querySelector('model-viewer'), stepsBox=mont.querySelector('.rm3d-steps'), reqBox=mont.querySelector('.rm3d-req');
      function el(tag,cls,txt){var e=document.createElement(tag);if(cls){e.className=cls;}if(txt){e.textContent=txt;}return e;}
      function setSrc(v,file){var tried=false;v.addEventListener('error',function(){if(!tried){tried=true;v.setAttribute('src',RAW+file);}});v.setAttribute('src',CDN+file);}
      mv.setAttribute('alt','Modelo 3D '+C.name+' RODMARLE'); mv.setAttribute('camera-orbit',C.orbit); mv.setAttribute('camera-target',C.target);
      mv2.setAttribute('alt','Fixação '+C.name); mv2.setAttribute('camera-orbit',C.orbit); mv2.setAttribute('camera-target',C.target);
      mvAR.setAttribute('alt','Modelo 3D '+C.name+' RODMARLE');
      C.hs.forEach(function(h,i){var k=String(i+1);
        var b=el('button','hs'); b.type='button'; b.slot='hotspot-'+k; b.setAttribute('data-i',k); b.setAttribute('data-position',h.p); b.setAttribute('data-normal',h.n||'0 1 0'); b.setAttribute('data-orbit',h.o);
        b.appendChild(el('span','d',k)); if(h.m){b.classList.add('lab'); if(h.side==='l'){b.classList.add('l');} var lb=el('span','lb'); lb.appendChild(el('b','',h.m)); if(h.pt){lb.appendChild(el('small','',h.pt));} b.appendChild(lb); b.setAttribute('aria-label',(h.pt?h.pt+': ':'')+h.m);} mv.appendChild(b);
        var r=el('div','r'); r.setAttribute('data-i',k); r.appendChild(el('span','n',k)); var w=el('div'); w.appendChild(el('b','',h.t)); w.appendChild(el('span','t',h.d)); r.appendChild(w); notes.appendChild(r);
      });
      var FX=C.fix, NAT=FX.filter(function(o){return o.key===C.fixDefault;})[0]||FX[0], OPT=NAT, T=[], TEND=8.5, steps=[];
      var tabsBox=mont.querySelector('.rm3d-fixtabs');
      FX.forEach(function(o){var b=el('button','',o.label); b.type='button'; b.setAttribute('data-k',o.key); tabsBox.appendChild(b);});
      if(FX.length===1){tabsBox.style.display='none';}
      function fillSteps(){
        stepsBox.innerHTML=''; reqBox.innerHTML='';
        T=[0.2,2,4,6].slice(0,OPT.steps.length); TEND=T[T.length-1]+2.5;
        OPT.steps.forEach(function(s,i){var li=el('li'); li.setAttribute('data-t',String(T[i])); li.appendChild(el('b','',String(i+1))); li.appendChild(document.createTextNode(s)); stepsBox.appendChild(li);
          li.addEventListener('click',function(){playFrom(T[i]);});});
        reqBox.appendChild(el('b','',OPT.req[0])); OPT.req.slice(1).forEach(function(s){reqBox.appendChild(el('span','',s));});
        steps=stepsBox.querySelectorAll('li');
        tabsBox.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',b.getAttribute('data-k')===OPT.key);});
      }
      fillSteps();
      var hs=stage.querySelectorAll('.hs'), rows=notes.querySelectorAll('.r');
      var tries=0;
      (function place(){
        var main=document.querySelector('.rfp-ref-main');
        if(main){if(stage.parentNode!==main&&!document.body.classList.contains('rm3d-v2')){main.classList.add('rm3d-on');main.appendChild(stage);}
          if(notes.previousElementSibling!==main&&!document.body.classList.contains('rm3d-v2')){main.insertAdjacentElement('afterend',notes);}}
        var firstInfo=document.querySelector('.rfp-ref-shell .rfp-extra-info:not(.rm3d-mont)'), tech=document.querySelector('.rfp-ref-shell .rfp-tech-access');
        if(mont.parentNode===holder){if(firstInfo){firstInfo.parentNode.insertBefore(mont,firstInfo);}else{if(tech){tech.insertAdjacentElement('afterend',mont);}}}
        tries+=1; if(tries!==120){setTimeout(place,250);}
      })();
      function scn(v){var s=Object.getOwnPropertySymbols(v).find(function(x){return x.description==='scene';});return s ? v[s] : null;}
      function vis(sc,name,on){var o=sc ? sc.getObjectByName(name) : null; if(o){o.visible=!!on;}}
      function buildBuried(sc,O){
        var old=sc.getObjectByName('Enterrado'); if(old){old.parent.remove(old);}
        var ban=sc.getObjectByName('Banco'), mac=sc.getObjectByName('Macicos'); if(!ban){return;} if(!mac){return;}
        var src=null, stl=null; ban.traverse(function(o){if(o.isMesh){if(!src){src=o;} if(!stl){if(o.material&&/inox|aco/i.test(o.material.name||'')){stl=o.material;}}}}); if(!src){return;}
        var GeoC=src.geometry.constructor, AttC=src.geometry.attributes.position.constructor, MeshC=src.constructor;
        function boxes(list){
          var P=[],N=[],I=[];
          list.forEach(function(b){
            var x0=b[0],x1=b[1],y0=b[2],y1=b[3],z0=b[4],z1=b[5];
            [[[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[x1,y0,z1],[1,0,0]],[[x0,y0,z1],[x0,y1,z1],[x0,y1,z0],[x0,y0,z0],[-1,0,0]],
             [[x0,y1,z0],[x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[0,1,0]],[[x0,y0,z1],[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[0,-1,0]],
             [[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],[0,0,1]],[[x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0],[0,0,-1]]].forEach(function(f){
              var n=P.length/3; [0,1,2,3].forEach(function(i){P.push(f[i][0],f[i][1],f[i][2]);N.push(f[4][0],f[4][1],f[4][2]);});
              I.push(n,n+1,n+2,n,n+2,n+3);});
          });
          var g=new GeoC(); g.setAttribute('position',new AttC(new Float32Array(P),3)); g.setAttribute('normal',new AttC(new Float32Array(N),3)); g.setIndex(I); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
        }
        var mP=src.material.clone(); if(mP.map){mP.map=null;} if(mP.normalMap){mP.normalMap=null;} mP.vertexColors=false; mP.needsUpdate=true;
        var mB=src.material.clone();
        if(mB.color){mB.color.setRGB(0.55,0.56,0.55);} mB.transparent=true; mB.opacity=0.6; mB.depthWrite=false; mB.map=null; mB.normalMap=null; mB.vertexColors=false; mB.needsUpdate=true;
        var mS=stl; if(!mS){mS=mP.clone(); if(mS.color){mS.color.setRGB(0.62,0.63,0.64);} mS.metalness=0.85; mS.roughness=0.4; mS.needsUpdate=true;}
        var grp=new (mac.constructor)(); grp.name='Enterrado'; var G=O.geo;
        [['EnPerfil',G.mov,mP],['EnAco',G.movS,mS],['EnFix',G.fixS,mS],['EnBetao',G.cov,mB]].forEach(function(d){
          if(!d[1].length){return;} var m=new MeshC(boxes(d[1]),d[2]); m.name=d[0]; if(d[0]==='EnBetao'){m.renderOrder=2;} grp.add(m);});
        grp.visible=false; mac.parent.add(grp);
      }
      function prep(v,O){var sc=scn(v); if(sc){try{buildBuried(sc,O||NAT);}catch(e){} vis(sc,'Enterrado',false); if(sc.updateBoundingBox){sc.updateBoundingBox();}} return sc;}
      /* vista principal */
      setSrc(mv,C.file+'.glb');
      /* se a galeria do Odoo mexer no DOM a meio do carregamento, o model-viewer fica parado: volta a pedir */
      var kicks=0, lastP={}, kt;
      [mv,mvAR].forEach(function(v,i){lastP[i]=Date.now(); v.addEventListener('progress',function(){lastP[i]=Date.now();});});
      kt=setInterval(function(){
        [mv,mvAR].forEach(function(v,i){if(!v.loaded){if(Date.now()-lastP[i] > 3500){var s=v.getAttribute('src'); if(s){lastP[i]=Date.now(); kicks+=1; v.removeAttribute('src'); setTimeout(function(){v.setAttribute('src',s);},30);}}}});
        if(kicks > 8){clearInterval(kt);} if(mv.loaded){if(mvAR.loaded){clearInterval(kt);}}
      },1000);
      var home={orbit:C.orbit,target:C.target};
      /* zoom (Rodrigo 2026-12-01): o cliente so aproxima ate o produto encher o ecra; nos pontos pode ver o detalhe */
      function bancoDim(){var sc=scn(mv), bx=null; if(!sc){return null;} sc.traverse(function(o){if(o.name==='Banco'){o.updateMatrixWorld(true); o.traverse(function(m){if(m.isMesh&&m.visible){m.geometry.computeBoundingBox(); var q=m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld); bx=bx?bx.union(q):q;}});}});
        return bx?{x:bx.max.x-bx.min.x,y:bx.max.y-bx.min.y,z:bx.max.z-bx.min.z}:null;}
      function fillR(){var d=parseFloat(C.orbit.split(' ')[2]); try{var g=bancoDim()||mv.getDimensions(), W=mv.clientWidth, H=mv.clientHeight;
          var pan=document.querySelector('.rmx-panel'); if(pan&&innerWidth>900){W-=pan.offsetWidth+24;}
          if(!(g&&g.x>0&&W>50&&H>50)){return d*0.8;}
          var vf=parseFloat(mv.getAttribute('field-of-view')||'20')*Math.PI/180, hf=2*Math.atan(Math.tan(vf/2)*W/H);
          var D=Math.sqrt(g.x*g.x+g.z*g.z)*0.92, r=Math.max(D/2/Math.tan(hf/2), g.y*1.2/2/Math.tan(vf/2))+D*0.2;
          return Math.min(r*1.05,d);}catch(e){return d*0.8;}}
      var HOMER=0; function zoomLim(r){var d=parseFloat(C.orbit.split(' ')[2]); var f=fillR(); var lo=r?Math.min(r,f):f;
        mv.setAttribute('min-camera-orbit','auto 0deg '+lo.toFixed(2)+'m'); var fv=mv.getAttribute('field-of-view')||'20deg'; mv.setAttribute('min-field-of-view',fv); mv.setAttribute('max-field-of-view',fv); mv.setAttribute('max-camera-orbit','auto 95deg '+Math.max(d*1.5,HOMER*1.3).toFixed(2)+'m');}
      zoomLim(); mv.addEventListener('load',function(){setTimeout(function(){zoomLim();},400);}); addEventListener('resize',function(){zoomLim();});
      function pick(i){
        hs.forEach(function(e){e.classList.toggle('on',e.getAttribute('data-i')===i);});
        rows.forEach(function(e){e.classList.toggle('on',e.getAttribute('data-i')===i);});
        var h=stage.querySelector('.hs[data-i="'+i+'"]'); mv.autoRotate=false;
        /* Rodrigo 2026-12-01: nunca aproximar ate a peca; roda para o ponto e mostra o conjunto todo */
        var o2=h.getAttribute('data-orbit').split(' '); zoomLim(); mv.cameraTarget=home.target; mv.cameraOrbit=o2[0]+' '+o2[1]+' '+fillR().toFixed(2)+'m';
      }
      hs.forEach(function(e){e.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();pick(e.getAttribute('data-i'));});});
      rows.forEach(function(e){e.addEventListener('click',function(){pick(e.getAttribute('data-i'));});});
      stage.addEventListener('click',function(ev){ev.stopPropagation();});
      stage.querySelector('.rm3d-reset').addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();
        hs.forEach(function(e){e.classList.remove('on');});rows.forEach(function(e){e.classList.remove('on');});
        zoomLim();mv.cameraTarget=home.target;mv.cameraOrbit=home.orbit;mv.autoRotate=true;});
      var tools=stage.querySelectorAll('.rm3d-tools button');
      function isOn(k){return stage.querySelector('.rm3d-tools button[data-g="'+k+'"]').classList.contains('on');}
      function applyTools(){var sc=scn(mv); if(!sc){return;} var b=isOn('b'), d=isOn('d'), m=isOn('m');
        vis(sc,'Banco',b); vis(sc,'Cotas',d ? b : false); vis(sc,'Macicos',m); vis(sc,'CotasMacicos',d ? m : false); vis(sc,'Enterrado',m); ['EnPerfil','EnAco','EnFix','EnBetao'].forEach(function(n){vis(sc,n,true);});
        if(sc.updateShadow){sc.updateShadow();} sc.queueRender(); mv.classList.toggle('rm3d-nob',!b);}
      mv.addEventListener('load',function(){prep(mv);applyTools();});
      /* luz que acompanha a camara: o lado que se ve esta sempre iluminado (Rodrigo 2026-12-01: tras nao pode ficar escuro) */
      var H0=parseFloat(C.orbit.split(' ')[0])*Math.PI/180;
      [mv,mv2].forEach(function(v){function hl(){var sc=scn(v); if(!sc||!sc.environmentRotation){return;} sc.environmentRotation.y=v.getCameraOrbit().theta-H0; sc.queueRender();}
        v.addEventListener('camera-change',hl); v.addEventListener('load',function(){setTimeout(hl,50);});});
      tools.forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();b.classList.toggle('on');applyTools();});});
      /* realidade aumentada: so o produto, tamanho real */
      setSrc(mvAR,C.file+'-ar.glb');
      var arBtn=stage.querySelector('.rm3d-ar'), warn=stage.querySelector('.rm3d-warn');
      function arCheck(){if(mvAR.canActivateAR){arBtn.style.display='';}}
      mvAR.addEventListener('load',arCheck); setTimeout(arCheck,2500);
      arBtn.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();warn.hidden=false;});
      warn.querySelector('.rm3d-warn-ok').addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();warn.hidden=true;mvAR.activateAR();});
      /* como se fixa: animacao por passos */
      var loaded2=false, ready2=false, t0=0, tStart=0, playing=false, camStep=-2;
      var lift=Math.max(0.6,parseFloat(C.target.split(' ')[1])*1.6);
      var ob=C.orbit.split(' '), dist=parseFloat(ob[2]), cams=[], CAMSHIFT=0, FIXV2=null, FIXC=null;
      function setCams(){
        cams=[[C.target,C.orbit],[C.target,C.orbit],[C.target,C.orbit],[C.target,C.orbit]];
        if(OPT.anim==='b'){if(OPT.zoom){cams[OPT.fixAt]=OPT.zoom; if(OPT.fixAt===1){cams[3]=OPT.zoom;}}}
        if(OPT.anim==='c'){cams[0]=['0m 0m 0m',ob[0]+' 50deg '+(dist*0.7).toFixed(2)+'m'];cams[2]=['0m -0.1m 0m',ob[0]+' 84deg '+(dist*0.85).toFixed(2)+'m'];}
        /* v2: sempre o conjunto todo no ecra (Rodrigo 2026-12-01): mesmo angulo, sem aproximar */
        if(CAMSHIFT){var hz=!!FIXC; cams=cams.map(function(c){var v=(hz?FIXC.t:C.target).split(' ').map(parseFloat); if(!hz){v[0]+=CAMSHIFT;} var o=c[1].split(' '); if(hz){o[0]=home.orbit.split(' ')[0];} o[2]=(hz?FIXC.r:dist*1.05).toFixed(2)+'m'; return [v.map(function(x){return x.toFixed(3)+'m';}).join(' '),o.join(' ')];});}
      }
      setCams();
      function ease(x){var y=x;if(y !== Math.max(0,y)){y=0;}if(y !== Math.min(1,y)){y=1;}return y*y*(3-2*y);}
      function render2(t){
        var sc=scn(mv2); if(!sc){return;}
        var k=0; steps.forEach(function(e,i){if(t+0.01 >= T[i]){k=i;}});
        steps.forEach(function(e,i){e.classList.toggle('on',i===k);});
        var ban=sc.getObjectByName('Banco'), pil=sc.getObjectByName('Pilares'), g=function(n){return sc.getObjectByName(n);};
        var enP=g('EnPerfil'), enA=g('EnAco'), enF=g('EnFix'), enB=g('EnBetao'), off=0, D=OPT.dropAt;
        vis(sc,'Cotas',false); vis(sc,'Enterrado',true); vis(sc,'Macicos',OPT.native); vis(sc,'CotasMacicos',false);
        off=lift*(1-ease((t-T[D])/1.5));
        if(ban){ban.visible=k >= D; ban.position.y=off;}
        [enP,enA].forEach(function(o){if(o){o.visible=k >= D; o.position.y=off;}});
        if(OPT.anim==='b'){
          if(OPT.native){vis(sc,'CotasMacicos',k===0);}
          if(enB){enB.visible=true;} if(enF){enF.visible=k >= OPT.fixAt;}
        }else{
          if(OPT.anim==='c'){
            if(OPT.native){vis(sc,'CotasMacicos',k !== 3); if(enB){enB.visible=k >= 2;}}else{if(enB){enB.visible=true;}}
          }
        }
        /* pergulas: primeiro os pilares, o resto da estrutura monta-se no fim */
        if(ban){if(pil){var last=T.length-1, up=lift*1.2*(1-ease((t-T[last])/1.5));
          ban.children.forEach(function(c){if(c!==pil){c.visible=k >= last; c.position.y=up;}});}}
        if(k!==camStep){camStep=k; mv2.cameraTarget=cams[k][0]; mv2.cameraOrbit=cams[k][1];}
        if(sc.updateShadow){sc.updateShadow();} sc.queueRender();
      }
      function tick(){if(!playing){return;} var t=t0+(performance.now()-tStart)/1000; if(t >= TEND){t=TEND;playing=false;} render2(t); if(playing){requestAnimationFrame(tick);}}
      function playFrom(t){
        if(!loaded2){loaded2=true; mv2.addEventListener('load',function(){prep(mv2,OPT);ready2=true;playFrom(t);},{once:true}); setSrc(mv2,C.file+'.glb'); return;}
        if(!ready2){return;}
        t0=t; tStart=performance.now(); camStep=-2; if(!playing){playing=true;requestAnimationFrame(tick);}
      }
      mont.addEventListener('toggle',function(){if(mont.open){playFrom(0);}});
      if(location.hash==='#como-se-fixa'){setTimeout(function(){mont.open=true;mont.scrollIntoView({block:'center'});},1500);}
      function choose(key){var o=FX.filter(function(x){return x.key===key;})[0]; if(!o){return;} OPT=o; fillSteps(); setCams();
        if(ready2){var sc=scn(mv2); if(sc){try{buildBuried(sc,OPT);}catch(e){}}} playFrom(0);}
      tabsBox.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();choose(b.getAttribute('data-k'));});});
      mont.querySelector('.rm3d-replay').addEventListener('click',function(){playFrom(0);});

      /* ===== TESTE de design v2 (so com ?rmv2=1; Rodrigo 2026-12-01) ===== */
      /* Rodrigo 2026-12-01 aprovou o design v2: passa a ser o design de todas as paginas com 3D (?rmv2=0 mostra o antigo, so para comparar) */
      var V2=!/[?&]rmv2=0/.test(location.search); if(!V2){document.body.classList.add('rm3d-show');}
      if(V2){(function(){
        document.body.classList.add('rm3d-v2');
        try{var MVE=customElements.get('model-viewer'); if(MVE){MVE.minimumRenderScale=1;}}catch(e){}
        mv.removeAttribute('auto-rotate'); mv.autoRotate=false;
        mv.setAttribute('shadow-intensity','0'); mv.setAttribute('rotation-per-second','8deg'); mv.setAttribute('interpolation-decay','120');
        var hero=el('section','rmx-hero'), wrapS=el('div','rmx-stagewrap'); hero.appendChild(wrapS); wrapS.appendChild(stage);
        var tl=stage.querySelector('.rm3d-tools'); stage.appendChild(tl);
        var fs=el('button','rm3d-fs'); fs.type='button'; fs.title='Ecrã inteiro'; fs.setAttribute('aria-label','Ecrã inteiro');
        fs.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>'; stage.appendChild(fs);
        var rs=stage.querySelector('.rm3d-reset'); rs.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>';
        fs.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation(); if(document.fullscreenElement){document.exitFullscreen();}else{(hero.requestFullscreen||hero.webkitRequestFullscreen).call(hero);}});
        /* bloco do titulo por cima do palco */
        var ttl=el('div','rmx-title'), nm=(C.name||'').split(/\s+(?=\d{3,4}\s*mm|\d{3,4}$)/);
        ttl.appendChild(el('h2','rmx-name'+((nm[0]||C.name).length>14?' rmx-long':''),nm[0]||C.name)); if(nm[1]){ttl.appendChild(el('span','rmx-size',nm[1].replace(/\s*mm$/,'')+' mm'));}else if(C.size){ttl.appendChild(el('span','rmx-size',C.size));}
        /* Rodrigo 2026-12-01: as caracteristicas com o material ficam por baixo da medida (nada em cima do 3D) */
        function feats(){var ul=el('ul','rmx-feats'); if(C.mat){C.mat.forEach(function(t){var li=el('li'); li.appendChild(el('b','rmx-fm',t)); ul.appendChild(li);}); return ul;} C.hs.forEach(function(h){var li=el('li'); li.appendChild(el('span','rmx-fp',h.pt||h.t)); if(h.m){li.appendChild(el('b','rmx-fm',h.m));} ul.appendChild(li);}); return ul;}
        if(C.mat||(C.hs.length&&C.hs[0].m)){ttl.appendChild(feats()); ttl.classList.add('rmx-hasfeats');}
        wrapS.appendChild(ttl);
        /* pontos do produto como fichas em baixo */
        var chips=el('div','rmx-chips'); C.hs.forEach(function(h,i){var b=el('button','rmx-chip'); b.type='button'; b.setAttribute('data-i',String(i+1)); b.appendChild(el('span','n',String(i+1))); b.appendChild(el('span','',h.t)); chips.appendChild(b);
          b.addEventListener('click',function(ev){ev.preventDefault(); var x=stage.querySelector('.hs[data-i="'+(i+1)+'"]'); if(x){x.click();}});}); /* v2: sem fichas em cima do 3D (Rodrigo 2026-12-01) */ /* com etiquetas de material no 3D as fichas em baixo saem (Rodrigo 2026-12-01) */
        var cap=el('div','rmx-cap'); cap.hidden=true; wrapS.appendChild(cap);
        function showCap(i){var h=C.hs[parseInt(i,10)-1]; if(!h){return;} /* sem balao (Rodrigo 2026-12-01): so roda a camara e marca a ficha */
          chips.querySelectorAll('.rmx-chip').forEach(function(c){c.classList.toggle('on',c.getAttribute('data-i')===i);});}
        hs.forEach(function(e){e.addEventListener('click',function(){showCap(e.getAttribute('data-i'));});});
        rs.addEventListener('click',function(){cap.hidden=true; chips.querySelectorAll('.rmx-chip').forEach(function(c){c.classList.remove('on');});});
        /* painel de compra a flutuar */
        var pan=el('aside','rmx-panel'); wrapS.appendChild(pan);
        /* enquanto o 3D carrega (auditoria 2026-12-01: ficava um quadro vazio) */
        if(!mv.loaded){var ld=el('div','rmx-loading','A carregar o 3D…'); ld.setAttribute('role','status'); stage.appendChild(ld); mv.addEventListener('load',function(){if(ld.parentNode){ld.parentNode.removeChild(ld);}},{once:true});}
        arBtn.style.display=''; arBtn.textContent='Ver no seu espaço'; arBtn.className='rm3d-ar rmx-ar';
        var qr=el('div','rm3d-arqr'); qr.hidden=true; qr.innerHTML='<div class="rm3d-warn-box"><b>Ver no seu espaço</b><p>Abra esta página no telemóvel e toque em “Ver no seu espaço”. O banco aparece no seu chão, em tamanho real.</p><button type="button" class="rm3d-warn-ok">OK</button></div>'; stage.appendChild(qr);
        qr.querySelector('button').addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();qr.hidden=true;});
        arBtn.addEventListener('click',function(ev){if(!mvAR.canActivateAR){ev.stopImmediatePropagation();ev.preventDefault();warn.hidden=true;qr.hidden=false;}},true);
        /* detalhes 1-4 num separador mais abaixo */
        var det=el('details','rfp-extra-info rm3d-det'); var sm=el('summary'); sm.appendChild(document.createTextNode('Detalhes do produto')); var tg=el('span','rfp-extra-info-toggle','+'); tg.setAttribute('aria-hidden','true'); sm.appendChild(tg); det.appendChild(sm);
        var dc=el('div','rfp-extra-info-content'); det.appendChild(dc);
        /* cor ao vivo: a cor escolhida no configurador pinta o 3D */
        var CORES={'preto':[0.016,0.016,0.017],'castanho':[0.034,0.024,0.017],'cinza':[0.045,0.045,0.048]}, corAtual='';
        function corDe(t){t=(t||'').toLowerCase(); if(/castanh|brown|marr/.test(t)){return 'castanho';} if(/cinz|grey|gray|gris|grig/.test(t)){return 'cinza';} if(/pret|black|negr|ner/.test(t)){return 'preto';} return '';}
        function pinta(v,k){if(!v.model){return;} var c=CORES[k]; v.model.materials.forEach(function(m){if(/plastico/i.test(m.name)){m.pbrMetallicRoughness.setBaseColorFactor([c[0]/0.78,c[1]/0.78,c[2]/0.78,1]);}});}
        function syncColour(){var sel=document.querySelector('.rfp-dynamic-option.is-selected input[name="rfp-option-0"]'); var lab=sel?sel.parentNode.textContent:''; var k=corDe(lab); if(!k||k===corAtual){return;} corAtual=k; [mv,mv2,mvAR].forEach(function(v){pinta(v,k);});}
        [mv,mv2,mvAR].forEach(function(v){v.addEventListener('load',function(){if(corAtual){pinta(v,corAtual);}});});
        document.addEventListener('click',function(ev){if(ev.target.closest&&ev.target.closest('.rfp-dynamic-option')){setTimeout(syncColour,60);setTimeout(syncColour,400);}},true);
        function paintSwatches(){document.querySelectorAll('.rmx-panel .rfp-dynamic-option').forEach(function(o){if(o.querySelector('.rmx-sw')){return;} var k=corDe(o.textContent); var grp=o.closest('.rfp-dynamic-variant-group'), lb=grp?grp.querySelector('.rfp-config-label'):null; if(!k||!lb||!/cor|colo/i.test(lb.textContent)){return;} var c=CORES[k], sw=el('i','rmx-sw'); sw.style.background='rgb('+Math.round(Math.pow(c[0]/0.78,1/2.2)*255)+','+Math.round(Math.pow(c[1]/0.78,1/2.2)*255)+','+Math.round(Math.pow(c[2]/0.78,1/2.2)*255)+')'; o.insertBefore(sw,o.firstChild);});}
        /* escala humana: boneco sentado (1,75 m) que se liga e desliga */
        var pb=el('button','','Pessoa'); pb.type='button'; pb.title='Mostrar uma pessoa sentada (1,75 m) para ver o tamanho'; /* Rodrigo 2026-12-01: sem pessoa no 3D */ var MATON=true;
        /* pessoa sentada realista (manequim, 1,75 m), pose feita a partir de um modelo humano articulado; dados em glb/pessoa.bin */
        var PBIN=null, PLOAD=false, PWANT=false;
        function loadPerson(){if(PLOAD){return;} PLOAD=true; var u=CDN+'pessoa.bin';
          fetch(u).then(function(r){if(!r.ok){throw 0;} return r.arrayBuffer();}).catch(function(){return fetch(RAW+'pessoa.bin').then(function(r){return r.arrayBuffer();});})
            .then(function(ab){PBIN=ab; if(PWANT){setPessoa(true);}}).catch(function(){});}
        function addPerson(){var sc=scn(mv); if(!sc){return null;} var ex=sc.getObjectByName('Pessoa'); if(ex){return ex;} if(!PBIN){loadPerson(); return null;}
          var ban=sc.getObjectByName('Banco'), src=null, bx=null; if(!ban){return null;} ban.updateMatrixWorld(true);
          ban.traverse(function(o){if(o.isMesh&&o.visible){if(!src){src=o;} o.geometry.computeBoundingBox(); var q=o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld); bx=bx?bx.union(q):q;}}); if(!src||!bx){return null;}
          var par=ban.parent, X=bx.min.x+0.3*(bx.max.x-bx.min.x), Ys=Math.max(bx.max.y,bx.min.y+0.465), Zc=(bx.min.z+bx.max.z)/2-0.03;
          var GeoC=src.geometry.constructor, AttC=src.geometry.attributes.position.constructor, MeshC=src.constructor;
          var grp=new par.constructor(); grp.name='Pessoa'; var dv=new DataView(PBIN), off=0, hd=dv.getUint32(0,true), np=hd&255, hasC=!!(hd&256); off=4;
          for(var k=0;k<np;k++){var nv=dv.getUint32(off,true), ni=dv.getUint32(off+4,true); off+=8;
            var p16=new Int16Array(PBIN,off,nv*3); off+=nv*6; var n8=new Int8Array(PBIN,off,nv*3); off+=nv*3; off+=(4-((nv*3)%4))%4; var c8=null; if(hasC){c8=new Uint8Array(PBIN,off,nv*3); off+=nv*3; off+=(4-((nv*3)%4))%4;}
            var i16=new Uint16Array(PBIN,off,ni); off+=ni*2; if((ni*2)%4){off+=2;}
            var P=new Float32Array(nv*3), N=new Float32Array(nv*3); for(var t=0;t<nv;t++){P[t*3]=X+p16[t*3]/1000; P[t*3+1]=Ys+p16[t*3+1]/1000; P[t*3+2]=Zc+p16[t*3+2]/1000; N[t*3]=n8[t*3]/127; N[t*3+1]=n8[t*3+1]/127; N[t*3+2]=n8[t*3+2]/127;}
            var g=new GeoC(); g.setAttribute('position',new AttC(P,3)); g.setAttribute('normal',new AttC(N,3)); if(c8){var CL=new Float32Array(nv*3); for(var q=0;q<nv*3;q++){CL[q]=Math.pow(c8[q]/255,2.2);} g.setAttribute('color',new AttC(CL,3));} g.setIndex(new AttC(new Uint16Array(i16),1)); g.computeBoundingBox(); g.computeBoundingSphere();
            var m=src.material.clone(); ['map','normalMap','roughnessMap','metalnessMap','aoMap'].forEach(function(kk){if(kk in m){m[kk]=null;}}); m.vertexColors=false; m.flatShading=false;
            var c=c8?[1,1,1]:(k===0?[0.50,0.54,0.57]:[0.86,0.88,0.89]); if(m.color){m.color.setRGB(c[0],c[1],c[2]);} if(c8){m.vertexColors=true;} m.side=0; m.roughness=0.7; m.metalness=0; m.transparent=false; m.opacity=1; m.needsUpdate=true;
            grp.add(new MeshC(g,m));}
          grp.visible=false; par.updateMatrixWorld(true); grp.applyMatrix4(par.matrixWorld.clone().invert()); par.add(grp); return grp;}
        function setPessoa(on){PWANT=on; pb.classList.toggle('on',on); var p=addPerson(); if(!p){return;} pb.classList.toggle('on',on); if(p.visible===on){return;} p.visible=on; var sc=scn(mv); if(sc){sc.queueRender();}
          var oc=mv.getCameraOrbit(); if(on){mv.cameraTarget=(innerWidth>900?'0.3m':'0m')+' 0.5m 0m'; mv.cameraOrbit=(oc.theta*180/Math.PI).toFixed(1)+'deg 74deg '+(fillR()*1.25).toFixed(2)+'m';}else{mv.cameraTarget=home.target; mv.cameraOrbit=home.orbit;}}
        pb.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation(); setPessoa(!pb.classList.contains('on'));});
        /* cubo de vistas: Frente, Topo, Lado (Rodrigo 2026-12-01) */
        var cube=el('div','rmx-cube'), cc=el('div','c'); cube.appendChild(cc); stage.appendChild(cube);
        [['Frente','f','0deg 90deg'],['Trás','k','180deg 90deg'],['Direita','r','90deg 90deg'],['Esquerda','l','-90deg 90deg'],['Topo','t','0deg 0.5deg'],['Base','u','']].forEach(function(v){
          var f=el('button','f '+v[1],v[0]); f.type='button'; cc.appendChild(f); if(!v[2]){f.disabled=true; return;}
          f.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation(); cap.hidden=true; zoomLim(); mv.cameraTarget=home.target; mv.cameraOrbit=v[2]+' '+fillR().toFixed(2)+'m';});});
        function syncCube(){var o=mv.getCameraOrbit(); cc.style.transform='rotateX('+(o.phi*180/Math.PI-90).toFixed(1)+'deg) rotateY('+(-o.theta*180/Math.PI).toFixed(1)+'deg)';}
        mv.addEventListener('camera-change',syncCube);
        /* Fixacao dentro do 3D (Rodrigo 2026-12-01): sem abrir nada, a montagem passa no palco */
        var fl=el('div','rmx-fix'); fl.hidden=true; mv.insertAdjacentElement('afterend',fl); fl.appendChild(mv2); fl.appendChild(reqBox);
        var fbar=el('div','rmx-fixbar'); fbar.hidden=true; var rp=mont.querySelector('.rm3d-replay'); fbar.appendChild(tabsBox); fbar.appendChild(stepsBox); fbar.appendChild(rp); wrapS.appendChild(fbar);
        mont.style.display='none'; mv2.setAttribute('shadow-intensity','0'); mv2.setAttribute('field-of-view','20deg'); mv2.setAttribute('min-field-of-view','20deg'); mv2.setAttribute('max-field-of-view','20deg'); mv2.setAttribute('min-camera-orbit','auto 0deg '+((FIXC?FIXC.r:dist)*0.9).toFixed(2)+'m'); CAMSHIFT=innerWidth>900?0.3:0.0001; setCams();
        var fixBtn=tl.querySelector('button[data-g="m"]'), fixOn=false;
        function setFix(on){fixOn=on; fl.hidden=!on; fbar.hidden=!on; wrapS.classList.toggle('rmx-fixing',on); fixBtn.classList.toggle('on',on); if(on){cap.hidden=true; playFrom(0);}}
        /* painel por passos ao fazer scroll (Rodrigo 2026-12-01): o 3D fica fixo e o painel muda */
        var QTY=1; function showTotal(){var tt=document.querySelector('.rmx-total'), pr=document.querySelector('.rfp-price'); if(!tt||!pr){return;} var m=(pr.textContent||'').match(/(\d{1,3}(?:[ .\u00a0]\d{3})*,\d{2})/); if(QTY<2||!m){tt.hidden=true; return;}
          var v=parseFloat(m[1].replace(/[ .\u00a0]/g,'').replace(',','.'))*QTY; tt.hidden=false; tt.textContent=QTY+' unidades: '+v.toLocaleString('pt-PT',{minimumFractionDigits:2,maximumFractionDigits:2})+' € (IVA incluído)';}
        var SL=['Cor e fixação','Como se fixa'], cur=-1, DIMON=false, SCR=function(){return innerWidth>900;};
        /* passos claros com botoes Seguinte/Anterior (Rodrigo 2026-12-01: o scroll nao era intuitivo; tem de funcionar no telemovel) */
        fbar.style.display='none';
                function applyState(i){if(i===cur){return;} cur=i;
          var pop=pan.querySelector('.rmx-fixpop'); if(pop){if(i===1){pan.scrollTop=0;} pop.hidden=i!==1; pan.classList.toggle('rmx-popon',i===1); if(i===1){var cl=pop.querySelector('.rmx-popx'); if(cl){cl.focus({preventScroll:true});}}}
          var fh=pan.querySelector('.rmx-fixh'); if(fh){fh.textContent='Como se fixa: '+(OPT.label||'').toLowerCase();}
          setFix(i===1); syncTools();
          if(i===0){cap.hidden=true; zoomLim(); if(!PWANT){mv.cameraTarget=home.target; mv.cameraOrbit=home.orbit;}}}
        function syncTools(){[].forEach.call(tl.querySelectorAll('button'),function(x){var g=x.getAttribute('data-g')||'p'; x.classList.toggle('on',g==='b'?cur===0:g==='m'?cur===1:g==='d'?DIMON:g==='mat'?MATON:PWANT); x.setAttribute('aria-pressed',x.classList.contains('on')?'true':'false');});
          var sc=scn(mv); if(sc){vis(sc,'Banco',true); vis(sc,'Cotas',DIMON); vis(sc,'Macicos',false); vis(sc,'CotasMacicos',false); vis(sc,'Enterrado',false); sc.queueRender();} mv.classList.remove('rm3d-nob');}
        function goSlide(i){applyState(Math.max(0,Math.min(SL.length-1,i))); if(innerWidth<=900){var on=wrapS; if(on){var hd=document.querySelector('header'), hh=hd&&getComputedStyle(hd).position!=='static'?hd.getBoundingClientRect().bottom:0; var y=on.getBoundingClientRect().top+scrollY-Math.max(0,hh)-8; if(Math.abs(y-scrollY)>40){scrollTo({top:y,behavior:'smooth'});}}}}
        mv.addEventListener('load',function(){var c=cur; cur=-1; applyState(c<0?0:c);});
        /* a roda do rato sobre o 3D faz andar a pagina (nao faz zoom); zoom com os botoes + e - ou Ctrl+roda */
        var zb=el('div','rmx-zoom'); [['+','Aproximar',0.85],['−','Afastar',1.18]].forEach(function(z){var b=el('button','',z[0]); b.type='button'; b.title=z[1]; b.setAttribute('aria-label',z[1]);
          b.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation(); var o=mv.getCameraOrbit(); mv.cameraOrbit=(o.theta*180/Math.PI).toFixed(2)+'deg '+(o.phi*180/Math.PI).toFixed(2)+'deg '+(o.radius*z[2]).toFixed(2)+'m';}); zb.appendChild(b);}); stage.appendChild(zb);
        tl.addEventListener('click',function(ev){var b=ev.target.closest('button'); if(!b){return;} ev.preventDefault(); ev.stopPropagation(); var g=b.getAttribute('data-g')||'p'; if(g==='b'){goSlide(0);}else if(g==='m'){goSlide(cur===1?0:1);}else if(g==='d'){if(cur===1){goSlide(0);} DIMON=!DIMON; syncTools();}else if(g==='mat'){if(cur===1){goSlide(0);} MATON=!MATON; stage.classList.toggle('rmx-nomat',!MATON); syncTools();}else{if(cur===1){goSlide(0);} setPessoa(!PWANT); syncTools();}},true);
        /* escolher a fixacao nao abre a janela (Rodrigo 2026-12-07): so o botao 'Ver os tipos de fixacao' a abre; se ja estiver aberta, repete a simulacao */
        FIXV2=function(){var fh=pan.querySelector('.rmx-fixh'); if(fh){fh.textContent='Como se fixa: '+(OPT.label||'').toLowerCase();} if(cur===1){playFrom(0);}};
        fixBtn.addEventListener('click',function(ev){ev.preventDefault();ev.stopImmediatePropagation(); setFix(!fixOn);},true);
        [].forEach.call(tl.querySelectorAll('button'),function(b){if(b!==fixBtn){b.addEventListener('click',function(ev){if(fixOn){setFix(false); if(b.getAttribute('data-g')==='b'){ev.preventDefault();ev.stopImmediatePropagation();}}},true);}});
        rs.addEventListener('click',function(){setFix(false);},true); chips.addEventListener('click',function(){setFix(false);},true);
        var n2=0;(function arrange(){
          var top=document.querySelector('.rfp-ref-top'), grid=document.querySelector('.rfp-ref-grid'), info=document.querySelector('.rfp-ref-info'), gal=document.querySelector('.rfp-ref-gallery');
          var tag=document.querySelector('.rfp-ref-tag'), dims=document.querySelector('.rfp-dimensions-general'), price=document.querySelector('.rfp-price'), cfg=document.querySelector('.rfp-config'), qb=document.querySelector('.rfp-quote-btn');
          if(top&&grid&&info&&gal&&price){
            if(hero.parentNode!==top){grid.insertAdjacentElement('beforebegin',hero);}
            if(!pan.firstChild){
              var sl=el('div','rmx-slides'); pan.appendChild(sl);
              var s1=el('div','rmx-slide on'); if(C.mat||(C.hs.length&&C.hs[0].m)){var fm=feats(); fm.classList.add('rmx-feats-m'); s1.appendChild(fm);} s1.appendChild(el('h3','rmx-h',C.sizes?'Escolha o tamanho, a cor e a fixação':'Escolha a cor e a fixação'));
              /* tamanhos (Rodrigo 2026-12-05): cada tamanho e um produto do Odoo; os botoes levam a pagina de cada um */
              if(C.sizes&&C.sizes.length>1){var szb=el('div','rmx-sizebox'); szb.appendChild(el('p','rmx-szlab','Tamanho')); var szr=el('div','rmx-sizes'); var pre=location.pathname.split('/shop/')[0];
                C.sizes.forEach(function(z){var a=el('a','rmx-szopt'+(String(z.id)===holder.getAttribute('data-pid')?' on':''),z.l); a.href=pre+z.u; if(/ on$/.test(a.className)){a.setAttribute('aria-current','page');} szr.appendChild(a);}); szb.appendChild(szr); s1.appendChild(szb);}
              s1.appendChild(el('div','rmx-cfgslot'));
              /* sem passo 2 (Rodrigo 2026-12-01): ao carregar em Fixacao abre uma janela pequena com os tipos de fixacao; o 3D mostra a montagem */
              var s2=el('div','rmx-fixpop'); s2.hidden=true; s2.setAttribute('role','dialog'); s2.setAttribute('aria-label','Tipos de fixação');
              var ph=el('div','rmx-pophead'); ph.appendChild(el('h3','rmx-h','Tipos de fixação')); var px=el('button','rmx-popx','×'); px.type='button'; px.setAttribute('aria-label','Fechar'); px.addEventListener('click',function(ev){ev.preventDefault(); goSlide(0);}); ph.appendChild(px); s2.appendChild(ph);
              s2.appendChild(tabsBox); s2.appendChild(el('p','rmx-fixh','Como se fixa')); s2.appendChild(el('div','rmx-fixslot'));
              s2.addEventListener('keydown',function(ev){if(ev.key==='Escape'){goSlide(0);}});
              if(dims){var d2=el('p','rmx-dimsline',(dims.querySelector('strong')||dims).textContent.trim()); s1.insertBefore(d2,s1.querySelector('.rmx-cfgslot'));}
              var s3=null, s4=null;
              sl.appendChild(s1); pan.appendChild(s2); pan.appendChild(el('div','rmx-buy'));
              /* escolher o tipo na janela muda tambem a opcao do Odoo (preco) */
              [].forEach.call(tabsBox.querySelectorAll('button'),function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-k');
                [].forEach.call(document.querySelectorAll('.rfp-dynamic-variant-group'),function(g){var lab=g.querySelector('.rfp-config-label'); if(!lab||!/fixa/i.test(lab.textContent)){return;}
                  [].forEach.call(g.querySelectorAll('.rfp-dynamic-option'),function(o){if(fixKey(o.textContent||'')===k){var ip=o.querySelector('input'); if(ip&&!ip.checked){ip.click();}}});});
                if(cur===1){playFrom(0);}});});
              var fs2=s2.querySelector('.rmx-fixslot'); fs2.appendChild(reqBox); fs2.appendChild(stepsBox); fs2.appendChild(rp);
              cur=-1; applyState(0);
            }
            var slot=pan.querySelector('.rmx-cfgslot'), buy=pan.querySelector('.rmx-buy'), arslot=buy;
            if(cfg&&cfg.parentNode!==slot){slot.appendChild(cfg);}
            if(cfg&&!cfg.querySelector('.rmx-fixlink')){[].forEach.call(cfg.querySelectorAll('.rfp-dynamic-variant-group'),function(g){var lab=g.querySelector('.rfp-config-label'); if(!lab||!/fixa/i.test(lab.textContent)){return;}
              var fk=el('button','rmx-fixlink','Ver os tipos de fixação'); fk.type='button'; fk.addEventListener('click',function(ev){ev.preventDefault(); goSlide(1);}); g.appendChild(fk);});}
            if(price&&price.parentNode!==buy){buy.insertBefore(price,buy.firstChild);}
            if(qb&&qb.parentNode!==buy){buy.appendChild(qb);}
            if(qb&&qb.dataset.rfQuoteBound&&!qb.dataset.rmxQty){qb.dataset.rmxQty='1'; qb.addEventListener('click',function(){if(QTY<2){return;} try{var key='rodmarle_quote', cart=JSON.parse(localStorage.getItem(key)||'[]');
              var pid=(document.querySelector('input[name="product_template_id"]')||{}).value, vids=[].map.call(document.querySelectorAll('li.variant_attribute input[type=radio]:checked'),function(x){return x.value;});
              var it=cart.filter(function(x){return String(x.productId)===String(pid)&&JSON.stringify(x.variantIds)===JSON.stringify(vids);})[0]; if(!it){return;} it.quantity=(Number(it.quantity)||1)+QTY-1; localStorage.setItem(key,JSON.stringify(cart));
              var tot=cart.reduce(function(a,x){return a+(Number(x.quantity)||1);},0); document.querySelectorAll('[data-quote-count]').forEach(function(n){n.textContent=tot;}); var bd=document.querySelector('.rf-home-quote-count'); if(bd){bd.textContent=tot;}}catch(e){}});}
            if(price&&!buy.querySelector('.rmx-total')){var tt=el('p','rmx-total'); tt.hidden=true; price.insertAdjacentElement('afterend',tt);} showTotal();
            if(arBtn.parentNode!==arslot){arslot.appendChild(arBtn);}
            paintSwatches(); syncColour();
            if(notes.parentNode!==dc){dc.appendChild(notes);}
            var moving=[det,mont].concat([].slice.call(info.querySelectorAll('.rfp-tech-access, .rfp-extra-info:not(.rm3d-mont):not(.rm3d-det)')));
            moving.forEach(function(m){if(m.parentNode!==gal){gal.appendChild(m);}});
            if(gal.firstElementChild!==det){gal.insertBefore(det,gal.firstChild);} if(det.nextElementSibling!==mont){det.insertAdjacentElement('afterend',mont);}
          }
          n2+=1; setTimeout(arrange,n2<120?250:1000);
        })();
        var ob2=C.orbit.split(' '); home.orbit=(parseFloat(ob2[0])+2)+'deg 70deg '+parseFloat(ob2[2]).toFixed(2)+'m'; home.target=(innerWidth>900?'0.3m':'0m')+' 0.02m 0m'; mv.setAttribute('camera-target',home.target);
        /* entrada: um so movimento de camara ate a vista de 3/4 */
        mv.setAttribute('camera-orbit',(parseFloat(ob2[0])-40)+'deg 62deg '+(parseFloat(ob2[2])*1.15).toFixed(2)+'m');
        /* vista inicial ajustada a cada produto: cabe todo acima do nome (computador) ou no quadro (telemovel) - auditoria 2026-12-01 */
        function fitHome(){var g=bancoDim(); if(!g){return;} var W=mv.clientWidth, H=mv.clientHeight, desk=innerWidth>900; if(desk){var pn=document.querySelector('.rmx-panel'); if(pn){W-=pn.offsetWidth+24;}} if(W<50||H<50){return;}
          var tv=Math.tan(parseFloat(mv.getAttribute('field-of-view')||'20')*Math.PI/360), th=tv*W/H, D=Math.sqrt(g.x*g.x+g.z*g.z), ext=g.y*0.94+Math.max(g.x,g.z)*0.34, fr=desk?0.38:0.6;
          var R=Math.max(D/(0.88*2*th), ext/(fr*2*tv)); var Vh=2*R*tv, ty=g.y/2-(desk?0.14*Vh:0.02*Vh);
          home.orbit=(parseFloat(ob2[0])+2)+'deg 70deg '+R.toFixed(2)+'m'; home.target=(desk?(0.3*R/6).toFixed(2):'0')+'m '+ty.toFixed(2)+'m 0m';
          HOMER=R; zoomLim();
          mv.cameraTarget=home.target; mv.cameraOrbit=home.orbit;
          /* camara da fixacao: produto inteiro + parte enterrada, ao lado do painel */
          var Rf=Math.max(D/(0.66*2*th), ((g.y+0.45)*0.95+Math.max(g.x,g.z)*0.6)/(0.82*2*tv)), pw=desk&&pn?(pn.offsetWidth+24)/2:0, sh=pw*2*Rf*tv/H, ang=(parseFloat(ob2[0])+2)*Math.PI/180;
          FIXC={r:Rf, t:(sh*Math.cos(ang)).toFixed(2)+'m '+(g.y/2-0.25).toFixed(2)+'m '+(-sh*Math.sin(ang)).toFixed(2)+'m'};
          mv2.setAttribute('min-camera-orbit','auto 0deg '+(Rf*0.9).toFixed(2)+'m'); setCams(); camStep=-2;}
        mv.addEventListener('load',function(){setTimeout(fitHome,250);},{once:true});
      })();}
      /* garantia por produto (Rodrigo 2026-12-01: Banco 2A, so plastico = 20 anos) */
      if(C.garantia){(function gar(n){var ds=document.querySelectorAll('details.rfp-extra-info'), done=false;
        [].forEach.call(ds,function(d){var sm=d.querySelector('summary'), ct=d.querySelector('.rfp-extra-info-content'); if(!sm||!ct||!/garantia/i.test(sm.textContent)){return;}
          ct.innerHTML=''; ct.appendChild(el('p','','Garantia de '+C.garantia+' anos desde a entrega, contra defeitos de fabrico, em condições de bom uso. A reparação é assegurada pela Rodmarle ou por um parceiro. Em caso de substituição, a peça fica a cargo da Rodmarle; o transporte e a mão de obra de desmontagem e montagem ficam a cargo do cliente. Parafusos e elementos de fixação não estão abrangidos por esta garantia comercial. Mantêm-se os direitos legais de conformidade do consumidor.')); done=true;});
        if(!done&&n<30){setTimeout(function(){gar(n+1);},300);}})(0);}
      function fixKey(tx){return /bucha|met[aá]lic/i.test(tx)?'b':(/chumb|ancor/i.test(tx)?'c':(/sem|remov|amov/i.test(tx)?'n':''));}
      /* nomes oficiais da fixacao = os do formulario do Odoo (Rodrigo 2026-12-01); valem tambem nos produtos sem essa opcao no formulario */
      var FXNAME={c:'Ancorada',b:'Metálica',n:'Amovível'}; FX.forEach(function(f){if(FXNAME[f.key]){f.label=FXNAME[f.key]; var tb=tabsBox.querySelector('button[data-k="'+f.key+'"]'); if(tb){tb.textContent=f.label;}}});
      [['c','b','n']].forEach(function(o){o.forEach(function(k){var tb=tabsBox.querySelector('button[data-k="'+k+'"]'); if(tb){tabsBox.appendChild(tb);}});});
      /* ao abrir: a fixacao do 3D segue a opcao ja escolhida no formulario (auditoria 2026-12-01) */
      (function initFix(n){var gs=document.querySelectorAll('.rfp-dynamic-variant-group'), done=false;
        [].forEach.call(gs,function(g){var lab=g.querySelector('.rfp-config-label'); if(!lab||!/fixa|fissag/i.test(lab.textContent)){return;}
          /* Rodrigo 2026-12-01: os nomes certos sao os do formulario (Odoo); a janela e o 3D usam os mesmos */
          [].forEach.call(g.querySelectorAll('.rfp-dynamic-option'),function(o2){var t=(o2.textContent||'').replace(/\s+/g,' ').trim(), k2=fixKey(t), f2=FX.filter(function(x){return x.key===k2;})[0]; if(f2&&t){f2.label=t; var tb=tabsBox.querySelector('button[data-k="'+k2+'"]'); if(tb){tb.textContent=t; tabsBox.appendChild(tb);}}});
          /* so as fixacoes que o formulario vende */ var ks=[].map.call(g.querySelectorAll('.rfp-dynamic-option'),function(o3){return fixKey(o3.textContent||'');}).filter(Boolean); if(ks.length){[].forEach.call(tabsBox.querySelectorAll('button[data-k]'),function(b){b.hidden=ks.indexOf(b.getAttribute('data-k'))<0;});}
          var ck=g.querySelector('input:checked'); var o=ck?ck.closest('.rfp-dynamic-option'):g.querySelector('.rfp-dynamic-option.active,.rfp-dynamic-option.is-active'); if(!o){return;}
          var kk=fixKey(o.textContent||''); var f=FX.filter(function(x){return x.key===kk;})[0]; if(f){OPT=f; fillSteps(); setCams(); done=true;
            var fh=document.querySelector('.rmx-fixh'); if(fh){fh.textContent='Como se fixa: '+(OPT.label||'').toLowerCase();}}});
        if(!done&&n<30){setTimeout(function(){initFix(n+1);},300);}})(0);
      document.addEventListener('click',function(ev){
        var opt=ev.target.closest ? ev.target.closest('.rfp-dynamic-option') : null; if(!opt){return;}
        var grp=opt.closest('.rfp-dynamic-variant-group'); var lab=grp ? grp.querySelector('.rfp-config-label') : null;
        if(lab){if(/fixa|fissag/i.test(lab.textContent)){var kk=fixKey(opt.textContent||''); if(kk){OPT=FX.filter(function(x){return x.key===kk;})[0]||OPT; fillSteps(); setCams(); if(ready2){var sc2=scn(mv2); if(sc2){try{buildBuried(sc2,OPT);}catch(e){}}}} if(FIXV2){FIXV2();}else if(mont.open){playFrom(0);}}}
      });
      }
    })();
