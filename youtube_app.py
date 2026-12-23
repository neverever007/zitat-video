"""Lädt die App-Videos (Quer- und Hochkantfassungen) auf den YouTube-Kanal @zitatdestages-app hoch.

Aufteilung seit 24.12.2026: @zitatdestages-app bekommt alle Videos und Shorts der App, der bisherige Kanal
(@ZitatdesTagesDE, YOUTUBE_ZDT_*) nur noch die täglichen Zitate (make_video.py / youtube_tag.py).

Warteschlange: app_kanal.json im Repo, Einträge „quer|<Titel>“ oder „hoch|<Titel>“ in der Reihenfolge des Uploads.
Nur was dort steht, wird hochgeladen. Quellen in R2:
  quer: youtube/quer/<Titel>.mp4, sonst youtube/<Titel>.mp4      hoch: videos/<Titel>.mp4 (wie auf der Webseite)
  Texte und Vorschaubild: youtube/<Titel>.json und .jpg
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
    if fmt == "hoch":
        return f"videos/{titel}.mp4"
    return next((k for k in (f"youtube/quer/{titel}.mp4", f"youtube/{titel}.mp4") if da(k)), f"youtube/{titel}.mp4")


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


def bild_setzen(yt, vid, name):
    from googleapiclient.http import MediaFileUpload
    pfad = laden(f"youtube/{name}.jpg", ".jpg")
    try:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(pfad, mimetype="image/jpeg")).execute()
    finally:
        os.remove(pfad)


def merken(done):
    put(MARKER, json.dumps(done, ensure_ascii=False, indent=1).encode(), "application/json")


def bilder_nachholen(yt, done):
    """Vorschaubilder nachsetzen, die beim Upload abgelehnt wurden (Kanal war noch nicht per Telefon bestätigt)."""
    for e, d in done.items():
        if d.get("bild"):
            continue
        try:
            bild_setzen(yt, d["id"], e.split("|", 1)[1])
        except Exception as f:
            log(f"✗ Vorschaubilder gehen noch nicht (youtube.com/verify): {str(f)[-220:]}")
            return
        d["bild"] = True
        merken(done)
        log(f"✓ Vorschaubild nachgeholt: {d['titel']}")


def titel_von(eintrag, meta, alle):
    fmt, titel = eintrag.split("|", 1)
    t = meta["title"]
    if fmt == "hoch" and f"quer|{titel}" in alle:  # gleiches Video gibt es auch quer
        zusatz = " (Hochkant)"
        t = t[:100 - len(zusatz)].rstrip() + zusatz
    return t[:100]


def main():
    alle = json.loads(Path(__file__).with_name("app_kanal.json").read_text(encoding="utf-8"))
    if "--nur" in sys.argv:
        offen = [sys.argv[sys.argv.index("--nur") + 1].strip()]
        if offen[0].split("|")[0] not in ("quer", "hoch"):
            sys.exit("--nur braucht „quer|<Titel>“ oder „hoch|<Titel>“.")
    else:
        offen = list(alle)
    if "--pruefen" in sys.argv:
        fehlt = [k for e in offen for k in (quelle(e), *(f"youtube/{e.split('|', 1)[1]}.{x}" for x in ("json", "jpg"))) if not da(k)]
        log(f"{len(offen)} Videos in der Liste, fehlende Dateien: {fehlt or 'keine'}")
        sys.exit(1 if fehlt else 0)
    if not (os.environ.get("YOUTUBE_APP_REFRESH_TOKEN") or "").strip():
        log("Noch keine Freigabe für @zitatdestages-app (python youtube_freigabe.py --app) – übersprungen.")
        return
    done = fertig()
    offen = [e for e in offen if e not in done]
    log(f"{len(alle)} Videos in der Liste, {len(done)} schon auf YouTube, {len(offen)} offen.")
    if not offen and all(d.get("bild") for d in done.values()):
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
        try:
            meta = requests.get(adresse(f"youtube/{name}.json"), timeout=60)
            meta.raise_for_status()
            meta = json.loads(meta.content)
            titel = titel_von(e, meta, alle)
            vid = vorhanden.get(titel.strip())
            if not vid:
                pfade.append(laden(quelle(e), ".mp4"))
                req = yt.videos().insert(
                    part="snippet,status", notifySubscribers=True,
                    body={"snippet": snippet({**meta, "title": titel}),
                          "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}},
                    media_body=MediaFileUpload(pfade[0], mimetype="video/mp4", chunksize=16 << 20, resumable=True))
                res = None
                while res is None:
                    _, res = req.next_chunk(num_retries=5)
                vid = res["id"]
                log(f"✓ {titel}: https://youtu.be/{vid} ({res['status'].get('privacyStatus')})")
            done[e] = {"id": vid, "titel": titel, "zeit": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            merken(done)
            try:
                bild_setzen(yt, vid, name)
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
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
