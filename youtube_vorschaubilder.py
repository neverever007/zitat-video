"""Setzt die Vorschaubilder der täglichen Zitat-Shorts auf YouTube („Zitat des Tages“).

Die Shorts gehen über Buffer an YouTube; Buffer kann nur ein Standbild aus dem Video wählen. Dieses Skript zeichnet
für jeden Tag ein eigenes Vorschaubild (make_video.youtube_thumbnail: alles im sicheren Bereich, weil YouTube die
Kacheln oben und unten abschneidet) und setzt es über die YouTube-API.
Ein Video gilt als Tages-Short, wenn sein Titel genau youtube_title() des Zitats seines Veröffentlichungstags ist –
die Erkunden-Videos bleiben so unberührt.

MODUS: neu (Standard, nur noch nicht bearbeitete), alle (alle neu setzen), probe (nur Bild für heute nach
       preview/vorschaubild-probe.png in Supabase legen, nichts auf YouTube)
Umgebung: SUPABASE_URL, SUPABASE_SERVICE_KEY, YOUTUBE_ZDT_CLIENT_ID, YOUTUBE_ZDT_CLIENT_SECRET, YOUTUBE_ZDT_REFRESH_TOKEN
"""
import datetime as dt
import io
import json
import os
import re

import requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload

import make_video as mv

MARKER = "youtube-vorschaubilder.json"


def client():
    creds = Credentials(None, refresh_token=os.environ["YOUTUBE_ZDT_REFRESH_TOKEN"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YOUTUBE_ZDT_CLIENT_ID"],
                        client_secret=os.environ["YOUTUBE_ZDT_CLIENT_SECRET"])
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def jpeg(day: dt.date, quote: dict) -> bytes:
    buf = io.BytesIO()
    mv.youtube_thumbnail(quote, day).save(buf, "JPEG", quality=90)
    return buf.getvalue()


def uploads(api):
    ch = api.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    token, out = None, []
    while True:
        r = api.playlistItems().list(part="snippet,contentDetails", playlistId=pl, maxResults=50,
                                     pageToken=token).execute()
        for i in r["items"]:
            out.append((i["contentDetails"]["videoId"], i["snippet"]["title"],
                        i["contentDetails"].get("videoPublishedAt") or i["snippet"]["publishedAt"]))
        token = r.get("nextPageToken")
        if not token:
            return out



def voll(anfang: str, author: str):
    """Ganzer Zitattext zu einem gekürzten Videotitel."""
    kern = " ".join(anfang.split()[2:]) or anfang  # Anfang später leicht umformuliert („Ich bin ein Teil …“)
    for muster in (f"like.{anfang}*", f"ilike.*{kern}*"):
        r = requests.get(f"{mv.sb_url()}/rest/v1/quotes", headers=mv.sb_headers(), timeout=30,
                         params={"select": "text", "author": f"eq.{author}", "text": muster})
        rows = r.json() if r.ok else []
        if rows:
            return rows[0]["text"]
    return None


def load_done():
    r = requests.get(f"{mv.sb_url()}/storage/v1/object/{mv.BUCKET}/{MARKER}", headers=mv.sb_headers(), timeout=30)
    return set(r.json()) if r.ok else set()


def main():
    mode = (os.environ.get("MODUS") or "neu").strip().lower()
    if mode == "probe":
        day = dt.datetime.now(mv.BERLIN).date()
        buf = io.BytesIO()
        mv.youtube_thumbnail(mv.fetch_quote(day), day).save(buf, "PNG")
        url = mv.upload_bytes(buf.getvalue(), "preview/vorschaubild-probe.png", "image/png")
        print("Probe:", url)
        return
    api = client()
    done = set() if mode == "alle" else load_done()
    ok = 0
    for vid, title, published in uploads(api):
        if vid in done:
            continue
        day = dt.datetime.fromisoformat(published.replace("Z", "+00:00")).astimezone(mv.BERLIN).date()
        try:
            quote = mv.fetch_quote(day)
        except BaseException:
            continue
        if title.strip() != mv.youtube_title(quote).strip():
            # Zitat wurde nach dem Posten in der Datenbank korrigiert oder ersetzt: Bild aus dem Videotitel bauen,
            # damit es zum Video passt (nur wenn der Titel das ganze Zitat enthält)
            m = re.fullmatch(r"„(.+)“ – (.+) #shorts", title.strip())
            if not m:
                print(f"≠ {day} {vid} übersprungen | {title}")
                continue
            text, author = m.group(1), m.group(2).strip()
            if text.endswith("…"):  # Titel gekürzt: ganzes Zitat über den Anfang in der Datenbank suchen
                # nicht mehr in der Datenbank: gekürzter Titeltext mit Auslassungszeichen
                text = voll(text[:-1].rstrip(" ,;:"), author) or text[:-1].rstrip(" ,;:") + " …"
            quote = {"text": text, "author": author, "source": ""}
        try:
            api.thumbnails().set(videoId=vid, media_body=MediaIoBaseUpload(io.BytesIO(jpeg(day, quote)),
                                                                            mimetype="image/jpeg")).execute()
            print(f"✓ {day} {vid}")
            done.add(vid)
            ok += 1
        except Exception as e:
            print(f"✗ {day} {vid}: {e}")
    mv.upload_bytes(json.dumps(sorted(done)).encode(), MARKER, "application/json")
    print(f"Fertig: {ok} Vorschaubilder gesetzt.")


if __name__ == "__main__":
    main()
