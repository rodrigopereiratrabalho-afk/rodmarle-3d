"""13/12/2026: os botões do Marketing › Por aprovar têm de entregar a chave e o hash INTEIROS a quem decide, para todos os
tipos de item. Incidente: o formulário cortava o hash a 40 caracteres e os rascunhos da ai@ têm hash de 64 → «o conteúdo
mudou desde que o abriste» em todas as respostas a clientes. Corre antes de cada alteração e na auditoria semanal."""
import pyotp
import pytest
from fastapi.testclient import TestClient

from controlcenter import marketing_web as mw
from controlcenter.app import criar_app, hash_password
from controlcenter.runtime import Runtime
from grafos.ferramentas import FerramentasMemoria

ID_OUTLOOK = "AAMkAGNhNWI0OWIyLTdmNzItNDQzMi1iMGE3LWViYTFhZTljOTA0MwBGAAAAAAD5muBCLjwFRaWfBFZP_uBsBwBNoAxBpx3CRKQ8kdmFBfrVAAAAAAEPAABNoAxBpx3CRKQ8kdmFBfrVAAA4VTrVAAA="
CASOS = [("post:7", "a" * 24), ("email:4", "b" * 24), ("reel:reel-estacas-x", "c" * 24), ("resposta:" + ID_OUTLOOK, "d" * 64)]


@pytest.fixture
def cc(tmp_path):
    rt = Runtime.memoria(tmp_path / "cc.db", caminho_kill=tmp_path / "nao", ferramentas=FerramentasMemoria())
    c = TestClient(criar_app(rt, "segredo-teste", hash_password("pw"), pyotp.random_base32()), base_url="https://cc.local")
    assert c.post("/login", data={"password": "pw"}, follow_redirects=False).status_code == 303
    return c


@pytest.mark.parametrize("chave,h", CASOS)
@pytest.mark.parametrize("acao", ["aprovar", "alterar", "rejeitar"])
def test_botao_entrega_chave_e_hash_inteiros(cc, monkeypatch, chave, h, acao):
    visto = {}

    def falso(con, c, hh, a, nota):
        visto.update(chave=c, hash=hh, acao=a)
        return "ok"
    monkeypatch.setattr(mw, "decidir", falso)
    r = cc.post(mw.R_ACAO, data={"chave": chave, "hash": h, "acao": acao, "nota": "x"}, follow_redirects=False)
    assert r.status_code == 303 and visto == {"chave": chave, "hash": h, "acao": acao}


@pytest.mark.parametrize("chave,h", CASOS)
def test_editar_entrega_chave_e_hash_inteiros(cc, monkeypatch, chave, h):
    visto = {}

    def falso(con, c, hh, texto, quando):
        visto.update(chave=c, hash=hh)
        return "ok"
    monkeypatch.setattr(mw, "editar", falso)
    r = cc.post(mw.R_EDITAR, data={"chave": chave, "hash": h, "texto": "t", "quando": "2099-01-01T10:00"}, follow_redirects=False)
    assert r.status_code == 303 and visto == {"chave": chave, "hash": h}


def test_respostas_mostram_copia_interna_a_parte(monkeypatch):
    from controlcenter import pedidos_web as pw
    monkeypatch.setattr(pw, "rascunhos", lambda: {ID_OUTLOOK: {"to": ["cliente@x.pt", "rodrigo.pereira@rodmarle.com"],
                                                               "subject": "RE: Campanha", "body_text": "Caro", "sha256": "e" * 64}})
    monkeypatch.setattr(pw, "_usado_telegram", lambda *a: False)
    monkeypatch.setattr(pw, "_ultimo", lambda *a: None)
    import sqlite3
    it = mw._respostas(sqlite3.connect(":memory:"), {"campanha"})[0]
    assert it["canais"] == "Email para cliente@x.pt (cópia interna: rodrigo.pereira@rodmarle.com)" and it["hash"] == "e" * 64
