"""Legt die YouTube-Fassungen (16:9) der Erkunden-Videos in Supabase ab (Bucket youtube-videos).

Die Dateien werden lokal mit medien/youtube.py erzeugt und unter youtube/ in den R2-Speicher geladen
(wortdestages-media, dort NICHT in videos.json gelistet). Dieses Skript holt jede noch fehlende
Fassung samt Beschreibung (.json) und legt sie in Supabase ab.

Umgebung: SUPABASE_URL, SUPABASE_SERVICE_KEY
"""
import json
import os
import sys
import urllib.parse

import requests

MEDIA = "https://wortdestages-media.wortdestages.workers.dev"
BUCKET = "youtube-videos"
BUCKET_CONFIG = {"public": False, "file_size_limit": 52428800, "allowed_mime_types": ["video/mp4", "application/json"]}


def sb_url():
    return os.environ["SUPABASE_URL"].rstrip("/")


def sb_headers(extra=None):
    key = os.environ["SUPABASE_SERVICE_KEY"].strip()
    h = {"apikey": key}
    if key.startswith("eyJ"):
        h["Authorization"] = f"Bearer {key}"
    return {**h, **(extra or {})}


def slug(title):
    """Supabase erlaubt in Dateinamen nur ASCII: „Seneca – 9 Gedanken über …“ → seneca-9-gedanken-ueber-…"""
    import re
    t = title.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        t = t.replace(a, b)
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def ensure_bucket():
    r = requests.get(f"{sb_url()}/storage/v1/bucket/{BUCKET}", headers=sb_headers(), timeout=30)
    if r.ok:
        return
    r = requests.post(f"{sb_url()}/storage/v1/bucket", headers=sb_headers(),
                      json={"id": BUCKET, "name": BUCKET, **BUCKET_CONFIG}, timeout=30)
    if not r.ok:
        sys.exit(f"Bucket anlegen fehlgeschlagen: {r.status_code} {r.text[:300]}")
    print("Bucket youtube-videos angelegt.")


def existing():
    r = requests.post(f"{sb_url()}/storage/v1/object/list/{BUCKET}", headers=sb_headers(),
                      json={"prefix": "", "limit": 1000}, timeout=30)
    r.raise_for_status()
    return {o["name"]: (o.get("metadata") or {}).get("size") for o in r.json()}


def media(key):
    r = requests.get(f"{MEDIA}/{urllib.parse.quote(key)}", timeout=300)
    r.raise_for_status()
    return r.content


def put(name, data, ctype):
    r = requests.post(f"{sb_url()}/storage/v1/object/{BUCKET}/{urllib.parse.quote(name)}",
                      headers=sb_headers({"Content-Type": ctype, "x-upsert": "true"}), data=data, timeout=600)
    if not r.ok:
        raise RuntimeError(f"{name}: {r.status_code} {r.text[:300]}")


def main():
    ensure_bucket()
    titles = json.loads(media("youtube/liste.json"))
    have = existing()
    neu = fehler = 0
    for title in titles:
        try:
            name = slug(title)
            meta = media(f"youtube/{title}.json")
            put(f"{name}.json", meta, "application/json")
            r = requests.head(f"{MEDIA}/{urllib.parse.quote(f'youtube/{title}.mp4')}", timeout=60)
            r2_size = int(r.headers.get("content-length", 0)) if r.ok else 0
            if f"{name}.mp4" in have and have[f"{name}.mp4"] == r2_size:
                continue  # gleiche Datei schon abgelegt (geänderte Fassungen werden ersetzt)
            video = media(f"youtube/{title}.mp4")
            put(f"{name}.mp4", video, "video/mp4")
            print(f"✓ {title} ({len(video) / 2**20:.1f} MB)")
            neu += 1
        except Exception as e:  # nächstes Video trotzdem versuchen
            print(f"✗ {title}: {e}")
            fehler += 1
    print(f"Fertig: {neu} neu abgelegt, {fehler} Fehler, {len(titles)} insgesamt.")
    if fehler:
        sys.exit(1)


if __name__ == "__main__":
    main()
