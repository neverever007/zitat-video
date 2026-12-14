"""
YouTube-Kommentare direkt über die YouTube-API holen (ohne Buffer) und in die Tabelle social_comments schreiben.
Der Admin-Bereich (wortdestages.eu/admin → Kommentare) zeigt sie mit Text und Link zum Kommentar.

Umgebungsvariablen:
  APP                                    zitat | wort
  YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN   (oder YOUTUBE_ZDT_*)
  SUPABASE_URL, SUPABASE_SERVICE_KEY     (oder SUPABASE_SERVICE_ROLE_KEY)
"""

import os
import sys

import requests

APP = (os.environ.get("APP") or "zitat").strip().lower()
YT = "https://www.googleapis.com/youtube/v3"


def env(*names):
    for n in names:
        v = (os.environ.get(n) or "").strip()
        if v:
            return v
    return ""


def access_token():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": env("YOUTUBE_ZDT_CLIENT_ID", "YOUTUBE_CLIENT_ID"),
        "client_secret": env("YOUTUBE_ZDT_CLIENT_SECRET", "YOUTUBE_CLIENT_SECRET"),
        "refresh_token": env("YOUTUBE_ZDT_REFRESH_TOKEN", "YOUTUBE_REFRESH_TOKEN"),
        "grant_type": "refresh_token",
    }, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def main():
    if not env("YOUTUBE_ZDT_REFRESH_TOKEN", "YOUTUBE_REFRESH_TOKEN"):
        print("Kein YouTube-Zugang gesetzt – übersprungen.")
        return
    h = {"Authorization": f"Bearer {access_token()}"}
    ch = requests.get(f"{YT}/channels", params={"part": "id,snippet", "mine": "true"}, headers=h, timeout=30)
    ch.raise_for_status()
    items = ch.json().get("items") or []
    if not items:
        sys.exit("Kein Kanal zum Zugang gefunden.")
    channel = items[0]["id"]
    print("Kanal:", items[0]["snippet"]["title"])

    threads, page = [], None
    for _ in range(5):  # bis 500 Gesprächsfäden, neueste zuerst
        p = {"part": "snippet,replies", "allThreadsRelatedToChannelId": channel, "maxResults": 100, "order": "time", "textFormat": "plainText"}
        if page:
            p["pageToken"] = page
        r = requests.get(f"{YT}/commentThreads", params=p, headers=h, timeout=30)
        if r.status_code == 403 and "commentsDisabled" not in r.text:
            sys.exit(f"YouTube verweigert das Lesen der Kommentare: {r.text[:300]}")
        r.raise_for_status()
        j = r.json()
        threads += j.get("items") or []
        page = j.get("nextPageToken")
        if not page:
            break

    vids = sorted({t["snippet"]["videoId"] for t in threads if t["snippet"].get("videoId")})
    titles = {}
    for i in range(0, len(vids), 50):
        r = requests.get(f"{YT}/videos", params={"part": "snippet", "id": ",".join(vids[i:i + 50])}, headers=h, timeout=30)
        r.raise_for_status()
        titles.update({v["id"]: v["snippet"]["title"] for v in r.json().get("items") or []})

    rows = []

    def row(c, vid, parent=None, replies=None):
        s = c["snippet"]
        rows.append({
            "id": c["id"], "app": APP, "platform": "youtube", "post_id": vid, "post_title": titles.get(vid),
            "link": f"https://www.youtube.com/watch?v={vid}&lc={c['id']}", "parent_id": parent,
            "author": s.get("authorDisplayName"), "text": s.get("textOriginal") or s.get("textDisplay"),
            "likes": s.get("likeCount"), "replies": replies,
            "is_mine": (s.get("authorChannelId") or {}).get("value") == channel,
            "published_at": s.get("publishedAt"),
        })

    for t in threads:
        vid = t["snippet"].get("videoId")
        top = t["snippet"]["topLevelComment"]
        row(top, vid, None, t["snippet"].get("totalReplyCount"))
        for rep in (t.get("replies") or {}).get("comments") or []:
            row(rep, vid, top["id"])

    url = env("SUPABASE_URL").rstrip("/")
    key = env("SUPABASE_SERVICE_KEY", "SUPABASE_SERVICE_ROLE_KEY")
    sh = {"apikey": key, "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates,return=minimal"}
    if key.startswith("eyJ"):
        sh["Authorization"] = f"Bearer {key}"
    for i in range(0, len(rows), 200):
        r = requests.post(f"{url}/rest/v1/social_comments?on_conflict=id", headers=sh, json=rows[i:i + 200], timeout=60)
        if r.status_code >= 300:
            sys.exit(f"Speichern fehlgeschlagen ({r.status_code}): {r.text[:300]}")
    print(f"{len(rows)} YouTube-Kommentare gespeichert ({len(threads)} Gesprächsfäden, {len(vids)} Videos).")


if __name__ == "__main__":
    main()
