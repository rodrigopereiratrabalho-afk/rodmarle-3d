"""Control Center — Marketing: «Por aprovar» e «Calendário» (11/12/2026, pedido do Rodrigo).

Um só sítio para ver e aprovar tudo o que o marketing vai publicar ou enviar:
  - reels do Facebook/Instagram (fila do publicador no servidor: /opt/rodmarle/social-publisher/queue/*.json);
  - publicações com imagem e LinkedIn do Odoo (social.post em rascunho);
  - campanhas de email do Odoo (mailing.mailing em rascunho).
Botões: Aprovar · Pedir alteração (com nota) · Rejeitar. Cada botão leva o hash do que o Rodrigo viu: se o conteúdo
mudou entretanto, a decisão é recusada. Nada sai sem botão. Tudo fica no audit_log e na tabela marketing_decisoes.

Aprovar faz:
  reel   -> "approved": true no JSON (o publicador corre de 15 em 15 min e publica à hora marcada);
  post   -> social.post.action_schedule no Odoo (o Odoo publica à hora marcada);
  email  -> mailing.mailing.action_put_in_queue no Odoo (o Odoo envia a partir da data marcada).
Instalado a partir de app.criar_app (dentro de try: se falhar, o resto do Control Center fica igual).
"""

import base64
import calendar
import hashlib
import html
import json
import os
import re
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

E = html.escape
LX = ZoneInfo("Europe/Lisbon")
PUB = Path(os.getenv("SOCIAL_PUBLISHER_BASE", "/opt/rodmarle/social-publisher"))
CACHE = Path(__file__).resolve().parents[1] / "dados" / "marketing_cache"
R_APROVAR, R_CAL, R_ACAO = "/marketing/aprovar", "/marketing/calendario", "/marketing/aprovar/acao"
T_APROVAR, T_CAL = "Por aprovar", "Calendário"
ID_OK = re.compile(r"[A-Za-z0-9._-]{1,120}")
MESES = ["", "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
ICONE = {"reel": "🎬", "post": "🖼️", "email": "✉️"}
NOME_TIPO = {"reel": "Reel", "post": "Publicação", "email": "Campanha de email"}
EST = {"por_aprovar": ("Por aprovar", "pa"), "alteracao": ("Alteração pedida", "al"), "aprovado": ("Aprovado, agendado", "ap"),
       "publicado": ("Publicado / enviado", "pu"), "falhou": ("Falhou", "fa"), "rejeitado": ("Rejeitado", "re")}

CSS = """
.mk-it{background:var(--sup);border:1px solid var(--linha);border-radius:var(--raio);padding:12px 14px;margin:0 0 14px;box-shadow:var(--sombra);
 display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:16px}
@media(max-width:720px){.mk-it{grid-template-columns:1fr}}
.mk-it video,.mk-it img{width:100%;max-height:520px;object-fit:contain;background:#000;border-radius:8px}
.mk-it iframe{width:100%;height:420px;border:1px solid var(--linha);border-radius:8px;background:#fff}
.mk-it .t{font-weight:600;font-size:1.02rem}.mk-it .d{color:var(--txt2);font-size:.88rem;margin:2px 0 8px}
.mk-it .tx{white-space:pre-wrap;font-size:.95rem;line-height:1.45;background:transparent;color:inherit;border:1px solid var(--linha);border-radius:8px;padding:10px;max-height:320px;overflow:auto}
.mk-bts{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0;align-items:flex-start}.mk-bts form{margin:0}
.mk-bts details summary{cursor:pointer;list-style:none}.mk-bts textarea{width:100%;min-height:70px;margin:6px 0}
.mk-tag{display:inline-block;font-size:.75rem;padding:2px 8px;border-radius:99px;background:var(--linha);color:inherit;margin-right:6px}
.mk-tag.pa,.mk-tag.al,.mk-tag.ap,.mk-tag.pu,.mk-tag.fa,.mk-tag.re{color:#1d2a2e;font-weight:600}
.mk-tag.pa{background:#fde7c4}.mk-tag.al{background:#e8defc}.mk-tag.ap{background:#cfe8f5}.mk-tag.pu{background:#cdeccf}.mk-tag.fa{background:#f7c9c9}.mk-tag.re{background:#e4e4e4}
.mk-cal{width:100%;border-collapse:collapse;table-layout:fixed}.mk-cal th{font-size:.8rem;color:var(--txt2);padding:4px}
.mk-cal td{vertical-align:top;border:1px solid var(--linha);height:96px;padding:4px;font-size:.78rem;overflow:hidden}
.mk-cal td.fora{background:transparent;opacity:.45}.mk-cal td.hoje{outline:2px solid var(--acento)}
.mk-cal .n{font-weight:600;font-size:.8rem}.mk-cal a.ev{display:block;margin:2px 0;padding:2px 4px;border-radius:4px;
 white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1d2a2e!important}
.mk-cal a.pa{background:#fde7c4}.mk-cal a.al{background:#e8defc}.mk-cal a.ap{background:#cfe8f5}.mk-cal a.pu{background:#cdeccf}
.mk-cal a.fa{background:#f7c9c9}.mk-cal a.re{background:#eee;text-decoration:line-through}
.mk-nav{display:flex;gap:10px;align-items:center;margin:0 0 10px}.mk-leg span{margin-right:10px}
@media(max-width:720px){.mk-cal td{height:64px;font-size:.7rem}}
"""


# --- utilitários ----------------------------------------------------------------------------------------------------------

def _odoo():
    from grafos.ferramentas_mcp import ODOO_MCP_URL, ClienteMCP
    return ClienteMCP(ODOO_MCP_URL)


def _lista(x) -> list:
    from grafos.ferramentas_mcp import _lista as l
    return l(x)


def _utc(s) -> datetime | None:
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00").replace(" ", "T"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _lx(d: datetime | None) -> str:
    return d.astimezone(LX).strftime("%d/%m %H:%M") if d else "sem data"


def _hash(*partes) -> str:
    return hashlib.sha256(json.dumps(partes, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:24]


def garantir(con) -> None:
    con.execute("CREATE TABLE IF NOT EXISTS marketing_decisoes (id INTEGER PRIMARY KEY AUTOINCREMENT, chave TEXT NOT NULL, "
                "acao TEXT NOT NULL, nota TEXT, hash TEXT, resultado TEXT, em TEXT NOT NULL)")
    con.commit()


def _decisoes(con) -> dict:
    """Última decisão por chave: {chave: {acao, nota, hash, em}}."""
    garantir(con)
    out = {}
    for ch, ac, nota, h, res, em in con.execute("SELECT chave, acao, nota, hash, resultado, em FROM marketing_decisoes ORDER BY id"):
        out[ch] = {"acao": ac, "nota": nota, "hash": h, "resultado": res, "em": em}
    return out


# --- recolha: reels (fila do publicador) -------------------------------------------------------------------------------------

def _reels() -> list[dict]:
    out = []
    for pasta, base in (("queue", None), ("done", "publicado"), ("failed", "falhou")):
        d = PUB / pasta
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.json")):
            try:
                j = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            rid = str(j.get("id") or f.stem)
            if not ID_OK.fullmatch(rid):
                continue
            est = base or ("rejeitado" if j.get("rejected") else "aprovado" if j.get("approved") else "por_aprovar")
            alvo = ", ".join({"instagram": "Instagram", "facebook": "Facebook"}.get(t, t) for t in j.get("targets") or [])
            out.append({"tipo": "reel", "chave": f"reel:{rid}", "ref": rid, "ficheiro": str(f), "titulo": j.get("title") or ((j.get("caption") or "").splitlines() or [rid])[0][:90],
                        "texto": j.get("caption") or "", "quando": _utc(j.get("publish_at")), "canais": alvo, "estado": est,
                        "media": f"/marketing/media/reel/{rid}", "hash": _hash(j.get("caption"), j.get("publish_at"), j.get("video_url"), j.get("targets")),
                        "erro": j.get("last_error") or ""})
    return out


# --- recolha: Odoo ------------------------------------------------------------------------------------------------------------

def _odoo_itens(desde: datetime | None = None) -> tuple[list[dict], str]:
    """Publicações e campanhas do Odoo. Devolve (itens, aviso). Estado desconhecido nunca vira lista vazia em silêncio."""
    itens, avisos = [], []
    try:
        od = _odoo()
        nomes_media = {"facebook": "Facebook", "instagram": "Instagram", "linkedin": "LinkedIn", "youtube": "YouTube", "twitter": "X"}
        contas = {}
        for a in _lista(od.chamar("odoo_search_read", model="social.account", domain=[], fields=["id", "name", "media_type"], limit=50)):
            mt = a.get("media_type")
            mt = mt[1] if isinstance(mt, list) and len(mt) > 1 else mt
            contas[int(a["id"])] = nomes_media.get(str(mt or "").lower(), str(mt or a.get("name") or ""))
        dom = [["state", "in", ["draft", "scheduled", "posting", "posted"]]]
        for p in _lista(od.chamar("odoo_search_read", model="social.post", domain=dom, limit=200, order="id desc",
                                  fields=["id", "message", "state", "scheduled_date", "published_date", "account_ids", "image_ids", "has_post_errors"])):
            st = p.get("state")
            est = {"draft": "por_aprovar", "scheduled": "aprovado", "posting": "aprovado", "posted": "publicado"}.get(st, "por_aprovar")
            if p.get("has_post_errors"):
                est = "falhou"
            quando = _utc(p.get("published_date") if st == "posted" else p.get("scheduled_date"))
            ims = [int(i) for i in (p.get("image_ids") or [])]
            nomes = ", ".join(sorted({contas.get(int(a), str(a)) for a in (p.get("account_ids") or [])}))
            msg = p.get("message") or ""
            itens.append({"tipo": "post", "chave": f"post:{p['id']}", "ref": int(p["id"]), "titulo": (msg.splitlines() or [""])[0][:90],
                          "texto": msg, "quando": quando, "canais": nomes, "estado": est,
                          "media": f"/marketing/media/odoo/{ims[0]}" if ims else "", "hash": _hash(msg, p.get("scheduled_date"), ims, p.get("account_ids"))})
    except Exception as ex:  # noqa: BLE001
        avisos.append(f"publicações do Odoo ({type(ex).__name__}: {str(ex)[:120]})")
    try:
        od = _odoo()
        for m in _lista(od.chamar("odoo_search_read", model="mailing.mailing", domain=[["mailing_type", "=", "mail"]], limit=60, order="id desc",
                                  fields=["id", "subject", "state", "schedule_date", "sent_date", "contact_list_ids", "expected", "sent", "opened", "clicked", "replied"])):
            st = m.get("state")
            est = {"draft": "por_aprovar", "in_queue": "aprovado", "sending": "aprovado", "done": "publicado"}.get(st, "por_aprovar")
            quando = _utc(m.get("sent_date") if st == "done" else m.get("schedule_date"))
            stats = (f"{m.get('sent') or 0} enviados · {m.get('opened') or 0} abertos · {m.get('clicked') or 0} cliques"
                     if st == "done" else f"{m.get('expected') or 0} destinatários previstos")
            itens.append({"tipo": "email", "chave": f"email:{m['id']}", "ref": int(m["id"]), "titulo": m.get("subject") or "(sem assunto)",
                          "texto": stats, "quando": quando, "canais": "Email (ai@rodmarle.com)", "estado": est,
                          "media": f"/marketing/media/email/{m['id']}", "hash": _hash(m.get("subject"), m.get("schedule_date"), m.get("contact_list_ids"))})
    except Exception as ex:  # noqa: BLE001
        avisos.append(f"campanhas de email do Odoo ({type(ex).__name__}: {str(ex)[:120]})")
    return itens, ("Não consegui ler " + "; ".join(avisos) + ". O que não aparece aqui está DESCONHECIDO, não vazio.") if avisos else ""


def recolher(con) -> tuple[list[dict], str]:
    itens, aviso = _odoo_itens()
    itens += _reels()
    dec = _decisoes(con)
    for it in itens:
        d = dec.get(it["chave"])
        it["decisao"] = d
        if it["estado"] == "por_aprovar" and d and d["hash"] == it["hash"]:
            if d["acao"] == "rejeitar":
                it["estado"] = "rejeitado"
            elif d["acao"] == "alterar":
                it["estado"] = "alteracao"
    return itens, aviso


_CONT = {"em": None, "n": 0}


def contagem(con) -> int:
    """Para o Início: guardada 5 minutos (não pôr o Odoo no caminho de cada abertura da página)."""
    agora = datetime.now(timezone.utc)
    if _CONT["em"] and agora - _CONT["em"] < timedelta(minutes=5):
        return _CONT["n"]
    try:
        itens, _ = recolher(con)
        n = sum(1 for i in itens if i["estado"] == "por_aprovar" and i["quando"])
    except Exception:
        n = 0
    _CONT.update(em=agora, n=n)
    return n


# --- páginas -----------------------------------------------------------------------------------------------------------------

def _media(it: dict) -> str:
    if not it.get("media"):
        return "<div class=d>(sem imagem)</div>"
    if it["tipo"] == "reel":
        return f"<video controls preload=metadata playsinline src='{E(it['media'])}'></video>"
    if it["tipo"] == "email":
        return f"<iframe sandbox loading=lazy src='{E(it['media'])}' title='pré-visualização do email'></iframe>"
    return f"<img loading=lazy src='{E(it['media'])}' alt=''>"


def _botoes(it: dict) -> str:
    def f(acao, rotulo, classe="", nota=False):
        caixa = "<textarea name=nota required placeholder='O que mudar? (ex.: trocar a frase de abertura, outra foto, outra data)'></textarea>" if nota else ""
        return (f"<form method=post action='{R_ACAO}'><input type=hidden name=chave value='{E(it['chave'])}'>"
                f"<input type=hidden name=hash value='{E(it['hash'])}'><input type=hidden name=acao value='{acao}'>{caixa}"
                f"<button class='{classe}'>{E(rotulo)}</button></form>")
    if it["estado"] in ("por_aprovar", "alteracao"):
        return ("<div class=mk-bts>" + f("aprovar", "✓ Aprovar", "ok")
                + f"<details><summary class=botao>✎ Pedir alteração</summary>{f('alterar', 'Enviar pedido', '', True)}</details>"
                + f("rejeitar", "✕ Rejeitar", "nao") + "</div>")
    if it["estado"] == "aprovado" and it["tipo"] == "reel":
        return "<div class=mk-bts>" + f("desaprovar", "Tirar da agenda (não publicar)", "nao") + "</div>"
    return ""


def _cartao(it: dict) -> str:
    rot, cls = EST[it["estado"]]
    d = it.get("decisao")
    nota = ""
    if d and d.get("acao") == "alterar" and it["estado"] == "alteracao":
        nota = f"<p class=d>✎ Pediste: <i>{E(d.get('nota') or '')}</i> · o Claude prepara a nova versão.</p>"
    return (f"<article class=mk-it id='{E(it['chave'])}'><div>{_media(it)}</div><div>"
            f"<div><span class='mk-tag {cls}'>{E(rot)}</span><span class=mk-tag>{ICONE[it['tipo']]} {E(NOME_TIPO[it['tipo']])}</span></div>"
            f"<div class=t>{E(it['titulo'])}</div><div class=d>📅 {E(_lx(it['quando']))} (hora de Lisboa) · {E(it['canais'] or '—')}</div>"
            f"<div class=tx>{E(it['texto'])}</div>" + (f"<p class=d>⚠️ {E(it['erro'])}</p>" if it.get("erro") else "")
            + nota + _botoes(it) + "</div></article>")


def pagina_aprovar(con, aviso: str = "") -> str:
    itens, desconhecido = recolher(con)
    agora = datetime.now(timezone.utc)
    chave = lambda i: (i["quando"] or agora + timedelta(days=3650))
    pend = sorted([i for i in itens if i["estado"] == "por_aprovar" and i["quando"]], key=chave)
    sem_data = [i for i in itens if i["estado"] == "por_aprovar" and not i["quando"]]
    alt = sorted([i for i in itens if i["estado"] == "alteracao"], key=chave)
    agend = sorted([i for i in itens if i["estado"] == "aprovado"], key=chave)
    falh = [i for i in itens if i["estado"] == "falhou"]
    topo = ("<p class=sub>Tudo o que o marketing vai publicar ou enviar passa por aqui. O Claude prepara, tu aprovas com um botão e "
            "o sistema publica à hora marcada. Sem o teu OK nada sai.</p>")
    return (f"<style>{CSS}</style>" + (f"<p class=aviso>{E(aviso)}</p>" if aviso else "") + topo
            + (f"<p class=aviso>{E(desconhecido)}</p>" if desconhecido else "")
            + (f"<h2>Falhou ({len(falh)})</h2>" + "".join(_cartao(i) for i in falh) if falh else "")
            + f"<h2>À tua espera ({len(pend)})</h2>" + ("".join(_cartao(i) for i in pend) or "<p class=vazio>Nada à tua espera. 👍</p>")
            + (f"<h2>Alterações pedidas ({len(alt)})</h2>" + "".join(_cartao(i) for i in alt) if alt else "")
            + (f"<details class=antigos><summary>Rascunhos antigos sem data ({len(sem_data)}): rejeita os que já não servem</summary>"
               + "".join(_cartao(i) for i in sem_data) + "</details>" if sem_data else "")
            + (f"<details class=antigos><summary>Aprovado e agendado ({len(agend)})</summary>" + "".join(_cartao(i) for i in agend) + "</details>" if agend else "")
            + f"<p><a href='{R_CAL}'>Ver tudo no calendário →</a></p>")


def pagina_calendario(con, mes: str = "") -> str:
    hoje = datetime.now(LX).date()
    try:
        a, m = (int(x) for x in mes.split("-")) if mes else (hoje.year, hoje.month)
        date(a, m, 1)
    except (ValueError, TypeError):
        a, m = hoje.year, hoje.month
    itens, desconhecido = recolher(con)
    por_dia: dict[date, list] = {}
    sem_data = []
    for it in itens:
        if it["quando"]:
            por_dia.setdefault(it["quando"].astimezone(LX).date(), []).append(it)
        elif it["estado"] in ("por_aprovar", "alteracao"):
            sem_data.append(it)
    ant = date(a, m, 1) - timedelta(days=1)
    seg = date(a, m, 28) + timedelta(days=7)
    linhas = []
    for semana in calendar.Calendar(0).monthdatescalendar(a, m):
        tds = []
        for d in semana:
            evs = "".join(f"<a class='ev {EST[i['estado']][1]}' href='{R_APROVAR}#{E(i['chave'])}' title='{E(EST[i['estado']][0])}: {E(i['titulo'])}'>"
                          f"{ICONE[i['tipo']]} {E(i['quando'].astimezone(LX).strftime('%H:%M'))} {E(i['titulo'])}</a>"
                          for i in sorted(por_dia.get(d, []), key=lambda i: i["quando"]))
            cls = " ".join(c for c in ("fora" if d.month != m else "", "hoje" if d == hoje else "") if c)
            tds.append(f"<td class='{cls}'><div class=n>{d.day}</div>{evs}</td>")
        linhas.append("<tr>" + "".join(tds) + "</tr>")
    leg = "".join(f"<span><span class='mk-tag {c}'>{E(r)}</span></span>" for r, c in EST.values())
    return (f"<style>{CSS}</style>" + (f"<p class=aviso>{E(desconhecido)}</p>" if desconhecido else "")
            + f"<div class=mk-nav><a class=botao href='{R_CAL}?mes={ant.year}-{ant.month:02d}'>←</a><h2 style='margin:0'>{MESES[m].capitalize()} {a}</h2>"
              f"<a class=botao href='{R_CAL}?mes={seg.year}-{seg.month:02d}'>→</a></div>"
            + f"<p class='m mk-leg'>🎬 reel · 🖼️ publicação · ✉️ email &nbsp; {leg}</p>"
            + "<div style='overflow-x:auto'><table class=mk-cal><tr>" + "".join(f"<th>{d}</th>" for d in DIAS) + "</tr>" + "".join(linhas) + "</table></div>"
            + (f"<details><summary>Rascunhos sem data ({len(sem_data)})</summary>" + "".join(
                f"<p><a href='{R_APROVAR}#{E(i['chave'])}'>{ICONE[i['tipo']]} {E(i['titulo'])}</a></p>" for i in sem_data) + "</details>" if sem_data else ""))


# --- ações -------------------------------------------------------------------------------------------------------------------

def _escrever_json(f: Path, j: dict) -> None:
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding="utf-8")
    os.chmod(tmp, 0o600)
    os.replace(tmp, f)


def decidir(con, chave: str, h: str, acao: str, nota: str) -> str:
    """Executa a decisão. Devolve a mensagem para o Rodrigo. Levanta ValueError com o motivo em português."""
    if acao not in ("aprovar", "alterar", "rejeitar", "desaprovar"):
        raise ValueError("ação inválida")
    if acao == "alterar" and not nota.strip():
        raise ValueError("escreve o que queres mudar")
    itens, _ = recolher(con)
    it = next((i for i in itens if i["chave"] == chave), None)
    if not it:
        raise ValueError("já não encontro este item (foi apagado ou mudou de sítio)")
    if it["hash"] != h:
        raise ValueError("o conteúdo mudou desde que o abriste: vê outra vez antes de decidir")
    if acao == "desaprovar":
        if it["tipo"] != "reel" or it["estado"] != "aprovado":
            raise ValueError("só dá para tirar da agenda um reel aprovado que ainda não saiu")
    elif it["estado"] not in ("por_aprovar", "alteracao"):
        raise ValueError("este item já não está à espera de decisão")
    res = ""
    if acao in ("aprovar", "desaprovar") and it["tipo"] == "reel":
        f = Path(it["ficheiro"])
        if f.parent != PUB / "queue":
            raise ValueError("este reel já não está na fila")
        j = json.loads(f.read_text(encoding="utf-8"))
        j["approved"] = acao == "aprovar"
        j.pop("rejected", None)
        j["approved_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds") if acao == "aprovar" else None
        _escrever_json(f, j)
        res = (f"Reel aprovado: sai a {_lx(it['quando'])} em {it['canais']}." if acao == "aprovar" else "Reel tirado da agenda: não vai ser publicado.")
    elif acao == "aprovar" and it["tipo"] == "post":
        if it["quando"] and it["quando"] < datetime.now(timezone.utc) + timedelta(minutes=5):
            raise ValueError("a data desta publicação já passou: pede alteração para lhe dar uma data nova")
        _odoo().chamar("odoo_action", model="social.post", method="action_schedule", ids=[it["ref"]])
        res = f"Publicação agendada no Odoo para {_lx(it['quando'])} ({it['canais']})."
    elif acao == "aprovar" and it["tipo"] == "email":
        if it["quando"] and it["quando"] < datetime.now(timezone.utc) + timedelta(minutes=5):
            raise ValueError("a data desta campanha já passou: pede alteração para lhe dar uma data nova")
        _odoo().chamar("odoo_action", model="mailing.mailing", method="action_put_in_queue", ids=[it["ref"]])
        res = f"Campanha posta na fila do Odoo: sai a {_lx(it['quando'])}."
    elif acao == "rejeitar" and it["tipo"] == "reel":
        f = Path(it["ficheiro"])
        j = json.loads(f.read_text(encoding="utf-8"))
        j["approved"], j["rejected"] = False, True
        _escrever_json(f, j)
        res = "Reel rejeitado: não vai ser publicado."
    elif acao == "rejeitar":
        res = "Rejeitado: fica fora da agenda (continua em rascunho no Odoo)."
    else:
        res = "Pedido de alteração registado. O Claude prepara uma nova versão e volta a aparecer aqui."
    garantir(con)
    con.execute("INSERT INTO marketing_decisoes (chave, acao, nota, hash, resultado, em) VALUES (?,?,?,?,?,?)",
                (chave, acao, nota.strip()[:2000] or None, h, res, datetime.now(timezone.utc).isoformat(timespec="seconds")))
    con.commit()
    _CONT["em"] = None
    return res


# --- media (vídeo dos reels, imagens e emails do Odoo), com cache local ---------------------------------------------------------

def media_reel(rid: str) -> Path | None:
    if not ID_OK.fullmatch(rid):
        return None
    for pasta in ("queue", "done", "failed"):
        d = PUB / pasta
        if not d.is_dir():
            continue
        for g in d.glob("*.json"):
            try:
                j = json.loads(g.read_text(encoding="utf-8"))
            except Exception:
                continue
            if str(j.get("id") or g.stem) != rid:
                continue
            local = PUB / "media" / f"{rid}.mp4"
            if local.is_file() and local.stat().st_size > 0:
                return local
            url = str(j.get("video_url") or "")
            if not url.startswith("https://"):
                return None
            CACHE.mkdir(parents=True, exist_ok=True)
            c = CACHE / f"reel-{rid}-{hashlib.sha256(url.encode()).hexdigest()[:12]}.mp4"
            if not c.is_file():
                with urllib.request.urlopen(url, timeout=120) as r:
                    dados = r.read(200 * 1024 * 1024)
                tmp = c.with_suffix(".part")
                tmp.write_bytes(dados)
                os.replace(tmp, c)
            return c
    return None


def media_odoo_imagem(att_id: int) -> tuple[bytes, str] | None:
    CACHE.mkdir(parents=True, exist_ok=True)
    c = CACHE / f"att-{int(att_id)}.bin"
    meta = CACHE / f"att-{int(att_id)}.mime"
    if c.is_file() and meta.is_file():
        return c.read_bytes(), meta.read_text()
    r = _lista(_odoo().chamar("odoo_read", model="ir.attachment", ids=[int(att_id)], fields=["datas", "mimetype"]))
    if not r or not r[0].get("datas"):
        return None
    mime = str(r[0].get("mimetype") or "image/jpeg")
    if not mime.startswith("image/"):
        return None
    dados = base64.b64decode(r[0]["datas"])
    c.write_bytes(dados)
    meta.write_text(mime)
    return dados, mime


def media_email(mid: int) -> str:
    r = _lista(_odoo().chamar("odoo_read", model="mailing.mailing", ids=[int(mid)], fields=["body_html", "subject", "mailing_type"]))
    if not r or r[0].get("mailing_type") not in (None, False, "mail"):
        return "<p>Sem pré-visualização.</p>"
    return f"<!doctype html><meta charset=utf-8><base target=_blank><h3 style='font-family:sans-serif'>{E(r[0].get('subject') or '')}</h3>" + str(r[0].get("body_html") or "")


# --- instalação --------------------------------------------------------------------------------------------------------------

def bloco_inicio(con) -> str:
    n = contagem(con)
    if not n:
        return ""
    return (f"<section class=sec><h2>Marketing</h2><a href='{R_APROVAR}' style='color:inherit'><p class=m>📣 {n} publicações/campanhas "
            f"à espera da tua aprovação.</p><p><b>Ver e aprovar →</b></p></a></section>")


def instalar(app, rt, segredo: str, sessao_segundos: int, aprovador: str = "rodrigo") -> None:
    import urllib.parse
    from fastapi import Request
    from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
    from itsdangerous import BadSignature, TimestampSigner
    signer = TimestampSigner(segredo)

    def sessao_ok(req: Request) -> bool:
        c = req.cookies.get("cc")
        if not c:
            return False
        try:
            return signer.unsign(c, max_age=sessao_segundos) == b"rodrigo"
        except BadSignature:
            return False

    def moldura(titulo: str, corpo: str) -> HTMLResponse:
        from .estilo import pagina as m
        try:
            from .departamentos import separadores
            corpo = separadores(titulo) + corpo
        except Exception:
            pass
        try:
            from .inicio import contagens_menu
            cont = contagens_menu(rt)
        except Exception:
            cont = None
        return HTMLResponse(m(titulo, corpo, "/marketing", "", cont))

    def _erro(exc) -> str:
        return f"<p class=aviso>Erro a montar esta página: {E(type(exc).__name__)}: {E(str(exc)[:200])}</p>"

    @app.get(R_APROVAR, response_class=HTMLResponse)
    def mk_aprovar(req: Request, aviso: str = ""):
        if not sessao_ok(req):
            return RedirectResponse("/login", status_code=303)
        try:
            corpo = pagina_aprovar(rt.repo.con, aviso[:300])
        except Exception as exc:  # noqa: BLE001
            corpo = _erro(exc)
        return moldura(T_APROVAR, corpo)

    @app.get(R_CAL, response_class=HTMLResponse)
    def mk_calendario(req: Request, mes: str = ""):
        if not sessao_ok(req):
            return RedirectResponse("/login", status_code=303)
        try:
            corpo = pagina_calendario(rt.repo.con, mes[:7])
        except Exception as exc:  # noqa: BLE001
            corpo = _erro(exc)
        return moldura(T_CAL, corpo)

    @app.post(R_ACAO)
    async def mk_acao(req: Request):
        if not sessao_ok(req):
            return RedirectResponse("/login", status_code=303)
        f = {k: str(v) for k, v in (await req.form()).items()}
        chave, h, acao, nota = f.get("chave", "")[:140], f.get("hash", "")[:40], f.get("acao", "")[:20], f.get("nota", "")[:2000]
        try:
            msg = decidir(rt.repo.con, chave, h, acao, nota)
            recusado = None
        except ValueError as exc:
            msg, recusado = f"Não feito: {exc}", str(exc)
        except Exception as exc:  # noqa: BLE001
            msg, recusado = f"Não feito: {type(exc).__name__}: {str(exc)[:160]}", type(exc).__name__
        try:
            rt.repo.auditar(None, "controlcenter", {"evento": "marketing_" + acao, "chave": chave, "hash": h[:16], "recusado": recusado},
                            ator=aprovador)
        except Exception:
            pass
        return RedirectResponse(R_APROVAR + "?aviso=" + urllib.parse.quote(msg[:280]), status_code=303)

    @app.get("/marketing/media/reel/{rid}")
    def mk_media_reel(req: Request, rid: str):
        if not sessao_ok(req):
            return Response(status_code=401)
        try:
            p = media_reel(rid)
        except Exception:
            p = None
        return FileResponse(p, media_type="video/mp4") if p else Response(status_code=404)

    @app.get("/marketing/media/odoo/{att_id}")
    def mk_media_odoo(req: Request, att_id: int):
        if not sessao_ok(req):
            return Response(status_code=401)
        try:
            r = media_odoo_imagem(att_id)
        except Exception:
            r = None
        return Response(r[0], media_type=r[1], headers={"Cache-Control": "private, max-age=86400"}) if r else Response(status_code=404)

    @app.get("/marketing/media/email/{mid}")
    def mk_media_email(req: Request, mid: int):
        if not sessao_ok(req):
            return Response(status_code=401)
        try:
            corpo = media_email(mid)
        except Exception as exc:  # noqa: BLE001
            corpo = f"<p>Sem pré-visualização ({E(type(exc).__name__)}).</p>"
        return HTMLResponse(corpo, headers={"Content-Security-Policy": "script-src 'none'; frame-ancestors 'self'"})


def instalar_menu() -> None:
    """Separadores «Por aprovar» e «Calendário» no Marketing e cartão no Início."""
    from . import departamentos as dp
    from . import inicio
    for k, (nome, tabs) in list(dp.DEPARTAMENTOS.items()):
        if nome == "Marketing":
            novos = [(R_APROVAR, T_APROVAR), (R_CAL, T_CAL)]
            dp.DEPARTAMENTOS[k] = (nome, novos + [t for t in tabs if t[0] not in (R_APROVAR, R_CAL)])
            dp.PAGINAS.setdefault(T_APROVAR, (k, R_APROVAR))
            dp.PAGINAS.setdefault(T_CAL, (k, R_CAL))
    if getattr(inicio, "_MARKETING_INSTALADO", False):
        return
    ini_orig = inicio.pagina_inicio

    def pagina_inicio(rt) -> str:
        s = ini_orig(rt)
        try:
            b = bloco_inicio(rt.repo.con)
        except Exception:
            b = ""
        if b and "<div class=duas>" in s:
            return s.replace("<div class=duas>", b + "<div class=duas>", 1)
        return s + b

    inicio.pagina_inicio = pagina_inicio
    inicio._MARKETING_INSTALADO = True
