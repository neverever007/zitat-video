"""Ein einzelnes fertiges Video (z. B. ein Erkunden-Video) über Buffer auf TikTok veröffentlichen.

Umgebung: BUFFER_API_KEY / BUFFER_API_KEY_2 (beide Buffer-Konten), VIDEO_URL, TEXT, MODE (now | draft | liste), THUMB_SEK (optional),
         TIKTOK_KANAL (Benutzername des Ziel-Kanals, Standard zdt.social; leer = alle verbundenen TikTok-Kanäle)
Unabhängig von der TikTok-Pause des täglichen Videos – nur für bewusst ausgelöste Einzel-Posts.
"""
import datetime as dt
import os
import sys

import requests

import make_video as mv


def status(post_id):
    for key in mv.buffer_keys():
        try:
            print(mv.gql(key, mv.POST_STATUS, {"id": post_id})["post"])
            return
        except Exception as e:
            print("Konto:", e)


def details(c):
    """Alle einfachen Felder eines Kanals ausgeben (zur Kontrolle, welches Konto dahintersteckt)."""
    try:
        typ = mv.gql(c["_key"], '{ __type(name: "Channel") { fields { name type { kind ofType { kind } } } } }')["__type"]["fields"]
        felder = [f["name"] for f in typ if "SCALAR" in (f["type"]["kind"], (f["type"].get("ofType") or {}).get("kind"))
                  or "ENUM" in (f["type"]["kind"], (f["type"].get("ofType") or {}).get("kind"))]
        q = "query C($id: ChannelId!) { channel(input: { id: $id }) { " + " ".join(felder) + " } }"
        print("   ", mv.gql(c["_key"], q, {"id": c["id"]})["channel"])
    except Exception as e:
        print("    Details nicht abrufbar:", e)


def main():
    if os.environ.get("POST_ID"):
        return status(os.environ["POST_ID"].strip())
    mode = os.environ.get("MODE", "now")
    alle = [c for c in mv.buffer_channels() if c["service"] == "tiktok"]
    if mode == "liste":
        for c in alle:
            print(f"Konto {c['_account']}: {c['name']} / {c.get('displayName')} – {'getrennt' if c.get('isDisconnected') else 'verbunden'}")
            details(c)
        return
    url, text = os.environ["VIDEO_URL"].strip(), os.environ["TEXT"].strip()
    mv.THUMB_MS = int(float(os.environ.get("THUMB_SEK") or 3) * 1000)
    head = requests.head(url, timeout=30, allow_redirects=True)
    print(f"Video: HTTP {head.status_code}, {int(head.headers.get('content-length', 0)) / 1e6:.0f} MB")
    if not head.ok:
        sys.exit("Video-URL nicht erreichbar")
    ziel = os.environ.get("TIKTOK_KANAL", "zdt.social").strip().lstrip("@").lower()
    channels = [c for c in alle if not c.get("isDisconnected")
                and (not ziel or ziel in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@")))]
    if not channels:
        sys.exit(f"Kein verbundener TikTok-Kanal „{ziel or 'beliebig'}“ bei Buffer gefunden")
    if len(channels) > 1:  # nie dasselbe Video auf mehreren Kanälen (Wunsch des Nutzers vom 26.12.2026)
        sys.exit("Mehrere TikTok-Kanäle passen: bitte genau einen angeben (TIKTOK_KANAL)")
    for ch in channels:
        post = mv.create_post(ch, text, url, mode, dt.datetime.now(dt.timezone.utc), {})
        print(f"TikTok {ch.get('displayName') or ch['name']}: {post}")


if __name__ == "__main__":
    main()
