/* Rodmarle: "Explore a categoria" com os outros produtos da mesma categoria, em todas as fichas de produto (Rodrigo 2026-12-01). */
(function(){
  if(window.__rmRel){return;} window.__rmRel=1;
  var css='.rfp-related.rmx-rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr))!important;gap:14px}'+
    '.rfp-related.rmx-rel .rfp-product-card{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--ink,#0B3039);border:2px solid var(--rfp-cat,#d3ddde);border-radius:16px;overflow:hidden;background:#fff;transition:transform .25s}'+
    '.rfp-related.rmx-rel .rfp-product-card:hover{transform:translateY(-3px)}'+
    '.rfp-related.rmx-rel .rfp-product-media{aspect-ratio:1/1;background:#fff;display:flex;align-items:center;justify-content:center}'+
    '.rfp-related.rmx-rel .rfp-product-media img{width:100%;height:100%;object-fit:contain}'+
    '.rfp-related.rmx-rel .rfp-product-badge{display:none}'+
    '.rfp-related.rmx-rel .rfp-product-title{padding:0 14px 14px;font-weight:700;font-size:14.5px}'+
    '@media (max-width:600px){.rfp-related.rmx-rel{grid-template-columns:repeat(2,1fr);gap:12px}}';
  var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
  function catLink(){var a=document.querySelectorAll('a[href*="/shop/category/"]');
    for(var i=0;i<a.length;i++){if(!a[i].closest('header,footer,nav,.rfp-related')){return a[i];}} return a[0]||null;}
  (function go(n){var box=document.querySelector('.rfp-related'), cat=catLink();
    if(!box||!cat){if(n<40){setTimeout(function(){go(n+1);},300);} return;}
    if(box.querySelector('a.rfp-product-card')){box.classList.add('rmx-rel'); return;}
    fetch(cat.getAttribute('href'),{credentials:'same-origin'}).then(function(r){return r.text();}).then(function(h){
      var d=new DOMParser().parseFromString(h,'text/html'), here=location.pathname, n2=0;
      [].slice.call(d.querySelectorAll('a.rfp-product-card')).filter(function(c){return (c.getAttribute('href')||'').split('?')[0]!==here;}).slice(0,8).forEach(function(c){
        var k=document.importNode(c,true), bd=k.querySelector('.rfp-product-badge'); if(bd){var col=bd.style.getPropertyValue('--rfp-color'); if(col){k.style.setProperty('--rfp-cat',col.trim());}}
        var im=k.querySelector('img'); if(im){im.loading='lazy';} box.appendChild(k); n2++;});
      if(n2){box.classList.add('rmx-rel');}else{/* categoria sem outros produtos: esconder a secao vazia */ var sec=box.closest('section'); if(sec&&!sec.querySelector('#product_detail,#rm3d')){sec.style.display='none';}}
    }).catch(function(){});
  })(0);
})();
