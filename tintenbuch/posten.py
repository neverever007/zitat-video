"""Ein geprüftes Tintenbuch-Video veröffentlichen (läuft nur in GitHub Actions, tintenbuch.yml).
TikTok @zitatdestages.animation und Instagram (Reel, instagram.py) sowie Facebook, Threads und X (netze.py) über Buffer, YouTube-Short auf @zitatdestages-app, Webseite und App über webseite.json (der media-worker holt die Videos selbst ab).
Der Nutzer hat am 24.12.2026 das automatische Hochladen dieser Reihe ohne Einzelfreigabe gewünscht.
app_kanal.json und deren Merkliste bleiben unberührt. Merker je Video im Bucket tintenbuch: Jeder Kanal wird VOR dem Posten vermerkt, damit nie doppelt gepostet wird."""
import datetime as dt, json, os, re, subprocess, sys, unicodedata
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import make_video as mv
O = Path(sys.argv[1]).resolve(); ZEIT = sys.argv[2] if len(sys.argv) > 2 else ""; V = O / "fertig.mp4"; BUCKET, KANAL = "tintenbuch", "zitatdestages.animation"
NUR_NACHHOLEN = O.name == "nachholen"   # python posten.py tintenbuch/nachholen: kein neues Video, nur Liegengebliebenes (YouTube, Webseite, App)
if NUR_NACHHOLEN: O.mkdir(exist_ok=True); M = P = T = None
else: M = json.load(open(O / "video.json", encoding="utf8")); P = json.load(open(O / "pruefung.json", encoding="utf8")); T = M["titel"]
if NUR_NACHHOLEN: pass
elif not P["bestanden"]: sys.exit("Endkontrolle nicht bestanden")
if not NUR_NACHHOLEN and P["video"] != [V.stat().st_size, V.stat().st_mtime_ns]: sys.exit("Video nach der Endkontrolle geändert")
due = dt.datetime.fromisoformat(ZEIT).astimezone(dt.timezone.utc) if ZEIT else None
if due and due < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10): due = None
SB = f"{mv.sb_url()}/storage/v1"; mb = 0 if NUR_NACHHOLEN else V.stat().st_size / 1e6
if mb > 50: sys.exit(f"Video zu groß für den Zwischenspeicher: {mb:.0f} MB")
EIMER = {"id": BUCKET, "name": BUCKET, "public": True, "file_size_limit": 52428800, "allowed_mime_types": ["video/mp4", "application/json", "image/jpeg"]}; b = requests.get(f"{SB}/bucket/{BUCKET}", headers=mv.sb_headers(), timeout=30)
if not b.ok: mv.check(requests.post(f"{SB}/bucket", headers=mv.sb_headers(), json=EIMER, timeout=30), "Bucket anlegen")
elif "image/jpeg" not in (b.json().get("allowed_mime_types") or []): mv.check(requests.put(f"{SB}/bucket/{BUCKET}", headers=mv.sb_headers(), json=EIMER, timeout=30), "Bucket anpassen")
def lege(name, daten, typ): mv.check(requests.post(f"{SB}/object/{BUCKET}/{name}", headers=mv.sb_headers({"Content-Type": typ, "x-upsert": "true", "Cache-Control": "max-age=300"}), data=daten, timeout=300), f"Hochladen von {name}")
r = requests.get(f"{SB}/object/{BUCKET}/{O.name}.json", headers=mv.sb_headers(), timeout=30)
if not r.ok and r.status_code not in (400, 404): sys.exit(f"Merker nicht lesbar ({r.status_code}), Abbruch, damit nichts doppelt gepostet wird")
done = r.json() if r.ok else {}
def merke(k, v): done[k] = v; lege(f"{O.name}.json", json.dumps(done, ensure_ascii=False).encode(), "application/json"); json.dump(done, open(O / "veroeffentlicht.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
fehler = []
def limit(x): return any(k in str(x).lower() for k in ("exceeded the number of videos", "uploadlimitexceeded", "quotaexceeded"))
def wartet(v): return (isinstance(v, dict) and "wartet" in v) or (isinstance(v, str) and v.startswith("Fehler") and limit(v))   # abgelehnt, also sicher nicht online
def versuche(k, f):
    if k in done and not wartet(done[k]): print(f"{k}: schon erledigt ({done[k]})"); return
    try:
        merke(k, "begonnen"); e = f(); merke(k, e); print(f"✓ {k}: {e}")
    except Exception as x:
        if k == "youtube" and limit(x): merke(k, {"wartet": "YouTube-Tageslimit", "zeit": due.isoformat() if due else None}); print("… youtube: Tageslimit erreicht, wird beim nächsten Lauf nachgeholt"); return
        merke(k, f"Fehler, vor einem neuen Versuch prüfen: {str(x)[:200]}"); fehler.append(k); print(f"✗ {k}: {str(x)[:400]}")
def tiktok():
    ch = [c for c in mv.buffer_channels() if c["service"] == "tiktok" and not c.get("isDisconnected") and KANAL in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@"))]
    if not ch: raise RuntimeError(f"{KANAL} ist bei Buffer nicht verbunden")
    lege(f"{O.name}.mp4", V.read_bytes(), "video/mp4"); mv.THUMB_MS = int(M["bild_sekunde"] * 1000)
    p = mv.create_post(ch[0], M["tiktok"], f"{SB}/object/public/{BUCKET}/{O.name}.mp4", "scheduled" if due else "now", due or dt.datetime.now(dt.timezone.utc), {}); return {"buffer": p["id"], "zeit": p.get("dueAt") or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
def youtube(M=M, V=V, due=due):
    from googleapiclient.http import MediaFileUpload
    from youtube_app import client
    from youtube_upload import snippet
    from yt_bild import schlusshinweis
    V = schlusshinweis(V, O / "youtube.mp4")   # nur die YouTube-Kopie zeigt „Link im Kanalprofil“
    yt, _ = client(); st = {"selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, **({"privacyStatus": "private", "publishAt": due.strftime("%Y-%m-%dT%H:%M:%SZ")} if due else {"privacyStatus": "public"})}
    q = yt.videos().insert(part="snippet,status", notifySubscribers=True, body={"snippet": snippet(M["youtube"], short=True), "status": st}, media_body=MediaFileUpload(str(V), mimetype="video/mp4", chunksize=16 << 20, resumable=True)); a = None
    while a is None: _, a = q.next_chunk(num_retries=5)
    return {"youtube": f"https://youtube.com/shorts/{a['id']}", "zeit": st.get("publishAt")}
def nachholen():
    """Frühere Videos, die nur am YouTube-Tageslimit hingen, nachträglich hochladen (ältestes zuerst, Video aus dem Zwischenspeicher)"""
    namen = [v["ordner"] for v in json.load(open(O.parent / "verlauf.json", encoding="utf8"))]
    for n in namen:
        if n == O.name or not (O.parent / n / "video.json").exists(): continue
        a = requests.get(f"{SB}/object/{BUCKET}/{n}.json", headers=mv.sb_headers(), timeout=30); d = a.json() if a.ok else {}
        if not wartet(d.get("youtube")): continue
        def m(v): d["youtube"] = v; lege(f"{n}.json", json.dumps(d, ensure_ascii=False).encode(), "application/json"); json.dump(d, open(O.parent / n / "veroeffentlicht.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
        q = requests.get(f"{SB}/object/{BUCKET}/{n}.mp4", headers=mv.sb_headers(), timeout=300)
        if not q.ok: print(f"… {n}: Video nicht mehr im Zwischenspeicher, YouTube bleibt offen"); continue
        z = O / "nachholen.mp4"; z.write_bytes(q.content); zeit = d["youtube"].get("zeit") if isinstance(d["youtube"], dict) else None; dz = dt.datetime.fromisoformat(zeit) if zeit else None
        if dz and dz < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10): dz = None
        try: m("begonnen"); e = youtube(json.load(open(O.parent / n / "video.json", encoding="utf8")), z, dz); m(e); print(f"✓ youtube nachgeholt, {n}: {e}")
        except Exception as x:
            if limit(x): m({"wartet": "YouTube-Tageslimit", "zeit": zeit}); print("… nachholen: Tageslimit weiter erreicht"); break
            m(f"Fehler, vor einem neuen Versuch prüfen: {str(x)[:200]}"); fehler.append(f"nachholen {n}"); print(f"✗ nachholen {n}: {str(x)[:300]}")
        finally: z.unlink(missing_ok=True)
def webseite():
    """Webseite und App: Vorschaubild und Quellen ablegen und das Video in webseite.json eintragen. Der Cloudflare-Dienst media-worker holt es sich von dort (alle 10 Minuten, frühestens zur Zeit "ab")."""
    import imageio_ffmpeg
    a = requests.get(f"{SB}/object/{BUCKET}/webseite.json", headers=mv.sb_headers(), timeout=30)
    if not a.ok and a.status_code not in (400, 404): raise RuntimeError(f"webseite.json nicht lesbar ({a.status_code})")
    liste = a.json() if a.ok else []; drin = {x["ordner"] for x in liste}
    for n in [v["ordner"] for v in json.load(open(O.parent / "verlauf.json", encoding="utf8"))]:
        if n in drin or not (O.parent / n / "video.json").exists(): continue
        d = done if n == O.name else (lambda q: q.json() if q.ok else {})(requests.get(f"{SB}/object/{BUCKET}/{n}.json", headers=mv.sb_headers(), timeout=30))
        if not isinstance(d.get("tiktok"), dict): continue   # nur, was auch auf TikTok ist
        q = requests.get(f"{SB}/object/{BUCKET}/{n}.mp4", headers=mv.sb_headers(), timeout=300)
        if not q.ok: print(f"… {n}: Video nicht mehr im Zwischenspeicher"); continue
        m = json.load(open(O.parent / n / "video.json", encoding="utf8")); z, b = O / "webseite.mp4", O / "bild.jpg"; z.write_bytes(q.content)
        try: subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-ss", str(m["bild_sekunde"]), "-i", str(z), "-frames:v", "1", "-q:v", "3", str(b)], check=True); lege(f"{n}.jpg", b.read_bytes(), "image/jpeg")
        finally: z.unlink(missing_ok=True); b.unlink(missing_ok=True)
        i = {"titel": "Quellen", "eintraege": [], "infos": [{"symbol": "📜", "titel": "Belege", "text": "; ".join(m["quellen"])}, {"symbol": "🖼️", "titel": "Bilder", "text": "Mit KI erstellt (programmierte Animation, Claude)"}, {"symbol": "🎵", "titel": "Musik", "text": "Mit KI erstellt (Klangsynthese, Claude)"}, {"symbol": "🎙️", "titel": "Stimme", "text": "KI-Sprachausgabe (ElevenLabs)"}], "autoren": m["autoren"]}
        lege(f"{n}-quellen.json", json.dumps(i, ensure_ascii=False).encode(), "application/json")
        liste.append({"ordner": n, "titel": m["titel"], "ab": d["tiktok"].get("zeit") or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}); lege("webseite.json", json.dumps(liste, ensure_ascii=False).encode(), "application/json"); print(f"✓ Webseite und App: {n} bereitgelegt")
def youtube_bilder(warten=900):
    """Eigenes Vorschaubild (vorschau.py) für jeden Short der Reihe, auch nachträglich (Wunsch des Nutzers vom 28.12.2026). Merker "youtube_bild".
    Erst nach der Verarbeitung setzen, sonst nimmt YouTube ein eigenes Bild. Was nicht klappt, versucht der nächste Lauf noch einmal."""
    import time
    from googleapiclient.http import MediaFileUpload
    from youtube_app import client
    from youtube_upload import snippet
    lies = lambda n: json.load(open(O.parent / n / "video.json", encoding="utf8")); neu = lambda n: lies(n).get("youtube_version", 1)   # in video.json erhöht: Bild, Titel und Beschreibung auf YouTube erneuern
    offen = {}
    for n in [v["ordner"] for v in json.load(open(O.parent / "verlauf.json", encoding="utf8"))]:
        if not (O.parent / n / "video.json").exists(): continue
        d = done if n == O.name else (lambda q: q.json() if q.ok else {})(requests.get(f"{SB}/object/{BUCKET}/{n}.json", headers=mv.sb_headers(), timeout=30))
        if isinstance(d.get("youtube"), dict) and d["youtube"].get("youtube"): offen[n] = d
    if not offen: return
    yt, _ = client(); ende = time.time() + warten; gesetzt = {}; vid = lambda n: offen[n]["youtube"]["youtube"].rsplit("/", 1)[-1]
    while offen:
        da = {v["id"]: v for v in yt.videos().list(part="status,processingDetails,contentDetails", id=",".join([vid(n) for n in offen][:50])).execute()["items"]}
        for n in list(offen):
            v = da.get(vid(n))
            if v is None: print(f"… Vorschaubild {n}: Video nicht auf dem Kanal gefunden"); del offen[n]; continue
            if v["status"]["uploadStatus"] != "processed" or v.get("processingDetails", {}).get("processingStatus") == "processing": continue
            d, b = offen[n], O.parent / n / "vorschau.jpg"
            # YouTube nimmt manches Bild an, ohne es zu übernehmen: erledigt ist es erst, wenn hasCustomThumbnail stimmt
            if v["contentDetails"].get("hasCustomThumbnail") and neu(n) <= d.get("youtube_version", 1):
                if n in gesetzt: print(f"✓ Vorschaubild von YouTube bestätigt: {n}")
                del offen[n]; continue
            if n in gesetzt and time.time() - gesetzt[n][1] < 60: continue
            if gesetzt.get(n, (0,))[0] >= 4: print(f"✗ Vorschaubild {n}: viermal gesetzt, von YouTube nicht übernommen"); del offen[n]; continue
            try:
                if neu(n) > d.get("youtube_version", 1): yt.videos().update(part="snippet", body={"id": v["id"], "snippet": snippet(lies(n)["youtube"], short=True)}).execute()
                if not b.exists(): subprocess.run([sys.executable, str(O.parent / "vorschau.py"), str(b.parent)], check=True)
                yt.thumbnails().set(videoId=v["id"], media_body=MediaFileUpload(str(b), mimetype="image/jpeg")).execute(); d["youtube_bild"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"); d["youtube_version"] = neu(n)
                lege(f"{n}.json", json.dumps(d, ensure_ascii=False).encode(), "application/json"); json.dump(d, open(b.parent / "veroeffentlicht.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print(f"  Vorschaubild gesendet: {n}"); gesetzt[n] = (gesetzt.get(n, (0,))[0] + 1, time.time()); time.sleep(4)
            except Exception as x: print(f"✗ Vorschaubild {n}: {str(x)[:300]}"); del offen[n]
        if offen and time.time() > ende: print(f"… Vorschaubild folgt beim nächsten Lauf (YouTube verarbeitet noch): {', '.join(offen)}"); return
        if offen: time.sleep(20)
def bilder_uebersicht():
    """Nur lesen: die Bilder, die YouTube wirklich ausliefert, als Tafel nachholen/youtube-bilder.jpg; daneben, wie oft hasCustomThumbnail bei vier Abfragen stimmt (der Wert schwankt)"""
    import io, time
    from PIL import Image, ImageDraw
    from youtube_app import client
    yt, pl = client(); ids, seite, V, ja = [], None, {}, {}
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=pl, maxResults=50, pageToken=seite).execute(); ids += [i["contentDetails"]["videoId"] for i in r["items"]]; seite = r.get("nextPageToken")
        if not seite: break
    for k in range(4):
        for i in range(0, len(ids), 50):
            for v in yt.videos().list(part="snippet,contentDetails", id=",".join(ids[i:i + 50])).execute()["items"]: V[v["id"]] = v; ja[v["id"]] = ja.get(v["id"], 0) + bool(v["contentDetails"].get("hasCustomThumbnail"))
        time.sleep(5)
    sp = 10; T = Image.new("RGB", (sp * 200, -(-len(ids) // sp) * 170)); d = ImageDraw.Draw(T)
    for k, n in enumerate(ids):
        th = V[n]["snippet"]["thumbnails"]; u = max(th.values(), key=lambda x: x.get("width", 0))["url"]; x, y = k % sp * 200, k // sp * 170
        try: b = Image.open(io.BytesIO(requests.get(u, timeout=30, headers={"Cache-Control": "no-cache"}).content)).convert("RGB"); b.thumbnail((196, 150)); T.paste(b, (x, y))
        except Exception as e: print(f"  {n}: Bild nicht ladbar {str(e)[:80]}")
        d.text((x + 2, y + 153), f"{k} {n} {ja[n]}/4", fill="white"); print(f"  {k} | {n} | {ja[n]}/4 | {u.rsplit('/', 1)[-1][:40]} | {V[n]['snippet']['title']}")
    T.save(O / "youtube-bilder.jpg", quality=88); print(f"Übersicht: {len(ids)} Videos")
def bilder_sicher():
    try: youtube_bilder()
    except Exception as x: print(f"✗ Vorschaubilder: {str(x)[:300]}")   # hält den Ablauf nicht auf, der nächste Lauf holt es nach
def webseite_sicher():
    try: webseite()
    except Exception as x: fehler.append("webseite"); print(f"✗ webseite: {str(x)[:300]}")
if NUR_NACHHOLEN: nachholen(); webseite_sicher(); bilder_sicher(); bilder_uebersicht(); sys.exit(1 if fehler else 0)
print(f"{T}: {mb:.0f} MB, " + (f"geplant für {due}" if due else "sofort")); versuche("tiktok", tiktok); versuche("youtube", youtube)
import instagram as ig
if isinstance(done.get("tiktok"), dict):      # das Video liegt dann sicher im Zwischenspeicher; Instagram darf den Ablauf nicht aufhalten
    versuche("instagram", lambda: ig.senden(O.name, M, due)); fehler[:] = [x for x in fehler if x != "instagram"]
    import netze
    for k in netze.NETZE: versuche(k, lambda k=k: netze.senden(k, O.name, M, V, due))
    fehler[:] = [x for x in fehler if x not in netze.NETZE]      # halten den Ablauf ebenso wenig auf
if not wartet(done.get("youtube")): nachholen()
webseite_sicher(); bilder_sicher()
if isinstance(done.get("tiktok"), dict) and not due:
    try:
        for k, was in netze.pruefen(done, 240).items(): merke(k, f"Fehler, vor einem neuen Versuch prüfen: {str(was)[:200]}")
    except Exception as x: print(f"… Nachsehen bei Facebook, Threads und X nicht möglich: {str(x)[:200]}")
# eigene Zwischenspeicher-Videos nach 14 Tagen entfernen, Merker bleiben
r = requests.post(f"{SB}/object/list/{BUCKET}", headers=mv.sb_headers(), json={"prefix": "", "limit": 1000}, timeout=30)
alt = [o["name"] for o in (r.json() if r.ok else []) if o["name"].endswith(".mp4") and dt.datetime.fromisoformat(o["created_at"].replace("Z", "+00:00")) < dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14)]
if alt: requests.delete(f"{SB}/object/{BUCKET}", headers=mv.sb_headers(), json={"prefixes": alt}, timeout=30)
sys.exit(1 if fehler else 0)
