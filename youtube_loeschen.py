"""Löscht einzelne Videos vom Kanal @zitatdestages-app: die langen Hochkantvideos, aus denen keine Shorts wurden (ersetzt durch Teile).

Nur Videos aus LISTE, nur wenn Kanal und Titel genau stimmen. Ohne LOESCHEN=ja wird nur angezeigt, was passieren würde.
Umgebung: YOUTUBE_APP_CLIENT_ID, YOUTUBE_APP_CLIENT_SECRET, YOUTUBE_APP_REFRESH_TOKEN
"""
import os
import sys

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
fehler = 0
for vid, titel in LISTE.items():
    v = da.get(vid)
    if not v:
        print(f"– {vid} {titel}: nicht (mehr) vorhanden")
    elif v["snippet"]["channelId"] != KANAL or v["snippet"]["title"].strip() != titel:
        print(f"✗ {vid}: Kanal oder Titel stimmt nicht ({v['snippet']['title']}) – bleibt")
        fehler += 1
    elif not echt:
        print(f"würde löschen: {vid} {titel} ({v['statistics'].get('viewCount')} Aufrufe)")
    else:
        yt.videos().delete(id=vid).execute()
        print(f"✓ gelöscht: {vid} {titel}")
sys.exit(1 if fehler else 0)
