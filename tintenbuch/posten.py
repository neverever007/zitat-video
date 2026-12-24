"""Ein geprüftes Tintenbuch-Video veröffentlichen (läuft nur in GitHub Actions, tintenbuch.yml).
TikTok @zitatdestages.animation über Buffer, YouTube-Short auf @zitatdestages-app, Webseite (R2) nur wenn CLOUDFLARE_API_TOKEN hinterlegt ist.
Der Nutzer hat am 24.12.2026 das automatische Hochladen dieser Reihe ohne Einzelfreigabe gewünscht.
app_kanal.json und deren Merkliste bleiben unberührt. Merker je Video im Bucket tintenbuch: Jeder Kanal wird VOR dem Posten vermerkt, damit nie doppelt gepostet wird."""
import datetime as dt, json, os, re, subprocess, sys, unicodedata
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import make_video as mv
O = Path(sys.argv[1]).resolve(); ZEIT = sys.argv[2] if len(sys.argv) > 2 else ""; V = O / "fertig.mp4"; BUCKET, KANAL = "tintenbuch", "zitatdestages.animation"
M = json.load(open(O / "video.json", encoding="utf8")); P = json.load(open(O / "pruefung.json", encoding="utf8")); T = M["titel"]
if not P["bestanden"]: sys.exit("Endkontrolle nicht bestanden")
if P["video"] != [V.stat().st_size, V.stat().st_mtime_ns]: sys.exit("Video nach der Endkontrolle geändert")
due = dt.datetime.fromisoformat(ZEIT).astimezone(dt.timezone.utc) if ZEIT else None
if due and due < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10): due = None
SB = f"{mv.sb_url()}/storage/v1"; mb = V.stat().st_size / 1e6
if mb > 50: sys.exit(f"Video zu groß für den Zwischenspeicher: {mb:.0f} MB")
if not requests.get(f"{SB}/bucket/{BUCKET}", headers=mv.sb_headers(), timeout=30).ok:
    mv.check(requests.post(f"{SB}/bucket", headers=mv.sb_headers(), json={"id": BUCKET, "name": BUCKET, "public": True, "file_size_limit": 52428800, "allowed_mime_types": ["video/mp4", "application/json"]}, timeout=30), "Bucket anlegen")
def lege(name, daten, typ): mv.check(requests.post(f"{SB}/object/{BUCKET}/{name}", headers=mv.sb_headers({"Content-Type": typ, "x-upsert": "true", "Cache-Control": "max-age=300"}), data=daten, timeout=300), f"Hochladen von {name}")
r = requests.get(f"{SB}/object/{BUCKET}/{O.name}.json", headers=mv.sb_headers(), timeout=30)
if not r.ok and r.status_code not in (400, 404): sys.exit(f"Merker nicht lesbar ({r.status_code}), Abbruch, damit nichts doppelt gepostet wird")
done = r.json() if r.ok else {}
def merke(k, v): done[k] = v; lege(f"{O.name}.json", json.dumps(done, ensure_ascii=False).encode(), "application/json"); json.dump(done, open(O / "veroeffentlicht.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
fehler = []
def versuche(k, f):
    if k in done: print(f"{k}: schon erledigt ({done[k]})"); return
    try:
        merke(k, "begonnen"); e = f(); merke(k, e); print(f"✓ {k}: {e}")
    except Exception as x:
        merke(k, f"Fehler, vor einem neuen Versuch prüfen: {str(x)[:200]}"); fehler.append(k); print(f"✗ {k}: {str(x)[:400]}")
def tiktok():
    ch = [c for c in mv.buffer_channels() if c["service"] == "tiktok" and not c.get("isDisconnected") and KANAL in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@"))]
    if not ch: raise RuntimeError(f"{KANAL} ist bei Buffer nicht verbunden")
    lege(f"{O.name}.mp4", V.read_bytes(), "video/mp4"); mv.THUMB_MS = int(M["bild_sekunde"] * 1000)
    p = mv.create_post(ch[0], M["tiktok"], f"{SB}/object/public/{BUCKET}/{O.name}.mp4", "scheduled" if due else "now", due or dt.datetime.now(dt.timezone.utc), {}); return {"buffer": p["id"], "zeit": p.get("dueAt")}
def youtube():
    from googleapiclient.http import MediaFileUpload
    from youtube_app import client
    from youtube_upload import snippet
    yt, _ = client(); st = {"selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, **({"privacyStatus": "private", "publishAt": due.strftime("%Y-%m-%dT%H:%M:%SZ")} if due else {"privacyStatus": "public"})}
    q = yt.videos().insert(part="snippet,status", notifySubscribers=True, body={"snippet": snippet(M["youtube"]), "status": st}, media_body=MediaFileUpload(str(V), mimetype="video/mp4", chunksize=16 << 20, resumable=True)); a = None
    while a is None: _, a = q.next_chunk(num_retries=5)
    return {"youtube": f"https://youtube.com/shorts/{a['id']}", "zeit": st.get("publishAt")}
def webseite():
    if due and due > dt.datetime.now(dt.timezone.utc): print("Hinweis: Webseite zeigt das Video sofort, nicht erst zur geplanten Zeit")
    q = O / "quellen.json"; json.dump({"titel": "Quellen", "eintraege": [], "infos": [{"symbol": "📜", "titel": "Belege", "text": "; ".join(M["quellen"])}, {"symbol": "🖼️", "titel": "Bilder", "text": "Mit KI erstellt (programmierte Animation, Claude)"}, {"symbol": "🎵", "titel": "Musik", "text": "Mit KI erstellt (Klangsynthese, Claude)"}, {"symbol": "🎙️", "titel": "Stimme", "text": "KI-Sprachausgabe (ElevenLabs)"}], "autoren": M["autoren"]}, open(q, "w", encoding="utf8"), ensure_ascii=False)
    import imageio_ffmpeg; b = O / "bild.jpg"; subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-ss", str(M["bild_sekunde"]), "-i", str(V), "-frames:v", "1", "-q:v", "3", str(b)], check=True)
    for d, k, t in ((q, f"quellen/{T}.json", "application/json; charset=utf-8"), (b, f"vorschau/{T}.jpg", "image/jpeg"), (V, f"videos/animation/{T}.mp4", "video/mp4")): subprocess.run(["npx", "--yes", "wrangler@4", "r2", "object", "put", f"wortdestages-media/{k}", "--file", str(d), "--content-type", t, "--cache-control", "public, max-age=86400", "--remote"], check=True, capture_output=True)
    return "online"
print(f"{T}: {mb:.0f} MB, " + (f"geplant für {due}" if due else "sofort")); versuche("tiktok", tiktok); versuche("youtube", youtube)
if os.environ.get("CLOUDFLARE_API_TOKEN", "").strip(): versuche("webseite", webseite)
else: print("Webseite übersprungen: Zugang CLOUDFLARE_API_TOKEN fehlt")
# eigene Zwischenspeicher-Videos nach 14 Tagen entfernen, Merker bleiben
r = requests.post(f"{SB}/object/list/{BUCKET}", headers=mv.sb_headers(), json={"prefix": "", "limit": 1000}, timeout=30)
alt = [o["name"] for o in (r.json() if r.ok else []) if o["name"].endswith(".mp4") and dt.datetime.fromisoformat(o["created_at"].replace("Z", "+00:00")) < dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14)]
if alt: requests.delete(f"{SB}/object/{BUCKET}", headers=mv.sb_headers(), json={"prefixes": alt}, timeout=30)
sys.exit(1 if fehler else 0)
