"""Patch 13/12/2026 (pedido do Rodrigo): depois de carregar num botão, a página volta ao mesmo sítio em vez de saltar
para o topo, em todos os departamentos. Idempotente."""
from pathlib import Path

f = Path("/opt/rodmarle/apps/aios-v2/controlcenter/estilo.py")
s = f.read_text(encoding="utf-8")
if "SCRIPT_FICAR_NO_SITIO" not in s:
    a = '{_svg(ICONE_MENU)}Menu</label></nav></body></html>"""'
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, '{_svg(ICONE_MENU)}Menu</label></nav>{SCRIPT_FICAR_NO_SITIO}</body></html>"""')
    s += r'''

# 13/12/2026 (pedido do Rodrigo): depois de aprovar/decidir, a página recarrega mas fica onde estava (não salta para o
# topo). Guarda a posição ao submeter um formulário POST e repõe-na no regresso à mesma página (até 2 min depois).
# Se a resposta trouxer um aviso lá em cima e fora de vista, mostra-o fixo no topo do ecrã durante uns segundos.
SCRIPT_FICAR_NO_SITIO = """<script>(function(){
var K='aios-pos:'+location.pathname;
document.addEventListener('submit',function(e){var f=e.target;
 if(!f||String(f.method||'').toLowerCase()!=='post')return;
 try{sessionStorage.setItem(K,JSON.stringify({y:window.scrollY,t:Date.now()}))}catch(_){}},true);
function repor(){var v=null;try{v=JSON.parse(sessionStorage.getItem(K)||'null');sessionStorage.removeItem(K)}catch(_){}
 if(!v||Date.now()-v.t>120000||location.hash)return;
 window.scrollTo(0,v.y);
 var a=document.querySelector('.aviso,.ok-msg,.erro');
 if(a&&a.getBoundingClientRect().bottom<0){var t=a.cloneNode(true);
  t.setAttribute('role','status');
  t.style.cssText='position:fixed;top:8px;left:8px;right:8px;z-index:9999;margin:0;box-shadow:0 6px 24px rgba(0,0,0,.35);cursor:pointer';
  t.onclick=function(){t.remove()};document.body.appendChild(t);setTimeout(function(){t.remove()},8000)}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',repor);else repor();
})();</script>"""
'''
    f.write_text(s, encoding="utf-8")
print("patch scroll aplicado")
