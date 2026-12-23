"""Löscht einzelne Videos vom bisherigen Kanal @ZitatdesTagesDE (App-Videos liegen seit 24.12.2026 auf @zitatdestages-app).

Nur Videos aus LISTE, nur wenn Kanal und Titel genau stimmen. Ohne LOESCHEN=ja wird nur angezeigt, was passieren würde.
Umgebung: YOUTUBE_ZDT_CLIENT_ID, YOUTUBE_ZDT_CLIENT_SECRET, YOUTUBE_ZDT_REFRESH_TOKEN
"""
import os
import sys

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

KANAL = "UC_NewM6PsZnW22qv5WR_2Ww"
TRAILER = "-v3ez8EXjhU"  # Kanaltrailer bleibt
LISTE = {
    "tvKIElH24MM": "Judas Makkabäus – 7 Bibelzitate über den Mann, den sie den Hammer nannten",
    "dOCmG-PcUh8": "Leonardo da Vinci – 7 Zitate aus seinen geheimen Notizbüchern",
    "LuD_QXEKiss": "Odysseus – 7 Zitate über die längste Heimreise der Welt",
    "aR8CrMEQ_TA": "Harald Blauzahn – der König, dessen Name in jedem Handy steckt",
}
assert TRAILER not in LISTE

creds = Credentials(None, refresh_token=os.environ["YOUTUBE_ZDT_REFRESH_TOKEN"].strip(),
                    token_uri="https://oauth2.googleapis.com/token",
                    client_id=os.environ["YOUTUBE_ZDT_CLIENT_ID"].strip(),
                    client_secret=os.environ["YOUTUBE_ZDT_CLIENT_SECRET"].strip())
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
