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
R_GERAL, R_RES, R_EMAILS, R_EDITAR = "/marketing/geral", "/marketing/resultados", "/marketing/emails", "/marketing/aprovar/editar"
T_APROVAR, T_CAL, T_GERAL, T_RES, T_EMAILS = "Por aprovar", "Calendário", "Visão geral", "Resultados", "Emails"
REDES = {"facebook": "Facebook", "instagram": "Instagram", "linkedin": "LinkedIn", "youtube": "YouTube", "twitter": "X"}
ID_OK = re.compile(r"[A-Za-z0-9._-]{1,120}")
MESES = ["", "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
ICONE = {"reel": "🎬", "post": "🖼️", "email": "✉️"}
NOME_TIPO = {"reel": "Reel", "post": "Publicação", "email": "Campanha de email"}
EST = {"por_aprovar": ("Por aprovar", "pa"), "alteracao": ("Alteração pedida", "al"), "aprovado": ("Aprovado, agendado", "ap"),
       "publicado": ("Publicado / enviado", "pu"), "falhou": ("Falhou", "fa"), "rejeitado": ("Rejeitado", "re")}

CSS = """
.mk-bts button:disabled{opacity:.5;cursor:not-allowed}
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
.mk-kpis{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:0 0 16px}
.mk-kpis a,.mk-kpis div{background:var(--sup);border:1px solid var(--linha);border-radius:var(--raio-p,10px);padding:10px 12px;color:inherit}
.mk-kpis b{display:block;font-size:1.45rem}.mk-kpis span{color:var(--txt2);font-size:.82rem}
.mk-al{border-left:4px solid var(--aviso,#e0a100);background:var(--sup);border-radius:8px;padding:8px 12px;margin:0 0 8px}
.mk-al.erro{border-left-color:var(--erro,#d33)}.mk-al.ok{border-left-color:var(--acento,#2a8)}
.mk-tab{width:100%;border-collapse:collapse;font-size:.88rem}.mk-tab th,.mk-tab td{border-top:1px solid var(--linha);padding:6px 8px;text-align:left;vertical-align:top}
.mk-tab td.n{text-align:right;white-space:nowrap}.mk-ag h3{margin:14px 0 6px;font-size:.95rem}
.mk-ag a{display:block;padding:6px 10px;border-radius:8px;margin:0 0 6px;color:#1d2a2e!important}
.mk-ag a.pa{background:#fde7c4}.mk-ag a.al{background:#e8defc}.mk-ag a.ap{background:#cfe8f5}.mk-ag a.pu{background:#cdeccf}.mk-ag a.fa{background:#f7c9c9}.mk-ag a.re{background:#eee}
.mk-ed input,.mk-ed textarea{width:100%;margin:4px 0 8px;font:inherit;color:inherit;background:transparent;border:1px solid var(--linha);border-radius:8px;padding:8px}
.mk-ed textarea{min-height:160px}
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
            if j.get("postiz") and est == "aprovado":
                alvo += " · já agendado no Postiz"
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
        q = it["quando"].astimezone(LX).strftime("%Y-%m-%dT%H:%M") if it["quando"] else ""
        rot_txt = "Assunto do email" if it["tipo"] == "email" else "Texto da publicação"
        val_txt = it["titulo"] if it["tipo"] == "email" else it["texto"]
        campo = (f"<input name=texto value='{E(val_txt)}' required>" if it["tipo"] == "email"
                 else f"<textarea name=texto required>{E(val_txt)}</textarea>")
        editar = (f"<details><summary class=botao>✏️ Editar texto e data</summary><form class=mk-ed method=post action='{R_EDITAR}'>"
                  f"<input type=hidden name=chave value='{E(it['chave'])}'><input type=hidden name=hash value='{E(it['hash'])}'>"
                  f"<label class=d>{rot_txt}</label>{campo}<label class=d>Dia e hora (Lisboa)</label>"
                  f"<input type=datetime-local name=quando value='{q}' required><button>Guardar</button></form></details>")
        aprovar = (f("aprovar", "✓ Aprovar", "ok") if it["tipo"] != "reel" or _publicador()["ligado"]
                   else "<button class=ok disabled title='Falta ligar a ferramenta de publicação'>✓ Aprovar (falta ligar a publicação)</button>")
        return ("<div class=mk-bts>" + aprovar + editar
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
            + nota + _aviso_reel(it) + _botoes(it) + "</div></article>")


def _aviso_reel(it: dict) -> str:
    if it["tipo"] != "reel" or it["estado"] not in ("por_aprovar", "alteracao", "aprovado") or _publicador()["ligado"]:
        return ""
    return ("<p class=aviso>⚠️ Ainda não há ferramenta de publicação ligada (Postiz ou app Meta). "
            + ("Este reel está aprovado mas <b>não vai sair</b> até a ligação estar feita." if it["estado"] == "aprovado"
               else "Podes ver e pedir alterações, mas só dá para aprovar depois de ligar a publicação.") + "</p>")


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
    agenda = []
    for d in sorted(k for k in por_dia if k.year == a and k.month == m):
        agenda.append(f"<h3>{DIAS[d.weekday()]} {d.day}/{d.month}</h3>" + "".join(
            f"<a class='{EST[i['estado']][1]}' href='{R_APROVAR}#{E(i['chave'])}'>{ICONE[i['tipo']]} <b>{E(i['quando'].astimezone(LX).strftime('%H:%M'))}</b> "
            f"{E(i['titulo'][:90])} <span class=m>({E(EST[i['estado']][0])} · {E(i['canais'])})</span></a>" for i in sorted(por_dia[d], key=lambda i: i["quando"])))
    return (f"<style>{CSS}</style>" + (f"<p class=aviso>{E(desconhecido)}</p>" if desconhecido else "")
            + f"<div class=mk-nav><a class=botao href='{R_CAL}?mes={ant.year}-{ant.month:02d}'>←</a><h2 style='margin:0'>{MESES[m].capitalize()} {a}</h2>"
              f"<a class=botao href='{R_CAL}?mes={seg.year}-{seg.month:02d}'>→</a></div>"
            + f"<p class='m mk-leg'>🎬 reel · 🖼️ publicação · ✉️ email &nbsp; {leg}</p>"
            + "<div style='overflow-x:auto'><table class=mk-cal><tr>" + "".join(f"<th>{d}</th>" for d in DIAS) + "</tr>" + "".join(linhas) + "</table></div>"
            + "<h2>Agenda do mês</h2><div class=mk-ag>" + ("".join(agenda) or "<p class=m>Nada neste mês.</p>") + "</div>"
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
        if acao == "aprovar" and not _publicador()["ligado"]:
            raise ValueError("ainda não há ferramenta de publicação ligada (falta a chave do Postiz ou da app Meta): "
                             "se aprovasse agora, o reel falhava à hora marcada. Assim que a ligação estiver feita, o botão passa a funcionar")
        if acao == "desaprovar" and j.get("postiz"):
            raise ValueError("este reel já foi enviado ao Postiz e está agendado lá: para o cancelar, pede ao Claude ou apaga-o no Postiz")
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



# --- editar no cartão ------------------------------------------------------------------------------------------------------

def editar(con, chave: str, h: str, texto: str, quando: str) -> str:
    texto = (texto or "").replace("\r\n", "\n").strip()
    if not texto:
        raise ValueError("o texto não pode ficar vazio")
    try:
        q = datetime.fromisoformat(quando).replace(tzinfo=LX).astimezone(timezone.utc)
    except (TypeError, ValueError):
        raise ValueError("data inválida")
    if q < datetime.now(timezone.utc) + timedelta(minutes=10):
        raise ValueError("escolhe uma data e hora no futuro (pelo menos daqui a 10 minutos)")
    itens, _ = recolher(con)
    it = next((i for i in itens if i["chave"] == chave), None)
    if not it:
        raise ValueError("já não encontro este item")
    if it["hash"] != h:
        raise ValueError("o conteúdo mudou desde que o abriste: vê outra vez antes de editar")
    if it["estado"] not in ("por_aprovar", "alteracao"):
        raise ValueError("só se edita o que ainda não foi aprovado")
    odoo_q = q.strftime("%Y-%m-%d %H:%M:%S")
    if it["tipo"] == "reel":
        f = Path(it["ficheiro"])
        j = json.loads(f.read_text(encoding="utf-8"))
        j["caption"], j["publish_at"] = texto[:2200], q.strftime("%Y-%m-%dT%H:%M:%SZ")
        _escrever_json(f, j)
    elif it["tipo"] == "post":
        _odoo().chamar("odoo_write", model="social.post", ids=[it["ref"]],
                       values={"message": texto, "scheduled_date": odoo_q, "post_method": "scheduled"})
    else:
        _odoo().chamar("odoo_write", model="mailing.mailing", ids=[it["ref"]],
                       values={"subject": texto[:200], "schedule_date": odoo_q, "schedule_type": "scheduled"})
    garantir(con)
    con.execute("INSERT INTO marketing_decisoes (chave, acao, nota, hash, resultado, em) VALUES (?,?,?,?,?,?)",
                (chave, "editar", texto[:2000], h, f"editado para {_lx(q)}", datetime.now(timezone.utc).isoformat(timespec="seconds")))
    con.commit()
    _CONT["em"] = None
    return f"Guardado. Fica para {_lx(q)}. Vê como ficou e carrega em Aprovar quando estiver bem."


# --- visão geral, resultados e emails ----------------------------------------------------------------------------------------

def _m2o(v):
    return v[1] if isinstance(v, list) and len(v) > 1 else (v or "")


def _contas() -> list[dict]:
    out = []
    for a in _lista(_odoo().chamar("odoo_search_read", model="social.account", domain=[], limit=50,
                                   fields=["id", "name", "media_type", "audience", "engagement", "stats_link", "is_media_disconnected"])):
        mt = str(_m2o(a.get("media_type")) if isinstance(a.get("media_type"), list) else a.get("media_type") or "").lower()
        if mt in REDES:
            out.append({"id": a["id"], "rede": REDES[mt], "nome": a.get("name") or "", "seguidores": a.get("audience") or 0,
                        "interacoes": a.get("engagement") or 0, "link": a.get("stats_link") or "", "desligada": bool(a.get("is_media_disconnected"))})
    return out


def _publicador() -> dict:
    env = PUB / ".env"
    chaves = set()
    try:
        for l in env.read_text(encoding="utf-8").splitlines():
            k, _, v = l.partition("=")
            if v.strip():
                chaves.add(k.strip())
    except OSError:
        pass
    log = PUB / "cron.log"
    ultima = datetime.fromtimestamp(log.stat().st_mtime, timezone.utc) if log.is_file() else None
    motor = "Postiz" if "POSTIZ_API_KEY" in chaves else "Meta" if {"META_PAGE_TOKEN", "META_PAGE_ID", "META_IG_USER_ID"} <= chaves else ""
    return {"ligado": bool(motor), "motor": motor, "ultima": ultima}


def _mailings() -> list[dict]:
    return _lista(_odoo().chamar("odoo_search_read", model="mailing.mailing", domain=[["mailing_type", "=", "mail"]], limit=60, order="id desc",
                                 fields=["id", "subject", "state", "schedule_date", "sent_date", "contact_list_ids", "expected", "sent", "delivered",
                                         "opened", "clicked", "replied", "bounced", "failed", "opened_ratio", "replied_ratio", "bounced_ratio",
                                         "clicks_ratio", "received_ratio", "crm_lead_count", "sale_quotation_count"]))


def pagina_geral(con) -> str:
    agora = datetime.now(timezone.utc)
    itens, desconhecido = recolher(con)
    pend = [i for i in itens if i["estado"] == "por_aprovar" and i["quando"]]
    prox7 = sorted([i for i in itens if i["quando"] and agora <= i["quando"] <= agora + timedelta(days=7)
                    and i["estado"] not in ("rejeitado",)], key=lambda i: i["quando"])
    feitos30 = [i for i in itens if i["estado"] == "publicado" and i["quando"] and i["quando"] >= agora - timedelta(days=30)]
    alertas = []
    try:
        contas = _contas()
    except Exception as ex:  # noqa: BLE001
        contas, alertas = [], [("erro", f"Não consegui ler as redes sociais no Odoo ({type(ex).__name__}): números das redes DESCONHECIDOS.")]
    for c in contas:
        if c["desligada"]:
            alertas.append(("erro", f"A conta {c['rede']} está desligada do Odoo: volta a ligá-la em Marketing Social → Configuração."))
    pub = _publicador()
    reels_aprov = [i for i in itens if i["tipo"] == "reel" and i["estado"] == "aprovado"]
    if not pub["ligado"]:
        alertas.append(("erro" if reels_aprov else "", "Os reels ainda não saem sozinhos: falta ligar o Postiz (assinatura, contas das redes e chave da API)."
                        + (f" Tens {len(reels_aprov)} reel(s) aprovado(s) à espera disso." if reels_aprov else "")))
    for i in itens:
        if i["estado"] == "falhou":
            alertas.append(("erro", f"Falhou: {i['titulo'][:70]} ({i['canais']})."))
        if i["estado"] in ("por_aprovar", "alteracao") and i["quando"] and i["quando"] < agora:
            alertas.append(("", f"Ficou por aprovar e a data já passou: {i['titulo'][:70]} ({_lx(i['quando'])}). Edita a data ou rejeita."))
    agendados = [i for i in itens if i["estado"] == "aprovado" and i["quando"] and i["quando"] >= agora]
    vazios = [d for d in range(1, 8) if not any(i["quando"].astimezone(LX).date() == (agora + timedelta(days=d)).astimezone(LX).date()
                                                 for i in itens if i["quando"] and i["estado"] in ("aprovado", "por_aprovar"))]
    if len(vazios) >= 4:
        alertas.append(("", f"Nos próximos 7 dias há {len(vazios)} dias sem nada nas redes. O ideal são 3 publicações por semana."))
    if desconhecido:
        alertas.append(("erro", desconhecido))
    try:
        mails = _mailings()
    except Exception:
        mails = []
    m30 = [m for m in mails if m.get("state") == "done" and _utc(m.get("sent_date")) and _utc(m.get("sent_date")) >= agora - timedelta(days=60)]
    env, abe, cli, resp = (sum(int(m.get(k) or 0) for m in m30) for k in ("sent", "opened", "clicked", "replied"))
    kpis = "".join(f"<a href='{E(c['link'] or '#')}' target=_blank rel=noopener><b>{c['seguidores']:,}</b><span>seguidores {E(c['rede'])}</span></a>".replace(",", ".")
                   for c in contas)
    kpis += (f"<a href='{R_APROVAR}'><b>{len(pend)}</b><span>à tua espera</span></a>"
             f"<a href='{R_CAL}'><b>{len(agendados)}</b><span>aprovados e agendados</span></a>"
             f"<a href='{R_RES}'><b>{len(feitos30)}</b><span>publicados/enviados (30 dias)</span></a>"
             f"<a href='{R_EMAILS}'><b>{env}</b><span>emails enviados (60 dias) · {abe} abertos · {cli} cliques · {resp} respostas no Odoo</span></a>")
    al = "".join(f"<div class='mk-al {c}'>{'⚠️' if c == 'erro' else '👉'} {E(t)}</div>" for c, t in alertas) or "<div class='mk-al ok'>✓ Tudo em ordem.</div>"
    ag = "".join(f"<a class='{EST[i['estado']][1]}' href='{R_APROVAR}#{E(i['chave'])}'>{ICONE[i['tipo']]} <b>{E(DIAS[i['quando'].astimezone(LX).weekday()] + i['quando'].astimezone(LX).strftime(' %d/%m %H:%M'))}</b> · "
                 f"{E(i['titulo'][:80])} <span class=m>({E(EST[i['estado']][0])} · {E(i['canais'])})</span></a>" for i in prox7)
    estado_pub = (f"✓ ligado ({pub['motor']})" if pub["ligado"] else "✕ falta ligar o Postiz") + (f" · última verificação {_lx(pub['ultima'])}" if pub["ultima"] else "")
    return (f"<style>{CSS}</style><p class=sub>O painel do marketing: o que está à tua espera, o que vai sair e como está a correr. "
            "O trabalho faz-se no Odoo, no servidor e nas redes; aqui vês e decides.</p>"
            f"<div class=mk-kpis>{kpis}</div><h2>Alertas</h2>{al}"
            f"<h2>Próximos 7 dias</h2><div class=mk-ag>{ag or '<p class=m>Nada marcado.</p>'}</div>"
            f"<p class=m>Publicador de reels (Facebook/Instagram): {E(estado_pub)}.</p>")


def _google_ads() -> tuple[list[dict], str]:
    try:
        from grafos.ferramentas_mcp import ClienteMCP
        r = ClienteMCP(os.getenv("GOOGLE_MCP_URL", "http://127.0.0.1:8002/mcp")).chamar("google_ads_list_campaigns")
        return list((r or {}).get("campaigns") or []), ""
    except Exception as ex:  # noqa: BLE001
        return [], f"Não consegui ler o Google Ads ({type(ex).__name__}): estado DESCONHECIDO."


def _bloco_google() -> str:
    camps, aviso = _google_ads()
    est = {"ENABLED": "ativa", "PAUSED": "em pausa", "REMOVED": "removida"}
    linhas = "".join(f"<tr><td>{E(c.get('name') or '')}</td><td>{E(est.get(c.get('status'), c.get('status') or ''))}</td>"
                     f"<td>{E(str(c.get('channel') or '').replace('_', ' ').lower())}</td><td class=n>{float(c.get('budget_daily') or 0):.2f} €</td>"
                     f"<td class=n>{int(c.get('impressions') or 0):,}</td><td class=n>{int(c.get('clicks') or 0):,}</td>"
                     f"<td class=n>{float(c.get('cost') or 0):.2f} €</td><td class=n>{float(c.get('conversions') or 0):.0f}</td></tr>".replace(",", ".")
                     for c in camps)
    ativas = sum(1 for c in camps if c.get("status") == "ENABLED")
    return ("<h2>Google Ads</h2>" + (f"<p class=aviso>{E(aviso)}</p>" if aviso else "")
            + f"<p class=m>{ativas} campanha(s) ativa(s). As conversões antigas incluem ações que não são vendas (ex.: instalações da app); "
              "têm de ser limpas antes de voltar a investir.</p>"
            + ("<div style='overflow-x:auto'><table class=mk-tab><tr><th>Campanha</th><th>Estado</th><th>Tipo</th><th>Orçamento/dia</th>"
               f"<th>Impressões</th><th>Cliques</th><th>Custo</th><th>Conversões</th></tr>{linhas}</table></div>" if linhas else "")
            + "<h2>Site: Search Console e Google Analytics</h2><p class=m>Por ligar: falta a tua autorização Google (só leitura) "
              "para o AIOS ver as pesquisas que trazem pessoas ao site, as visitas e os pedidos vindos do site.</p>")


def pagina_resultados(con) -> str:
    od = _odoo()
    lives = _lista(od.chamar("odoo_search_read", model="social.live.post", domain=[["state", "in", ["posted", "failed"]]], limit=200, order="id desc",
                             fields=["id", "post_id", "account_id", "state", "engagement", "live_post_link", "failure_reason", "create_date", "media_type"]))
    pids = sorted({int(l["post_id"][0]) for l in lives if isinstance(l.get("post_id"), list)})
    posts = {int(p["id"]): p for p in _lista(od.chamar("odoo_read", model="social.post", ids=pids,
                                                         fields=["id", "message", "published_date", "click_count", "leads_opportunities_count"]))} if pids else {}
    contas = {}
    try:
        contas = {c["id"]: c["rede"] for c in _contas()}
    except Exception:
        pass
    por_rede: dict[str, list] = {}
    linhas = []
    for l in lives:
        rede = contas.get(_m2o(l.get("account_id")) and l["account_id"][0], "") or REDES.get(str(l.get("media_type") or ""), str(l.get("media_type") or ""))
        p = posts.get(l["post_id"][0] if isinstance(l.get("post_id"), list) else 0, {})
        por_rede.setdefault(rede, []).append(l)
        quando = _utc(p.get("published_date") or l.get("create_date"))
        estado = "✓" if l.get("state") == "posted" else "⚠️ " + E((l.get("failure_reason") or "falhou")[:120])
        link = f"<a href='{E(l['live_post_link'])}' target=_blank rel=noopener>abrir</a>" if l.get("live_post_link") else ""
        linhas.append(f"<tr><td>{E(_lx(quando))}</td><td>{E(rede)}</td><td>{E(((p.get('message') or '').splitlines() or [''])[0][:80])}</td>"
                      f"<td class=n>{int(l.get('engagement') or 0)}</td><td class=n>{int(p.get('click_count') or 0)}</td>"
                      f"<td class=n>{int(p.get('leads_opportunities_count') or 0)}</td><td>{estado} {link}</td></tr>")
    resumo = "".join(f"<div><b>{len(v)}</b><span>{E(k)}: publicações · {sum(int(x.get('engagement') or 0) for x in v)} interações</span></div>"
                     for k, v in sorted(por_rede.items()))
    reels = [i for i in _reels() if i["estado"] in ("publicado", "falhou")]
    rl = "".join(f"<tr><td>{E(_lx(i['quando']))}</td><td>{E(i['canais'])}</td><td>🎬 {E(i['titulo'][:80])}</td><td class=n>—</td><td class=n>—</td>"
                 f"<td class=n>—</td><td>{'✓' if i['estado'] == 'publicado' else '⚠️ ' + E(i.get('erro') or 'falhou')}</td></tr>" for i in reels)
    google = _bloco_google()
    return (f"<style>{CSS}</style><p class=sub>Tudo o que já saiu nas redes, com as interações (gostos, comentários, partilhas) e os cliques "
            "nos links. Os números vêm do Odoo, que os atualiza sozinho.</p>"
            + (f"<div class=mk-kpis>{resumo}</div>" if resumo else "")
            + ("<div style='overflow-x:auto'><table class=mk-tab><tr><th>Quando</th><th>Rede</th><th>Publicação</th><th>Interações</th>"
               f"<th>Cliques</th><th>Contactos</th><th></th></tr>{''.join(linhas)}{rl}</table></div>" if (linhas or rl)
               else "<p class=vazio>Ainda não saiu nenhuma publicação pelo Odoo. Assim que aprovares as que estão à espera, os resultados aparecem aqui.</p>")
            + google)


def pagina_emails(con) -> str:
    od = _odoo()
    mails = _mailings()
    listas = _lista(od.chamar("odoo_search_read", model="mailing.list", domain=[], limit=50, fields=["id", "name", "contact_count", "is_public"]))
    nomes_l = {int(l["id"]): l.get("name") or "" for l in listas}
    tam_l = {int(l["id"]): int(l.get("contact_count") or 0) for l in listas}
    pct = lambda v: f"{float(v or 0):.0f}%"
    linhas = []
    for m in mails:
        st = {"draft": "rascunho", "in_queue": "agendada", "sending": "a enviar", "done": "enviada"}.get(m.get("state"), m.get("state"))
        quando = _utc(m.get("sent_date") if m.get("state") == "done" else m.get("schedule_date"))
        ls = ", ".join(nomes_l.get(int(x), str(x)) for x in (m.get("contact_list_ids") or []))
        if m.get("state") == "done":
            nums = (f"<td class=n>{m.get('sent') or 0}</td><td class=n>{m.get('delivered') or 0}</td><td class=n>{m.get('opened') or 0} ({pct(m.get('opened_ratio'))})</td>"
                    f"<td class=n>{m.get('clicked') or 0}</td><td class=n>{m.get('replied') or 0}</td><td class=n>{m.get('bounced') or 0}</td>")
        else:
            alvo = m.get("expected") or sum(tam_l.get(int(x), 0) for x in (m.get("contact_list_ids") or []))
            nums = f"<td class=n>~{alvo} contactos nas listas</td><td></td><td></td><td></td><td></td><td></td>"
        linhas.append(f"<tr><td>{E(_lx(quando))}</td><td><a href='/marketing/media/email/{int(m['id'])}' target=_blank>{E(m.get('subject') or '')}</a>"
                      f"<div class=m>{E(ls)}</div></td><td>{E(st)}</td>{nums}</tr>")
    tl = "".join(f"<tr><td>{E(l.get('name') or '')}</td><td class=n>{int(l.get('contact_count') or 0)}</td></tr>" for l in listas)
    return (f"<style>{CSS}</style><p class=sub>Campanhas de email do Odoo (saem de ai@rodmarle.com, as respostas chegam a geral@). "
            "Atenção: as respostas que chegam à caixa geral@ não contam aqui; o Claude lê-as e traz os contactos à parte.</p>"
            "<div style='overflow-x:auto'><table class=mk-tab><tr><th>Quando</th><th>Campanha</th><th>Estado</th><th>Enviados</th><th>Entregues</th>"
            f"<th>Abertos</th><th>Cliques</th><th>Respostas</th><th>Devolvidos</th></tr>{''.join(linhas)}</table></div>"
            f"<h2>Listas de contactos</h2><table class=mk-tab><tr><th>Lista</th><th>Contactos</th></tr>{tl}</table>")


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

    for rota, titulo, fn in ((R_GERAL, T_GERAL, pagina_geral), (R_RES, T_RES, pagina_resultados), (R_EMAILS, T_EMAILS, pagina_emails)):
        def _vista(req: Request, _t=titulo, _f=fn):
            if not sessao_ok(req):
                return RedirectResponse("/login", status_code=303)
            try:
                corpo = _f(rt.repo.con)
            except Exception as exc:  # noqa: BLE001
                corpo = _erro(exc)
            return moldura(_t, corpo)
        app.add_api_route(rota, _vista, methods=["GET"], response_class=HTMLResponse)

    @app.post(R_EDITAR)
    async def mk_editar(req: Request):
        if not sessao_ok(req):
            return RedirectResponse("/login", status_code=303)
        f = {k: str(v) for k, v in (await req.form()).items()}
        chave = f.get("chave", "")[:140]
        try:
            msg, recusado = editar(rt.repo.con, chave, f.get("hash", "")[:40], f.get("texto", "")[:5000], f.get("quando", "")[:20]), None
        except ValueError as exc:
            msg, recusado = f"Não guardado: {exc}", str(exc)
        except Exception as exc:  # noqa: BLE001
            msg, recusado = f"Não guardado: {type(exc).__name__}: {str(exc)[:160]}", type(exc).__name__
        try:
            rt.repo.auditar(None, "controlcenter", {"evento": "marketing_editar", "chave": chave, "recusado": recusado}, ator=aprovador)
        except Exception:
            pass
        return RedirectResponse(R_APROVAR + "?aviso=" + urllib.parse.quote(msg[:280]) + "#" + urllib.parse.quote(chave), status_code=303)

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
            novos = [(R_GERAL, T_GERAL), (R_APROVAR, T_APROVAR), (R_CAL, T_CAL), (R_RES, T_RES), (R_EMAILS, T_EMAILS)]
            rotas = {r for r, _ in novos}
            dp.DEPARTAMENTOS[k] = (nome, novos + [t for t in tabs if t[0] not in rotas])
            for r, t in novos:
                dp.PAGINAS.setdefault(t, (k, r))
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
