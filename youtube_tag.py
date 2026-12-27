"""Tägliches Zitat-Short direkt über die YouTube-API hochladen (ohne Buffer).

Grund: Buffer lässt auf dem YouTube-Kanal nur einen Beitrag je 24 Stunden zu. Die Tagesläufe starten aber nicht genau
gleich spät; lagen sie weniger als 24 Stunden auseinander, wurde der Beitrag abgelehnt (18., 20. und 23.12.2026).
Umgebung: YOUTUBE_ZDT_CLIENT_ID, YOUTUBE_ZDT_CLIENT_SECRET, YOUTUBE_ZDT_REFRESH_TOKEN (siehe youtube_freigabe.py)
"""
import datetime as dt
import os

from yt_hinweis import mit_hinweis

ID = "youtube-direkt"  # Kennung in <Tag>.posted.json


def verfuegbar() -> bool:
    return all((os.environ.get(f"YOUTUBE_ZDT_{n}") or "").strip() for n in ("CLIENT_ID", "CLIENT_SECRET", "REFRESH_TOKEN"))


def kanal() -> dict:
    return {"id": ID, "service": "youtube", "name": "Zitat des Tages", "displayName": "Zitat des Tages",
            "_key": None, "_account": "YouTube direkt"}


def client():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    creds = Credentials(None, refresh_token=os.environ["YOUTUBE_ZDT_REFRESH_TOKEN"].strip(),
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YOUTUBE_ZDT_CLIENT_ID"].strip(),
                        client_secret=os.environ["YOUTUBE_ZDT_CLIENT_SECRET"].strip())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def link(vid: str) -> str:
    return f"https://www.youtube.com/shorts/{vid}"


def schon_da(yt, titel: str):
    """Video-ID, wenn dasselbe Short in den letzten 20 Stunden schon hochgeladen wurde (nie doppelt)."""
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    items = yt.playlistItems().list(part="snippet", maxResults=20,
                                    playlistId=ch["contentDetails"]["relatedPlaylists"]["uploads"]).execute()["items"]
    ab = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=20)
    for i in items:
        s = i["snippet"]
        if s["title"].strip() == titel.strip() and dt.datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00")) > ab:
            return s["resourceId"]["videoId"]
    return None


def hochladen(datei, titel: str, text: str) -> dict:
    """Öffentlich hochladen; Ergebnis in derselben Form wie bei Buffer."""
    from googleapiclient.http import MediaFileUpload
    yt = client()
    vid = schon_da(yt, titel)
    if not vid:
        req = yt.videos().insert(
            part="snippet,status", notifySubscribers=True,
            body={"snippet": {"title": titel, "description": mit_hinweis(text, "zitat", short=True), "categoryId": "22",
                              "defaultLanguage": "de", "defaultAudioLanguage": "de"},
                  "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}},
            media_body=MediaFileUpload(str(datei), mimetype="video/mp4", resumable=True))
        res = None
        while res is None:
            _, res = req.next_chunk(num_retries=5)
        vid = res["id"]
    return {"id": vid, "status": "sent", "dueAt": None, "link": link(vid)}


def status(vid: str):
    """(Status, Link, Fehler) eines hochgeladenen Shorts."""
    items = client().videos().list(part="status", id=vid).execute()["items"]
    if not items:
        return "failed", None, "Video ist auf YouTube nicht mehr vorhanden."
    s = items[0]["status"]
    if s.get("uploadStatus") in ("failed", "rejected", "deleted"):
        return "failed", link(vid), f"YouTube: {s.get('failureReason') or s.get('rejectionReason') or s['uploadStatus']}"
    if s.get("privacyStatus") != "public":
        return "failed", link(vid), f"Video ist nicht öffentlich ({s.get('privacyStatus')})."
    return "sent", link(vid), None
