#!/usr/bin/env python3
"""RODMARLE social publisher: publica Reels/vídeos aprovados no AIOS.

Dois motores (sem dependências, só stdlib):
  - Postiz Cloud (preferido, decisão de 13/12/2026): se POSTIZ_API_KEY estiver no .env, cada job aprovado é enviado
    UMA vez ao Postiz, agendado para publish_at (ou "now" se a hora já passou). O Postiz publica no Facebook,
    Instagram, LinkedIn e YouTube. Depois da hora, o job passa para done/.
  - Meta Graph API direta (alternativa): META_PAGE_TOKEN, META_PAGE_ID, META_IG_USER_ID.

Fila: QUEUE_DIR/*.json, um ficheiro por publicação:
{
  "id": "reel-estacas-001",
  "approved": true,                      # só publica com aprovação do Rodrigo
  "publish_at": "2026-12-15T18:00:00Z",  # UTC
  "targets": ["instagram", "facebook"],
  "video_url": "https://.../reel.mp4",   # ou "video_path": "/opt/.../x.mp4"
  "caption": "texto comum",
  "caption_instagram": "opcional",
  "caption_facebook": "opcional"
}
Uso: publisher.py run | check | dry-run
"""
import json, os, sys, time, glob, shutil, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone

BASE = os.environ.get("PUB_BASE", "/opt/rodmarle/social-publisher")
QUEUE, DONE, FAILED, MEDIA = (os.path.join(BASE, d) for d in ("queue", "done", "failed", "media"))
API = os.environ.get("META_API_VERSION", "v26.0")
G = "https://graph.facebook.com/" + API
R = "https://rupload.facebook.com"
LOG = os.path.join(BASE, "publisher.log")


def env():
    cfg = {}
    p = os.path.join(BASE, ".env")
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip()
    cfg.update({k: v for k, v in os.environ.items() if k.startswith(("META_", "POSTIZ_"))})
    return cfg


def log(msg):
    line = "%s %s" % (datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), msg)
    print(line)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def http(method, url, params=None, headers=None, data=None, timeout=300):
    headers = dict(headers or {})
    if params:
        enc = urllib.parse.urlencode(params)
        if method == "GET":
            url += ("&" if "?" in url else "?") + enc
        elif data is None:
            data = enc.encode()
            headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError("HTTP %s %s: %s" % (e.code, url.split("?")[0], body[:500]))


def local_video(job):
    if job.get("video_path"):
        return job["video_path"]
    os.makedirs(MEDIA, exist_ok=True)
    dst = os.path.join(MEDIA, job["id"] + ".mp4")
    if not os.path.exists(dst):
        req = urllib.request.Request(job["video_url"], headers={"User-Agent": "rodmarle-publisher"})
        with urllib.request.urlopen(req, timeout=300) as r, open(dst + ".part", "wb") as f:
            shutil.copyfileobj(r, f)
        os.replace(dst + ".part", dst)
    return dst


def publish_instagram(cfg, job, path):
    tok, ig = cfg["META_PAGE_TOKEN"], cfg["META_IG_USER_ID"]
    cap = job.get("caption_instagram") or job.get("caption", "")
    c = http("POST", "%s/%s/media" % (G, ig), {"media_type": "REELS", "upload_type": "resumable",
                                              "caption": cap, "share_to_feed": "true", "access_token": tok})
    cid = c["id"]
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        http("POST", "%s/ig-api-upload/%s/%s" % (R, API, cid), data=f.read(),
             headers={"Authorization": "OAuth " + tok, "offset": "0", "file_size": str(size),
                      "Content-Type": "application/octet-stream"})
    for _ in range(60):  # até 10 min
        s = http("GET", "%s/%s" % (G, cid), {"fields": "status_code,status", "access_token": tok})
        if s.get("status_code") == "FINISHED":
            break
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError("Instagram recusou o vídeo: %s" % s)
        time.sleep(10)
    else:
        raise RuntimeError("Instagram não terminou o processamento em 10 min")
    p = http("POST", "%s/%s/media_publish" % (G, ig), {"creation_id": cid, "access_token": tok})
    return p.get("id")


def publish_facebook(cfg, job, path):
    tok, page = cfg["META_PAGE_TOKEN"], cfg["META_PAGE_ID"]
    cap = job.get("caption_facebook") or job.get("caption", "")
    s = http("POST", "%s/%s/video_reels" % (G, page), {"upload_phase": "start", "access_token": tok})
    vid = s["video_id"]
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        http("POST", "%s/video-upload/%s/%s" % (R, API, vid), data=f.read(),
             headers={"Authorization": "OAuth " + tok, "offset": "0", "file_size": str(size),
                      "Content-Type": "application/octet-stream"})
    http("POST", "%s/%s/video_reels" % (G, page), {"upload_phase": "finish", "video_id": vid,
                                                   "video_state": "PUBLISHED", "description": cap,
                                                   "access_token": tok})
    return vid



# --- Postiz -------------------------------------------------------------------------------------------------------------

POSTIZ_TIPOS = {"instagram": ("instagram", "instagram-standalone"), "facebook": ("facebook",),
                "linkedin": ("linkedin-page", "linkedin"), "youtube": ("youtube",)}


def postiz_api(cfg):
    return cfg.get("POSTIZ_API_URL", "https://api.postiz.com/public/v1").rstrip("/")


def postiz(cfg, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    return http(method, postiz_api(cfg) + path, data=data, timeout=180,
                headers={"Authorization": cfg["POSTIZ_API_KEY"], "Content-Type": "application/json", "User-Agent": "rodmarle-publisher"})


def postiz_integracoes(cfg):
    r = postiz(cfg, "GET", "/integrations")
    return r if isinstance(r, list) else r.get("integrations", r.get("data", []))


def postiz_enviar(cfg, job):
    integ = [i for i in postiz_integracoes(cfg) if not i.get("disabled")]
    if not job.get("video_url"):
        raise RuntimeError("o Postiz precisa de video_url público (https)")
    media = postiz(cfg, "POST", "/upload-from-url", {"url": job["video_url"]})
    img = [{"id": media["id"], "path": media["path"]}]
    posts, falta = [], []
    for t in job.get("targets", []):
        alvo = next((i for i in integ if i.get("identifier") in POSTIZ_TIPOS.get(t, (t,))), None)
        if not alvo:
            falta.append(t)
            continue
        cap = job.get("caption_" + t) or job.get("caption", "")
        if t == "instagram":
            st = {"__type": alvo["identifier"], "post_type": "post", "is_trial_reel": False, "collaborators": []}
        elif t == "facebook":
            st = {"__type": "facebook", "post_type": "post"}
        elif t == "youtube":
            st = {"__type": "youtube", "title": (job.get("title") or cap.splitlines()[0])[:95], "type": "public"}
        else:
            st = {"__type": alvo["identifier"]}
        posts.append({"integration": {"id": alvo["id"]}, "value": [{"content": cap, "image": img}], "settings": st})
    if not posts:
        raise RuntimeError("nenhuma conta ligada no Postiz para %s" % job.get("targets"))
    quando = datetime.fromisoformat(job["publish_at"].replace("Z", "+00:00"))
    agora = datetime.now(timezone.utc)
    corpo = {"type": "now" if quando <= agora else "schedule", "date": max(quando, agora).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
             "shortLink": False, "tags": [], "posts": posts}
    r = postiz(cfg, "POST", "/posts", corpo)
    return {"sent_at": agora.isoformat(timespec="seconds"), "response": r, "missing_targets": falta}

def due(job):
    t = datetime.fromisoformat(job["publish_at"].replace("Z", "+00:00"))
    return t <= datetime.now(timezone.utc)


def run(dry=False):
    cfg = env()
    for d in (QUEUE, DONE, FAILED):
        os.makedirs(d, exist_ok=True)
    for fp in sorted(glob.glob(os.path.join(QUEUE, "*.json"))):
        job = json.load(open(fp))
        if not job.get("approved"):
            continue
        if cfg.get("POSTIZ_API_KEY"):
            if job.get("postiz"):
                if due(job):
                    shutil.move(fp, os.path.join(DONE, os.path.basename(fp)))
                continue
            if dry:
                log("DRY %s seria enviado ao Postiz para %s" % (job["id"], job.get("targets")))
                continue
            try:
                job["postiz"] = postiz_enviar(cfg, job)
                job.pop("error", None)
                json.dump(job, open(fp, "w"), ensure_ascii=False, indent=2)
                log("OK %s enviado ao Postiz %s" % (job["id"], json.dumps(job["postiz"])[:300]))
            except Exception as e:
                job["error"] = "Postiz: %s" % e
                job["attempts"] = job.get("attempts", 0) + 1
                json.dump(job, open(fp, "w"), ensure_ascii=False, indent=2)
                log("ERRO %s: %s" % (job["id"], e))
                if job["attempts"] >= 3:
                    shutil.move(fp, os.path.join(FAILED, os.path.basename(fp)))
            continue
        if not due(job):
            continue
        if dry:
            log("DRY %s pronto para publicar em %s" % (job["id"], job.get("targets")))
            continue
        res = job.setdefault("result", {})
        try:
            path = local_video(job)
            for t in job.get("targets", []):
                if res.get(t):
                    continue
                res[t] = publish_instagram(cfg, job, path) if t == "instagram" else publish_facebook(cfg, job, path)
                log("OK %s %s -> %s" % (job["id"], t, res[t]))
                json.dump(job, open(fp, "w"), ensure_ascii=False, indent=2)
            job["published_at"] = datetime.now(timezone.utc).isoformat()
            json.dump(job, open(fp, "w"), ensure_ascii=False, indent=2)
            shutil.move(fp, os.path.join(DONE, os.path.basename(fp)))
        except Exception as e:
            job["error"] = str(e)
            job["attempts"] = job.get("attempts", 0) + 1
            json.dump(job, open(fp, "w"), ensure_ascii=False, indent=2)
            log("ERRO %s: %s" % (job["id"], e))
            if job["attempts"] >= 3:
                shutil.move(fp, os.path.join(FAILED, os.path.basename(fp)))


def check():
    cfg = env()
    if cfg.get("POSTIZ_API_KEY"):
        print("Postiz: chave definida")
        for i in postiz_integracoes(cfg):
            print("  conta:", i.get("identifier"), "|", i.get("name"), "| desligada" if i.get("disabled") else "")
    else:
        print("Postiz: POSTIZ_API_KEY EM FALTA")
    for k in ("META_PAGE_TOKEN", "META_PAGE_ID", "META_IG_USER_ID"):
        print(k, "definido" if cfg.get(k) else "EM FALTA")
    if cfg.get("META_PAGE_TOKEN"):
        me = http("GET", "%s/me" % G, {"fields": "id,name", "access_token": cfg["META_PAGE_TOKEN"]})
        print("Token pertence a:", me)
        if cfg.get("META_PAGE_ID"):
            p = http("GET", "%s/%s" % (G, cfg["META_PAGE_ID"]),
                     {"fields": "name,instagram_business_account", "access_token": cfg["META_PAGE_TOKEN"]})
            print("Página:", p)


if __name__ == "__main__":
    import fcntl
    os.makedirs(BASE, exist_ok=True)
    _lock = open(os.path.join(BASE, ".lock"), "w")
    try:
        fcntl.flock(_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit(0)  # outra execução ainda a correr
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    {"run": run, "dry-run": lambda: run(True), "check": check}[cmd]()
