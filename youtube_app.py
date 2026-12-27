"""Lädt die App-Videos (Quer- und Hochkantfassungen) auf den YouTube-Kanal @zitatdestages-app hoch.

Aufteilung seit 24.12.2026: @zitatdestages-app bekommt alle Videos und Shorts der App, der bisherige Kanal
(@ZitatdesTagesDE, YOUTUBE_ZDT_*) nur noch die täglichen Zitate (make_video.py / youtube_tag.py).

Warteschlange: app_kanal.json im Repo, Einträge „quer|<Titel>“ oder „short|<Titel> – Teil 1“ in der Reihenfolge des Uploads.
Hochkantvideos über 3 Minuten macht YouTube nicht zu Shorts, deshalb gehen sie in Teilen hoch (medien/shorts/).
Nur was dort steht, wird hochgeladen. Quellen in R2:
  quer: youtube/quer/<Titel>.mp4, sonst youtube/<Titel>.mp4
  Texte und Vorschaubild: youtube/<Titel>.json und .jpg      Shorts komplett: youtube/shorts/<Titel>.mp4/.json/.jpg
Schon Hochgeladenes steht in Supabase (Bucket youtube-videos, _youtube_app_gepostet.json) – nie doppelt.
Ist das Tageslimit erreicht, geht es beim nächsten Lauf weiter (täglich, siehe youtube-app.yml).

Aufruf: python youtube_app.py [--pruefen | --nur "quer|<Titel>"]
Umgebung: SUPABASE_URL, SUPABASE_SERVICE_KEY, YOUTUBE_APP_CLIENT_ID, YOUTUBE_APP_CLIENT_SECRET, YOUTUBE_APP_REFRESH_TOKEN
          (einmalig angelegt mit: python youtube_freigabe.py --app)
"""
import datetime as dt
import json
import os
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

import requests

from youtube_ablage import BUCKET, MEDIA, put, sb_headers, sb_url

KANAL = "UCLG5ESCrAukZZx99YHLMfew"  # @zitatdestages-app
MARKER = "_youtube_app_gepostet.json"
TRAILER = "quer|Zitat des Tages – so funktioniert die App"  # Kanaltrailer: immer das erste Video des Kanals
LIMIT = (b"quotaexceeded", b"uploadlimitexceeded", b"ratelimitexceeded", b"dailylimitexceeded")


def log(*a):
    print(*a, flush=True)


def adresse(key):
    return f"{MEDIA}/{urllib.parse.quote(key)}"


def da(key):
    return requests.head(adresse(key), timeout=60).ok


def quelle(eintrag):
    fmt, titel = eintrag.split("|", 1)
    if fmt == "short":
        return f"youtube/shorts/{titel}.mp4"
    return next((k for k in (f"youtube/quer/{titel}.mp4", f"youtube/{titel}.mp4") if da(k)), f"youtube/{titel}.mp4")


def beilage(eintrag, endung):  # Texte (.json) und Vorschaubild (.jpg)
    fmt, titel = eintrag.split("|", 1)
    return f"youtube/{'shorts/' if fmt == 'short' else ''}{titel}{endung}"


def laden(key, endung):
    with requests.get(adresse(key), timeout=600, stream=True) as r, \
            tempfile.NamedTemporaryFile(suffix=endung, delete=False) as f:
        r.raise_for_status()
        for teil in r.iter_content(1 << 20):
            f.write(teil)
        return f.name


def fertig():
    r = requests.get(f"{sb_url()}/storage/v1/object/{BUCKET}/{MARKER}", headers=sb_headers(), timeout=30)
    if r.ok:
        return r.json()
    if r.status_code in (400, 404):  # noch nichts hochgeladen
        return {}
    sys.exit(f"Merkliste nicht lesbar ({r.status_code}) – Abbruch, damit nichts doppelt hochgeladen wird.")


def client():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    creds = Credentials(None, refresh_token=os.environ["YOUTUBE_APP_REFRESH_TOKEN"].strip(),
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YOUTUBE_APP_CLIENT_ID"].strip(),
                        client_secret=os.environ["YOUTUBE_APP_CLIENT_SECRET"].strip())
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    ch = (yt.channels().list(part="snippet,contentDetails", mine=True).execute().get("items") or [{}])[0]
    if ch.get("id") != KANAL:
        sys.exit(f"Falscher Kanal ({ch.get('id')}) – es wird nichts hochgeladen.")
    return yt, ch["contentDetails"]["relatedPlaylists"]["uploads"]


def trailer_setzen(yt, vid):
    """Das Video oben auf der Kanalseite als Trailer einstellen; die übrigen Kanalangaben bleiben, wie sie sind."""
    b = yt.channels().list(part="brandingSettings", id=KANAL).execute()["items"][0]["brandingSettings"]
    if b.setdefault("channel", {}).get("unsubscribedTrailer") != vid:
        b["channel"]["unsubscribedTrailer"] = vid
        yt.channels().update(part="brandingSettings", body={"id": KANAL, "brandingSettings": {"channel": b["channel"]}}).execute()
    log("  als Kanaltrailer eingestellt")


def bild_setzen(yt, vid, eintrag):
    from googleapiclient.http import MediaFileUpload
    pfad = laden(beilage(eintrag, ".jpg"), ".jpg")
    try:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(pfad, mimetype="image/jpeg")).execute()
    finally:
        os.remove(pfad)


def merken(done):
    put(MARKER, json.dumps(done, ensure_ascii=False, indent=1).encode(), "application/json")


def bilder_nachholen(yt, done):
    """Vorschaubilder nachsetzen, die beim Upload abgelehnt wurden (Kanal war noch nicht per Telefon bestätigt)."""
    for e, d in done.items():
        if d.get("bild") or d.get("privat"):  # private Shorts bekommen ihr Bild nach der Verarbeitung
            continue
        try:
            bild_setzen(yt, d["id"], e)
        except Exception as f:
            log(f"✗ Vorschaubilder gehen noch nicht (youtube.com/verify): {str(f)[-220:]}")
            return
        d["bild"] = True
        merken(done)
        log(f"✓ Vorschaubild nachgeholt: {d['titel']}")


def veroeffentlichen(yt, done, warten=900):
    """Shorts gehen erst privat hoch und werden öffentlich, wenn YouTube sie fertig verarbeitet hat. Sonst stehen sie
    anfangs unter „Videos“ statt unter „Shorts“. Was noch nicht fertig ist, folgt beim nächsten Lauf."""
    ende = time.time() + warten
    while True:
        offen = [e for e, d in done.items() if d.get("privat")]
        if not offen:
            return
        ids = [done[e]["id"] for e in offen][:50]
        antwort = yt.videos().list(part="status,processingDetails", id=",".join(ids)).execute()["items"]
        fertig_ids = {v["id"] for v in antwort if v["status"]["uploadStatus"] == "processed"
                      and v.get("processingDetails", {}).get("processingStatus") == "succeeded"}
        for e in offen:  # in der Reihenfolge der Teile
            if done[e]["id"] not in fertig_ids:
                break
            try:  # erst nach der Verarbeitung, sonst nimmt YouTube in der Shorts-Übersicht ein eigenes Bild
                bild_setzen(yt, done[e]["id"], e)
                done[e].update(bild=True, bild_neu=True)
            except Exception as f:
                log(f"  ✗ Vorschaubild {done[e]['titel']}: {str(f)[:160]}")
            yt.videos().update(part="status", body={"id": done[e]["id"], "status": {
                "privacyStatus": "public", "selfDeclaredMadeForKids": False}}).execute()
            del done[e]["privat"]
            merken(done)
            log(f"✓ öffentlich: {done[e]['titel']}")
        if time.time() > ende:
            log("Noch nicht alle Shorts verarbeitet – der Rest wird beim nächsten Lauf öffentlich.")
            return
        if any(d.get("privat") for d in done.values()):
            time.sleep(20)


def bilder_erneuern(yt, done):
    """Shorts vom 24.12.2026: Vorschaubild nach der Verarbeitung noch einmal setzen."""
    for e, d in done.items():
        if e.startswith("short|") and not d.get("privat") and not d.get("bild_neu"):
            bild_setzen(yt, d["id"], e)
            d.update(bild=True, bild_neu=True)
            merken(done)
            log(f"✓ Vorschaubild erneuert: {d['titel']}")


def titel_nachziehen(yt, done):
    """Geänderte Titel (youtube/shorts/<Titel>.json) bei schon hochgeladenen Shorts übernehmen."""
    from youtube_upload import snippet
    for e, d in done.items():
        if not e.startswith("short|"):
            continue
        r = requests.get(adresse(beilage(e, ".json")), timeout=60)
        if not r.ok:
            continue
        meta = json.loads(r.content)
        titel = meta["title"][:100]
        if titel == d["titel"]:
            continue
        yt.videos().update(part="snippet", body={"id": d["id"], "snippet": snippet({**meta, "title": titel}, short=True)}).execute()
        d["titel"] = titel
        merken(done)
        log(f"✓ Titel: {titel}")


def main():
    alle = json.loads(Path(__file__).with_name("app_kanal.json").read_text(encoding="utf-8"))
    if "--nur" in sys.argv:
        offen = [sys.argv[sys.argv.index("--nur") + 1].strip()]
        if offen[0].split("|")[0] not in ("quer", "short"):
            sys.exit("--nur braucht „quer|<Titel>“ oder „short|<Titel>“.")
    else:
        offen = list(alle)
    if "--pruefen" in sys.argv:
        fehlt = [k for e in offen for k in (quelle(e), beilage(e, ".json"), beilage(e, ".jpg")) if not da(k)]
        log(f"{len(offen)} Videos in der Liste, fehlende Dateien: {fehlt or 'keine'}")
        sys.exit(1 if fehlt else 0)
    if not (os.environ.get("YOUTUBE_APP_REFRESH_TOKEN") or "").strip():
        log("Noch keine Freigabe für @zitatdestages-app (python youtube_freigabe.py --app) – übersprungen.")
        return
    done = fertig()
    offen = [e for e in offen if e not in done]
    log(f"{len(alle)} Videos in der Liste, {len(done)} schon auf YouTube, {len(offen)} offen.")
    if not offen and all(d.get("bild") and not d.get("privat") and (not e.startswith("short|") or (d.get("bild_neu") and d["titel"].startswith("Teil ")))
                         for e, d in done.items()):
        return
    if TRAILER not in done:  # ohne Trailer geht nichts anderes online
        offen = [TRAILER] + [e for e in offen if e != TRAILER]

    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    from youtube_upload import snippet
    yt, uploads = client()
    bilder_nachholen(yt, done)
    # Zusätzliche Sicherung: was schon mit gleichem Titel auf dem Kanal ist, nicht noch einmal hochladen
    vorhanden, seite = {}, None
    while True:
        try:
            r = yt.playlistItems().list(part="snippet", playlistId=uploads, maxResults=50, pageToken=seite).execute()
        except HttpError as e:
            if e.resp.status == 404:  # neuer Kanal ohne Videos
                break
            raise
        vorhanden.update({i["snippet"]["title"].strip(): i["snippet"]["resourceId"]["videoId"] for i in r["items"]})
        seite = r.get("nextPageToken")
        if not seite:
            break

    fehler = 0
    for e in offen:
        name = e.split("|", 1)[1]
        pfade = []
        short, neu = e.startswith("short|"), False
        try:
            meta = requests.get(adresse(beilage(e, ".json")), timeout=60)
            meta.raise_for_status()
            meta = json.loads(meta.content)
            titel = meta["title"][:100]
            vid = vorhanden.get(titel.strip()) or vorhanden.get(meta.get("alt_title", "").strip())
            if not vid:
                pfade.append(laden(quelle(e), ".mp4"))
                req = yt.videos().insert(
                    part="snippet,status", notifySubscribers=True,
                    body={"snippet": snippet({**meta, "title": titel}, short=short),
                          "status": {"privacyStatus": "private" if short else "public", "selfDeclaredMadeForKids": False}},
                    media_body=MediaFileUpload(pfade[0], mimetype="video/mp4", chunksize=16 << 20, resumable=True))
                res = None
                while res is None:
                    _, res = req.next_chunk(num_retries=5)
                vid, neu = res["id"], True
                log(f"✓ {titel}: https://youtu.be/{vid} ({res['status'].get('privacyStatus')})")
            done[e] = {"id": vid, "titel": titel if neu or vid == vorhanden.get(titel.strip()) else meta["alt_title"], "zeit": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                       **({"privat": True} if short and neu else {})}
            merken(done)
            try:
                if not done[e].get("privat"):
                    bild_setzen(yt, vid, e)
                    done[e]["bild"] = True
                    merken(done)
                    log("  Vorschaubild gesetzt")
            except Exception as f:  # Kanal evtl. noch nicht per Telefon bestätigt
                log(f"  ✗ Vorschaubild: {str(f)[:200]}")
            if e == TRAILER:
                try:
                    trailer_setzen(yt, vid)
                except Exception as f:
                    log(f"  ✗ Kanaltrailer (bitte im Studio einstellen): {str(f)[:200]}")
        except HttpError as f:
            if any(k in (f.content or b"").lower() for k in LIMIT):
                log(f"Tageslimit erreicht – „{name}“ und der Rest folgen beim nächsten Lauf.")
                break
            log(f"✗ {e}: {str(f)[:300]}")
            fehler += 1
        except Exception as f:
            log(f"✗ {e}: {str(f)[:300]}")
            fehler += 1
        finally:
            for p in pfade:
                os.remove(p)
        if e == TRAILER and TRAILER not in done:
            log("Der Kanaltrailer muss zuerst online sein – Rest folgt beim nächsten Lauf.")
            break
    try:
        veroeffentlichen(yt, done)
    except Exception as f:
        log(f"✗ Veröffentlichen: {str(f)[:300]}")
        fehler += 1
    try:
        titel_nachziehen(yt, done)
        bilder_erneuern(yt, done)
    except Exception as f:  # z. B. Tageskontingent – beim nächsten Lauf weiter
        log(f"Restliche Titel und Vorschaubilder folgen beim nächsten Lauf: {str(f)[:200]}")
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
