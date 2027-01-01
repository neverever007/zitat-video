"""Animationsvideos zusätzlich auf Facebook, Threads und X (Kanäle von „Zitat des Tages“, über Buffer). Wunsch des Nutzers vom 02.01.2027.
Neue Folgen schickt posten.py selbst. Von Hand für eine schon erschienene Folge: python tintenbuch/netze.py <ordner>
(Video aus dem Zwischenspeicher, liegt dort 14 Tage). Der Merker im Bucket tintenbuch verhindert doppelte Beiträge.
Facebook: bis 90 Sekunden als Reel, sonst als normales Video. X: höchstens 140 Sekunden, längere Filme laufen dort etwas schneller (Tonhöhe bleibt).
Eigene Texte sind in video.json unter "facebook", "threads" und "x" möglich, sonst werden sie aus "tiktok" gebildet."""
import datetime as dt, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import make_video as mv
BUCKET = "tintenbuch"; HIER = Path(__file__).resolve().parent
NETZE = {"facebook": "facebook", "threads": "threads", "x": "twitter"}      # Merker -> Dienst bei Buffer
X_MAX, X_ZIEL, X_TEMPO = 139.5, 138.5, 1.25


def kanal(dienst):
    konto3 = (os.environ.get("BUFFER_API_KEY_3") or "").strip()      # Konto 3 trägt nur die TikTok-Kanäle
    c = [c for c in mv.buffer_channels() if c["service"] == dienst and not c.get("isDisconnected") and c["_key"] != konto3]
    if len(c) != 1: raise RuntimeError(f"Kanal für {dienst} nicht eindeutig: {[x.get('name') for x in c]}")
    return c[0]


def text(netz, M):
    """Höchstens 3 (Facebook), 1 (Threads) bzw. 2 (X) Hashtags; Threads 500, X 280 Zeichen. Der KI-Hinweis bleibt immer stehen."""
    if M.get(netz): return M[netz]
    tags = re.findall(r"#\w+", M["tiktok"]); t = re.sub(r"\s*#\w+", "", M["tiktok"]).strip()
    n, grenze = {"facebook": (3, 5000), "threads": (1, 490), "x": (2, 275)}[netz]
    ki = "Mit KI erstellt."; t = t.replace(ki, "").strip(); ende = f"\n\n{ki} {' '.join(tags[:n])}".rstrip()
    passt = lambda s: mv.x_length(s + ende) <= grenze
    if not passt(t):
        saetze = re.split(r"(?<=[.!?“])\s+(?=[A-ZÄÖÜ„])", t); k = saetze[0]
        for s in saetze[1:]:
            if not passt(f"{k} {s}"): break
            k = f"{k} {s}"
        while not passt(k): k = k.rstrip("…").rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
        t = k
    return t + ende


def laenge(video):
    import cv2
    c = cv2.VideoCapture(str(video)); s = c.get(cv2.CAP_PROP_FRAME_COUNT) / (c.get(cv2.CAP_PROP_FPS) or 30); c.release()
    if s <= 0: raise RuntimeError("Videolänge nicht lesbar")
    return s


def x_fassung(video, ziel):
    """Kopie für X, auf unter 140 Sekunden gebracht; kurze Filme bleiben, wie sie sind"""
    s = laenge(video)
    if s <= X_MAX: return Path(video)
    f = s / X_ZIEL
    if f > X_TEMPO: raise RuntimeError(f"Film ist mit {s:.0f} Sekunden zu lang für X")
    import imageio_ffmpeg
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-i", str(video), "-filter_complex", f"[0:v]setpts=PTS/{f:.6f},fps=30[v];[0:a]atempo={f:.6f}[a]", "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "2400k", "-bufsize", "4800k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(ziel)], check=True)
    n = laenge(ziel); mb = Path(ziel).stat().st_size / 1e6; print(f"  Fassung für X: {s:.1f} → {n:.1f} Sekunden, {mb:.0f} MB")
    if n > X_MAX or mb > 50: raise RuntimeError(f"Fassung für X unbrauchbar ({n:.1f} Sekunden, {mb:.0f} MB)")
    return Path(ziel)


def senden(netz, name, M, video, due=None):
    """Das schon hochgeladene Video <name>.mp4 einplanen (X: eigene Fassung <name>-x.mp4); ohne due sofort"""
    c = kanal(NETZE[netz]); datei = f"{name}.mp4"
    if netz == "x":
        with tempfile.TemporaryDirectory() as tmp:
            v = x_fassung(video, Path(tmp) / "x.mp4")
            if v != Path(video):
                datei = f"{name}-x.mp4"
                mv.check(requests.post(f"{mv.sb_url()}/storage/v1/object/{BUCKET}/{datei}", headers=mv.sb_headers({"Content-Type": "video/mp4", "x-upsert": "true", "Cache-Control": "max-age=300"}), data=v.read_bytes(), timeout=300), f"Hochladen von {datei}")
    alt = mv.TEXT_ONLY, mv.metadata_for, mv.THUMB_MS
    mv.TEXT_ONLY = (); mv.THUMB_MS = int(M["bild_sekunde"] * 1000)      # nur das Tageszitat geht auf X und Threads als reiner Text
    if netz == "facebook": art = "reel" if laenge(video) <= 90 else "post"; mv.metadata_for = lambda s, q: {"facebook": {"type": art}}
    try: p = mv.create_post(c, text(netz, M), f"{mv.sb_url()}/storage/v1/object/public/{BUCKET}/{datei}", "scheduled" if due else "now", due or dt.datetime.now(dt.timezone.utc), {})
    finally: mv.TEXT_ONLY, mv.metadata_for, mv.THUMB_MS = alt
    return {"buffer": p["id"], "kanal": c.get("name"), "zeit": p.get("dueAt") or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}


def stand(netz, post):
    """Nachsehen, was aus dem Beitrag geworden ist: (Status, Link oder Fehlertext)"""
    p = mv.gql(kanal(NETZE[netz])["_key"], mv.POST_STATUS, {"id": post})["post"]
    return p["status"], (p.get("error") or {}).get("message") or p.get("externalLink")


def pruefen(done, warten=0):
    """Status der drei Beiträge ausgeben; gibt die Netze zurück, die Buffer als gescheitert meldet"""
    offen = {n: done[n]["buffer"] for n in NETZE if isinstance(done.get(n), dict) and done[n].get("buffer")}; ende = time.time() + warten; schlecht = {}
    while offen:
        for n, i in list(offen.items()):
            try: s, was = stand(n, i)
            except Exception as x: s, was = "unbekannt", str(x)[:200]
            if s == "sent": print(f"✓ {n} ist online: {was}"); del offen[n]
            elif s == "error": print(f"✗ {n}: {was}"); schlecht[n] = was; del offen[n]
            elif time.time() >= ende: print(f"… {n}: {s}"); del offen[n]
        if offen: time.sleep(20)
    return schlecht


if __name__ == "__main__":
    n = Path(sys.argv[1]).name; M = json.load(open(HIER / n / "video.json", encoding="utf8")); SB = f"{mv.sb_url()}/storage/v1/object"
    r = requests.get(f"{SB}/{BUCKET}/{n}.json", headers=mv.sb_headers(), timeout=30)
    if not r.ok: sys.exit(f"Merker nicht lesbar ({r.status_code}), Abbruch, damit nichts doppelt gepostet wird")
    d = r.json(); q = requests.get(f"{SB}/public/{BUCKET}/{n}.mp4", timeout=300)
    if not q.ok: sys.exit("Video liegt nicht mehr im Zwischenspeicher")
    def merke(k, v): d[k] = v; mv.check(requests.post(f"{SB}/{BUCKET}/{n}.json", headers=mv.sb_headers({"Content-Type": "application/json", "x-upsert": "true"}), data=json.dumps(d, ensure_ascii=False).encode(), timeout=60), "Merker")
    fehler = []; neu = {}
    with tempfile.TemporaryDirectory() as tmp:
        v = Path(tmp) / "film.mp4"; v.write_bytes(q.content)
        for k in NETZE:
            if k in d: print(f"{k}: schon erledigt ({d[k]})"); continue
            merke(k, "begonnen")
            try: e = senden(k, n, M, v); merke(k, e); neu[k] = e; print(f"✓ {k}: {e}")
            except Exception as x: merke(k, f"Fehler, vor einem neuen Versuch prüfen: {str(x)[:200]}"); fehler.append(k); print(f"✗ {k}: {str(x)[:400]}")
    for k, was in pruefen(neu, 420).items(): merke(k, f"Fehler, vor einem neuen Versuch prüfen: {str(was)[:200]}"); fehler.append(k)
    sys.exit(1 if fehler else 0)
