"""Ein einzelnes fertiges Video (z. B. ein Erkunden-Video) über Buffer auf TikTok veröffentlichen.

Umgebung: BUFFER_API_KEY_2 (Konto mit TikTok), VIDEO_URL, TEXT, MODE (now | draft), THUMB_SEK (optional)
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


def main():
    if os.environ.get("POST_ID"):
        return status(os.environ["POST_ID"].strip())
    url, text, mode = os.environ["VIDEO_URL"].strip(), os.environ["TEXT"].strip(), os.environ.get("MODE", "now")
    mv.THUMB_MS = int(float(os.environ.get("THUMB_SEK") or 3) * 1000)
    head = requests.head(url, timeout=30, allow_redirects=True)
    print(f"Video: HTTP {head.status_code}, {int(head.headers.get('content-length', 0)) / 1e6:.0f} MB")
    if not head.ok:
        sys.exit("Video-URL nicht erreichbar")
    channels = [c for c in mv.buffer_channels() if c["service"] == "tiktok" and not c.get("isDisconnected")]
    if not channels:
        sys.exit("Kein verbundener TikTok-Kanal bei Buffer gefunden")
    for ch in channels:
        post = mv.create_post(ch, text, url, mode, dt.datetime.now(dt.timezone.utc), {})
        print(f"TikTok {ch.get('displayName') or ch['name']}: {post}")


if __name__ == "__main__":
    main()
