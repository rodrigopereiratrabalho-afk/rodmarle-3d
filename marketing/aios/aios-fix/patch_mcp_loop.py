"""Patch 13/12/2026: chamadas MCP seguras dentro de rotas async do Control Center (aplica-se uma vez, idempotente)."""
from pathlib import Path

R = Path("/opt/rodmarle/apps/aios-v2")
f = R / "grafos/ferramentas_mcp.py"
s = f.read_text(encoding="utf-8")
if "def correr_assincrono" not in s:
    s = s.replace("import asyncio\nimport json\n", "import asyncio\nimport concurrent.futures\nimport json\n", 1)
    s = s.replace('''class ClienteMCP:''', '''def correr_assincrono(coro):
    """Corre uma corrotina e devolve o resultado, venha de onde vier a chamada (13/12/2026, pedido do Rodrigo).

    asyncio.run falha com RuntimeError quando já há um loop a correr na mesma thread, que é o caso das rotas
    `async def` do Control Center: os botões Aprovar/Editar do Marketing diziam «já não encontro este item».
    Com um loop a correr, a corrotina corre num loop próprio numa thread à parte; o resultado e os erros chegam iguais.
    Usar SEMPRE isto em vez de asyncio.run (há um teste que o garante: tests/test_mcp_dentro_do_loop.py)."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    with concurrent.futures.ThreadPoolExecutor(max_workers=1, thread_name_prefix="mcp") as ex:
        return ex.submit(asyncio.run, coro).result()


class ClienteMCP:''', 1)
    a = "            return asyncio.run(self._chamar(ferramenta, args))"
    assert s.count(a) == 1
    s = s.replace(a, "            return correr_assincrono(self._chamar(ferramenta, args))")
    f.write_text(s, encoding="utf-8")

f = R / "assistente/sistemas.py"
s = f.read_text(encoding="utf-8")
a = "asyncio.run(asyncio.wait_for(_listar(url), 30))"
if a in s:
    s = s.replace(a, "__import__('grafos.ferramentas_mcp', fromlist=['correr_assincrono']).correr_assincrono(asyncio.wait_for(_listar(url), 30))")
    f.write_text(s, encoding="utf-8")
print("patch aplicado")
