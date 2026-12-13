"""13/12/2026 (pedido do Rodrigo): depois de carregar num botão a página fica no mesmo sítio, em todos os departamentos."""
from controlcenter.estilo import SCRIPT_FICAR_NO_SITIO, pagina


def test_todas_as_paginas_levam_o_script():
    h = pagina("Teste", "<p>x</p>", "/", "", None)
    assert SCRIPT_FICAR_NO_SITIO in h and h.count("</body>") == 1


def test_script_guarda_e_repoe_a_posicao_so_em_post():
    s = SCRIPT_FICAR_NO_SITIO
    assert "addEventListener('submit'" in s and "'post'" in s and "scrollTo(0,v.y)" in s and "sessionStorage" in s
