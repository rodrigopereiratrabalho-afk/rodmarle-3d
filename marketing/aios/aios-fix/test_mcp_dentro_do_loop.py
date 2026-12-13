"""13/12/2026 (pedido do Rodrigo: «isso não pode voltar a acontecer em todo o AIOS»).

Incidente: ClienteMCP.chamar usava asyncio.run; as rotas `async def` do Control Center corriam-no dentro do loop do
servidor → RuntimeError → os botões Aprovar/Editar do Marketing diziam «já não encontro este item».
Estes testes correm antes de cada alteração ao Control Center e na auditoria semanal:
  .venv/bin/python -m pytest tests/test_mcp_dentro_do_loop.py -q
"""
import ast
import asyncio
import pathlib
import urllib.parse

import pyotp
import pytest

from grafos import ferramentas_mcp as fm

RAIZ = pathlib.Path(__file__).resolve().parents[1]
FORA = {".venv", "dev", "tests", "sombra", "dados", ".git", "__pycache__", "node_modules"}


def test_correr_assincrono_fora_do_loop():
    async def f():
        return 42
    assert fm.correr_assincrono(f()) == 42


def test_correr_assincrono_dentro_do_loop():
    async def f():
        return "ok"

    async def rota():
        return fm.correr_assincrono(f())
    assert asyncio.run(rota()) == "ok"


def test_erros_chegam_iguais_dentro_do_loop():
    async def f():
        raise ValueError("motivo real")

    async def rota():
        return fm.correr_assincrono(f())
    with pytest.raises(ValueError, match="motivo real"):
        asyncio.run(rota())


def test_clientemcp_dentro_de_rota_async(monkeypatch):
    async def falso(self, ferramenta, args):
        return {"ferramenta": ferramenta, "args": args}
    monkeypatch.setattr(fm.ClienteMCP, "_chamar", falso)

    async def rota():
        return fm.ClienteMCP("http://x").chamar("odoo_count", model="m", domain=[])
    assert asyncio.run(rota())["ferramenta"] == "odoo_count"


def _ficheiros_codigo():
    yield from RAIZ.glob("*.py")
    for d in RAIZ.iterdir():
        if d.is_dir() and d.name not in FORA and (d / "__init__.py").exists():
            yield from (p for p in d.rglob("*.py") if not (set(p.relative_to(RAIZ).parts) & FORA))


def test_ninguem_usa_asyncio_run_direto():
    """Guarda: fora de grafos/ferramentas_mcp.py ninguém chama asyncio.run (usa-se correr_assincrono)."""
    maus = []
    for p in _ficheiros_codigo():
        rel = p.relative_to(RAIZ).as_posix()
        if rel == "grafos/ferramentas_mcp.py" or ".antes" in rel:
            continue
        try:
            arv = ast.parse(p.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for n in ast.walk(arv):
            if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "run"
                    and isinstance(n.func.value, ast.Name) and n.func.value.id == "asyncio"):
                maus.append(f"{rel}:{n.lineno}")
    assert not maus, "usar grafos.ferramentas_mcp.correr_assincrono em vez de asyncio.run: " + ", ".join(maus)


def test_botao_aprovar_do_marketing_le_o_odoo(tmp_path, monkeypatch):
    """Ponta a ponta: carregar em Aprovar (rota async) tem de ler o Odoo; a recusa tem de ser a certa (hash), não «não encontro»."""
    from fastapi.testclient import TestClient
    from controlcenter.app import criar_app, hash_password
    from controlcenter.runtime import Runtime
    from grafos.ferramentas import FerramentasMemoria

    async def falso(self, ferramenta, args):
        if ferramenta == "odoo_search_read" and args.get("model") == "social.post":
            return [{"id": 7, "message": "Teste", "state": "draft", "scheduled_date": "2099-01-01 10:00:00",
                     "account_ids": [], "image_ids": []}]
        if ferramenta == "odoo_count":
            return {"result": 0}
        return []
    monkeypatch.setattr(fm.ClienteMCP, "_chamar", falso)
    rt = Runtime.memoria(tmp_path / "cc.db", caminho_kill=tmp_path / "nao", ferramentas=FerramentasMemoria())
    c = TestClient(criar_app(rt, "segredo-teste", hash_password("pw"), pyotp.random_base32()), base_url="https://cc.local")
    assert c.post("/login", data={"password": "pw"}, follow_redirects=False).status_code == 303
    r = c.post("/marketing/aprovar/acao", data={"chave": "post:7", "hash": "errado", "acao": "aprovar"}, follow_redirects=False)
    aviso = urllib.parse.unquote(r.headers.get("location", ""))
    assert "não consegui ler" not in aviso and "não encontro" not in aviso, aviso
    assert "mudou" in aviso, aviso
