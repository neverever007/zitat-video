"""Lädt die YouTube-Fassungen (16:9) der Erkunden-Videos direkt über die YouTube-API auf „Zitat des Tages“ hoch.

Quelle: R2 (wortdestages-media, youtube/liste.json + youtube/<Titel>.mp4/.json), erzeugt von medien/youtube.py.
Bereits hochgeladene Titel stehen in Supabase (Bucket youtube-videos, _youtube_gepostet.json).
Das Tageskontingent der API reicht für etwa 6 Uploads; der Rest folgt beim nächsten Lauf (täglich 03:30 UTC).

Aufruf: python youtube_upload.py [--eins | --beschreibungen | --ersetzen | --nur <Titel>]
  --nur <Titel>     genau dieses eine Video hochladen (braucht keinen Eintrag in liste.json);
                    ist es schon hochgeladen, nur Beschreibung und Vorschaubild erneuern
  --beschreibungen  Titel, Beschreibung, Tags und Vorschaubild der schon hochgeladenen Videos erneuern
  --ersetzen        Videos, deren Fassung sich geändert hat (andere Dateigröße in R2), neu hochladen und das
                    alte YouTube-Video danach LÖSCHEN (Aufrufe/Kommentare des alten gehen verloren)
Umgebung: SUPABASE_URL, SUPABASE_SERVICE_KEY, YOUTUBE_ZDT_CLIENT_ID, YOUTUBE_ZDT_CLIENT_SECRET,
          YOUTUBE_ZDT_REFRESH_TOKEN (einmalig angelegt mit youtube_freigabe.py)
"""
import datetime as dt
import json
import os
import sys
import tempfile

import urllib.parse

import requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

from youtube_ablage import BUCKET, MEDIA, media, put, sb_headers, sb_url
from yt_hinweis import ist_short_text, mit_hinweis

MARKER = "_youtube_gepostet.json"


def log(*a):
    print(*a, flush=True)


def load_done():
    r = requests.get(f"{sb_url()}/storage/v1/object/{BUCKET}/{MARKER}", headers=sb_headers(), timeout=30)
    return r.json() if r.ok else {}


def save_done(done):
    put(MARKER, json.dumps(done, ensure_ascii=False, indent=1).encode(), "application/json")


def client():
    creds = Credentials(None, refresh_token=os.environ["YOUTUBE_ZDT_REFRESH_TOKEN"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YOUTUBE_ZDT_CLIENT_ID"],
                        client_secret=os.environ["YOUTUBE_ZDT_CLIENT_SECRET"])
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def snippet(meta, short=None):
    if short is None:
        short = ist_short_text(meta["title"], meta["description"])
    tags, total = [], 0
    for t in meta.get("tags", []):  # YouTube erlaubt insgesamt 500 Zeichen
        if total + len(t) + 1 > 480:
            break
        tags.append(t)
        total += len(t) + 1
    return {"title": meta["title"][:100], "description": mit_hinweis(meta["description"], "zitat", short=short),
            "tags": tags, "categoryId": "27", "defaultLanguage": "de", "defaultAudioLanguage": "de"}


def set_thumbnail(yt, vid, title):
    """Vorschaubild = erstes Bild des Videos (youtube/<Titel>.jpg). Braucht einen bestätigten Kanal."""
    try:
        data = media(f"youtube/{title}.jpg")
    except Exception:
        log(f"  kein Vorschaubild für {title} in R2")
        return False
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
        f.write(data)
        path = f.name
    try:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(path, mimetype="image/jpeg")).execute()
        log(f"  Vorschaubild gesetzt: {title}")
        return True
    except HttpError as e:
        log(f"  ✗ Vorschaubild für {title} abgelehnt: {e}")
        return False
    finally:
        os.remove(path)


def update_descriptions(yt, done):
    fehler = 0
    for title, info in done.items():
        try:
            meta = json.loads(media(f"youtube/{title}.json"))
            yt.videos().update(part="snippet", body={"id": info["id"], "snippet": snippet(meta)}).execute()
            log(f"✓ Beschreibung erneuert: {title}")
            set_thumbnail(yt, info["id"], title)
        except Exception as e:
            log(f"✗ {title}: {e}")
            fehler += 1
    return fehler


def r2_size(title):
    r = requests.head(f"{MEDIA}/{urllib.parse.quote(f'youtube/{title}.mp4')}", timeout=60)
    return int(r.headers.get("content-length", 0)) if r.ok else 0


def upload(yt, title, meta):
    body = {"snippet": snippet(meta),
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
        f.write(media(f"youtube/{title}.mp4"))
        path = f.name
    try:
        req = yt.videos().insert(part="snippet,status", body=body, notifySubscribers=True,
                                 media_body=MediaFileUpload(path, mimetype="video/mp4", chunksize=8 * 2**20,
                                                            resumable=True))
        res = None
        while res is None:
            _, res = req.next_chunk()
        return res
    finally:
        os.remove(path)


def main():
    if not os.environ.get("YOUTUBE_ZDT_REFRESH_TOKEN"):
        log("Noch kein YouTube-Zugang für „Zitat des Tages“ (python youtube_freigabe.py ausführen) – übersprungen.")
        return
    yt = client()
    done = load_done()
    if "--nur" in sys.argv:
        title = sys.argv[sys.argv.index("--nur") + 1].strip()
        if title in done:  # schon hochgeladen: nur Titel, Beschreibung, Tags und Vorschaubild erneuern
            log(f"{title} ist schon auf YouTube: https://youtu.be/{done[title]['id']} – Beschreibung wird erneuert.")
            sys.exit(1 if update_descriptions(yt, {title: done[title]}) else 0)
        meta = json.loads(media(f"youtube/{title}.json"))
        res = upload(yt, title, meta)
        vid = res["id"]
        log(f"✓ {title}: https://youtu.be/{vid} ({res.get('status', {}).get('privacyStatus')})")
        done[title] = {"id": vid, "size": r2_size(title), "zeit": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        save_done(done)
        set_thumbnail(yt, vid, title)
        return
    titles = json.loads(media("youtube/liste.json"))
    if "--beschreibungen" in sys.argv:
        sys.exit(1 if update_descriptions(yt, done) else 0)
    todo = [t for t in titles if t not in done]
    if "--ersetzen" in sys.argv:
        replace = [t for t in titles if t in done and done[t].get("size") != r2_size(t)]
    else:
        # Die 16:9-Uploads vom 11.12.2026 (ohne Größenangabe) werden – vom Nutzer freigegeben – durch die
        # Hochformat-Fassung ersetzt, nach und nach im Rahmen des Tageslimits. Spätere Uploads nie automatisch.
        replace = [t for t in titles if t in done and "size" not in done[t]]
    log(f"{len(titles)} Fassungen, {len(done)} schon auf YouTube, {len(todo)} neu, {len(replace)} zu ersetzen.")
    todo += replace
    fehler = 0
    for title in todo[:1] if "--eins" in sys.argv else todo:
        try:
            meta = json.loads(media(f"youtube/{title}.json"))
            res = upload(yt, title, meta)
            vid = res["id"]
            status = res.get("status", {})
            log(f"✓ {title}: https://youtu.be/{vid} ({status.get('privacyStatus')}, {status.get('uploadStatus')})")
            old = done.get(title, {}).get("id") if title in replace else None
            done[title] = {"id": vid, "size": r2_size(title),
                           "zeit": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            save_done(done)
            set_thumbnail(yt, vid, title)
            if old and old != vid:
                yt.videos().delete(id=old).execute()
                log(f"  altes Video {old} gelöscht")
        except HttpError as e:
            content = (e.content or b"").lower()
            if b"quota" in content or b"uploadlimitexceeded" in content:
                log(f"Tageslimit von YouTube erreicht – {title} und der Rest folgen beim nächsten Lauf.")
                break
            log(f"✗ {title}: {e}")
            fehler += 1
        except Exception as e:
            log(f"✗ {title}: {e}")
            fehler += 1
    if fehler:
        sys.exit(1)


if __name__ == "__main__":
    main()
