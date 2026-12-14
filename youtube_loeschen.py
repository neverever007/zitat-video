"""Löscht einzelne Videos vom Kanal „Zitat des Tages“ (nur auf ausdrücklichen Wunsch, siehe youtube-loeschen.yml).
VIDEO_IDS: durch Leerzeichen getrennte IDs. Danach werden zur Kontrolle alle übrigen Videos mit gesperrten Autoren
aufgelistet (nicht gelöscht)."""
import os

import requests

import make_video as mv
from youtube_vorschaubilder import client, uploads

api = client()
for vid in os.environ["VIDEO_IDS"].split():
    try:
        api.videos().delete(id=vid).execute()
        print(f"✓ gelöscht: {vid}")
    except Exception as e:
        print(f"✗ {vid}: {e}")

r = requests.get(f"{mv.sb_url()}/rest/v1/blocked_authors", params={"select": "author"}, headers=mv.sb_headers(), timeout=30)
gesperrt = {row["author"].strip() for row in r.json()} if r.ok else set()
rest = [(v, t) for v, t, _ in uploads(api) if any(f"– {a} #shorts" in t for a in gesperrt)]
print("Noch online mit gesperrtem Autor:", "keine" if not rest else "")
for v, t in rest:
    print(f"  {v} | {t}")
