#!/usr/bin/env python3
"""RODMARLE social publisher: publica Reels no Instagram e na Página do Facebook
pela API oficial da Meta (Graph API). Sem custos, sem dependências (só stdlib).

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
    cfg.update({k: v for k, v in os.environ.items() if k.startswith("META_")})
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
