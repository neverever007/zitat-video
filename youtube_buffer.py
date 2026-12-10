"""Veröffentlicht die YouTube-Fassungen (16:9) der Erkunden-Videos über Buffer auf YouTube (@zitatdestagesDE).

Quelle: R2 (wortdestages-media, youtube/liste.json + youtube/<Titel>.mp4/.json), erzeugt von medien/youtube.py.
Bereits veröffentlichte Titel stehen in Supabase (Bucket youtube-videos, _buffer_gepostet.json),
damit kein Video doppelt hochgeladen wird.

Aufruf: python youtube_buffer.py [--kanaele | --eins]
  --kanaele  nur die Buffer-Kanäle auflisten
  --eins     nur das nächste fehlende Video veröffentlichen (Test)
Umgebung: SUPABASE_URL, SUPABASE_SERVICE_KEY, BUFFER_API_KEY, BUFFER_API_KEY_2
"""
import datetime as dt
import json
import sys
import time
import urllib.parse

import requests

from make_video import CREATE_POST, POST_STATUS, buffer_channels, gql, iso_utc
from youtube_ablage import BUCKET, MEDIA, media, put, sb_headers, sb_url

MARKER = "_buffer_gepostet.json"
CHANNEL_HINT = "zitat"  # YouTube-Kanal „Zitat des Tages“ (@zitatdestagesDE)


def log(*a):
    print(*a, flush=True)


def load_done():
    r = requests.get(f"{sb_url()}/storage/v1/object/{BUCKET}/{MARKER}", headers=sb_headers(), timeout=30)
    return r.json() if r.ok else {}


def save_done(done):
    put(MARKER, json.dumps(done, ensure_ascii=False, indent=1).encode(), "application/json")


def youtube_channel():
    chans = [c for c in buffer_channels() if c["service"] == "youtube" and not c.get("isDisconnected")]
    for c in chans:
        if CHANNEL_HINT in f"{c.get('name')} {c.get('displayName')}".lower().replace(" ", ""):
            return c
    sys.exit("Kein YouTube-Kanal „Zitat des Tages“ in Buffer gefunden: "
             + ", ".join(f"{c.get('displayName') or c['name']}" for c in chans))


def post(channel, title, meta):
    url = f"{MEDIA}/{urllib.parse.quote(f'youtube/{title}.mp4')}"
    base = {"channelId": channel["id"], "text": meta["description"][:4900], "schedulingType": "automatic",
            "assets": [{"video": {"url": url, "metadata": {"thumbnailOffset": 4000}}}],
            "metadata": {"youtube": {"title": meta["title"][:100], "categoryId": "27", "madeForKids": False,
                                     "notifySubscribers": True}}}
    soon = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2)
    errors = []
    for timing in ({"mode": "shareNow"}, {"mode": "customScheduled", "dueAt": iso_utc(soon)}):
        try:
            res = gql(channel["_key"], CREATE_POST, {"input": {**base, **timing}})["createPost"]
        except RuntimeError as e:
            errors.append(f"{timing['mode']}: {e}")
            continue
        if res["__typename"] == "PostActionSuccess":
            return res["post"]["id"]
        errors.append(f"{timing['mode']}: {res.get('message') or res['__typename']}")
    raise RuntimeError(" | ".join(errors))


def wait_status(channel, post_id, minutes=20):
    """Wartet, bis Buffer das Video an YouTube übergeben hat (sent) oder ein Fehler gemeldet wird."""
    end = time.time() + minutes * 60
    p = {}
    while time.time() < end:
        p = gql(channel["_key"], POST_STATUS, {"id": post_id})["post"]
        if p.get("status") in ("sent", "error"):
            break
        time.sleep(30)
    err = (p.get("error") or {}).get("message")
    return p.get("status"), p.get("externalLink"), err


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--kanaele":
        for c in buffer_channels():
            log(f"Konto {c['_account']}: {c['service']} – {c.get('displayName') or c['name']}"
                f"{' (getrennt)' if c.get('isDisconnected') else ''}")
        return
    channel = youtube_channel()
    log(f"Kanal: {channel.get('displayName') or channel['name']} (Buffer-Konto {channel['_account']})")
    titles = json.loads(media("youtube/liste.json"))
    done = load_done()
    todo = [t for t in titles if t not in done]
    log(f"{len(titles)} Fassungen, {len(done)} schon veröffentlicht, {len(todo)} offen.")
    fehler = 0
    for title in todo[:1] if arg == "--eins" else todo:
        try:
            meta = json.loads(media(f"youtube/{title}.json"))
            post_id = post(channel, title, meta)
            status, link, err = wait_status(channel, post_id)
            log(f"{'✓' if status == 'sent' else '✗'} {title}: {status} {link or ''}{f' – {err}' if err else ''}")
            if status == "error":
                fehler += 1
                continue
            # auch „noch in Arbeit“ vermerken, sonst würde der nächste Lauf doppelt posten
            done[title] = {"post_id": post_id, "status": status, "link": link,
                           "zeit": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            save_done(done)
        except Exception as e:
            log(f"✗ {title}: {e}")
            fehler += 1
    if fehler:
        sys.exit(1)


if __name__ == "__main__":
    main()
