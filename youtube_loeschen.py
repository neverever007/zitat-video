"""Löscht einzelne Videos vom Kanal @zitatdestages-app: die langen Hochkantvideos, aus denen keine Shorts wurden (ersetzt durch Teile).

Nur Videos aus LISTE (vom Nutzer am 24.12.2026 bestätigt), nur wenn Kanal und Titel genau stimmen und
alle Shorts dazu (app_kanal.json) öffentlich und fertig verarbeitet auf dem Kanal sind. Ohne LOESCHEN=ja wird nur angezeigt, was passieren würde.
Umgebung: YOUTUBE_APP_CLIENT_ID, YOUTUBE_APP_CLIENT_SECRET, YOUTUBE_APP_REFRESH_TOKEN
"""
import json
import os
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

KANAL = "UCLG5ESCrAukZZx99YHLMfew"
TRAILER = "XTfXJcUILZU"  # Kanaltrailer bleibt
LISTE = {
    "ILVCRMzgtSU": "Albert Einstein – 9 Gedanken",
    "xIDnLUXdDZc": "Die Stoa – 9 Gedanken für ein gelassenes Leben",
    "Uu7_GyORFCM": "Seneca – 9 Gedanken über die Zeit und das Leben",
    "k9skgkg08-s": "Julius Caesar – 9 Worte, die Geschichte schrieben",
    "udKTaHeTDaw": "Platon – 9 Gedanken, die bis heute wirken",
}
assert TRAILER not in LISTE

creds = Credentials(None, refresh_token=os.environ["YOUTUBE_APP_REFRESH_TOKEN"].strip(),
                    token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YOUTUBE_APP_CLIENT_ID"].strip(),
                    client_secret=os.environ["YOUTUBE_APP_CLIENT_SECRET"].strip())
yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
echt = os.environ.get("LOESCHEN") == "ja"
da = {v["id"]: v for v in yt.videos().list(part="snippet,statistics", id=",".join(LISTE)).execute()["items"]}
print("Berechtigungen:", ", ".join(s.rsplit("/", 1)[-1] for s in (creds.granted_scopes or [])) or "unbekannt")
if not da:
    print("Alle Videos der Liste sind schon gelöscht.")
    sys.exit(0)
liste = yt.channels().list(part="contentDetails", id=KANAL).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids, seite = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=liste, maxResults=50, pageToken=seite).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    seite = r.get("nextPageToken")
    if not seite:
        break
online = set()
for i in range(0, len(ids), 50):
    for v in yt.videos().list(part="snippet,status", id=",".join(ids[i:i + 50])).execute()["items"]:
        if v["status"]["privacyStatus"] == "public" and v["status"]["uploadStatus"] == "processed":
            online.add(v["snippet"]["title"].strip())
schlange = json.loads(Path(__file__).with_name("app_kanal.json").read_text(encoding="utf-8"))


def fehlende_shorts(titel):
    n = sum(e.startswith(f"short|{titel} – Teil ") for e in schlange)
    return [f"{k}/{n}" for k in range(1, n + 1) if f"{titel} ({k}/{n}) #Shorts" not in online] if n else ["keine in der Liste"]


fehler = 0
for vid, titel in LISTE.items():
    v = da.get(vid)
    if not v:
        print(f"– {vid} {titel}: nicht (mehr) vorhanden")
    elif v["snippet"]["channelId"] != KANAL or v["snippet"]["title"].strip() != titel:
        print(f"✗ {vid}: Kanal oder Titel stimmt nicht ({v['snippet']['title']}) – bleibt")
        fehler += 1
    elif fehlende_shorts(titel):
        print(f"… {vid} {titel}: bleibt noch, Shorts fehlen: {', '.join(fehlende_shorts(titel))}")
    elif not echt:
        print(f"würde löschen: {vid} {titel} ({v['statistics'].get('viewCount')} Aufrufe)")
    else:
        yt.videos().delete(id=vid).execute()
        print(f"✓ gelöscht: {vid} {titel}")
sys.exit(1 if fehler else 0)
