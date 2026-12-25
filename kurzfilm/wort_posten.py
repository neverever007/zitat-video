"""Wort des Tages als gezeichneter Kurzfilm auf TikTok @wdt.social (Buffer-Konto 3), läuft in tiktok-wort.yml.

Das bisherige Wort-Video kommt aus einem anderen Projekt und geht nachts auf TikTok. Damit nie zwei Videos am selben Tag erscheinen,
postet dieses Skript nur, wenn auf @wdt.social heute noch kein Beitrag online ist. Sobald das alte Projekt TikTok auslässt,
übernimmt dieses Skript von selbst. Lässt sich das nicht prüfen, wird nichts gepostet.
MODE = scheduled (Standard) | jetzt (von Hand: sofort posten, auch wenn heute schon etwas online ist, aber jeden Film nur einmal) | pruefen (zeigt nur, welche TikTok-Kanäle heute schon etwas veröffentlicht haben)"""
import datetime as dt
import json
import os
import random
import re
import sys
from pathlib import Path

import requests

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import make_video as mv
import tagesfoto as tf      # Speicher und Merker (Bucket tagesfoto)

KANAL = "wdt.social"
HEUTE = """query P($org: OrganizationId!) {
  posts(input: { organizationId: $org, filter: { status: [sent] } }, first: 50) { edges { node { id channelId sentAt } } } }"""


def wort_laden(day):
    """(Wort des Tages, weitere Wörter für falsche Antworten) mit den öffentlichen Schlüsseln der Webseite"""
    r = requests.get(f"{mv.SITE_LINK}/config.js", timeout=30)
    r.raise_for_status()
    b = re.search(r"wort\s*:\s*\{(.*?)\}", r.text, re.S).group(1)
    url, key = (re.search(k + r"\s*:\s*[\"']([^\"']+)", b).group(1) for k in ("url", "key"))
    # nur vergangene Tage als falsche Antworten, damit kommende Wörter geheim bleiben
    r = requests.get(f"{url.rstrip('/')}/rest/v1/words", params=[("select", "*"), ("datum", f"lte.{day}"), ("datum", f"gte.{day - dt.timedelta(days=60)}")],
                     headers={"apikey": key, "Authorization": f"Bearer {key}"}, timeout=30)
    r.raise_for_status()
    alle = r.json()
    heute = next((w for w in alle if w["datum"] == str(day)), None)
    if not heute:
        raise RuntimeError(f"Kein Wort für {day} gefunden")
    return heute, sorted((w for w in alle if w is not heute), key=lambda w: w["datum"])


def heute_schon_online(kanal, day):
    key = kanal["_key"]
    for org in mv.gql(key, "{ account { organizations { id } } }")["account"]["organizations"]:
        for e in mv.gql(key, HEUTE, {"org": org["id"]})["posts"]["edges"]:
            n = e["node"]
            if n["channelId"] == kanal["id"] and n.get("sentAt") and dt.datetime.fromisoformat(n["sentAt"].replace("Z", "+00:00")).astimezone(mv.BERLIN).date() == day:
                return True
    return False


def main():
    import film
    jetzt = dt.datetime.now(mv.BERLIN)
    day = jetzt.date()
    if os.environ.get("MODE") == "pruefen":      # nur nachsehen
        for c in mv.buffer_channels():
            if c["service"] == "tiktok":
                print(c.get("name"), "heute schon online:", heute_schon_online(c, day))
        return
    sofort = os.environ.get("MODE") == "jetzt"
    if jetzt.hour >= 16 and not sofort:      # ab 17:30 Uhr folgt das Tagesfoto
        return print("Zu spät für heute, nichts gepostet")
    tf.eimer()
    name = f"{day}-wortfilm.json"
    fertig = tf.merker_lesen(name)
    if fertig:
        return print("Schon erledigt:", fertig)
    kanal = next((c for c in mv.buffer_channels() if c["service"] == "tiktok" and not c.get("isDisconnected")
                  and KANAL in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@"))), None)
    if not kanal:
        sys.exit(f"{KANAL} ist bei Buffer nicht verbunden")
    if not sofort and heute_schon_online(kanal, day):
        return print("Auf @wdt.social ist heute schon ein Beitrag online (altes Wort-Video), also kein zweiter")
    video, text = film.wort(*wort_laden(day), day)
    mv.ensure_bucket()
    url = mv.upload(video, video.name, "video/mp4")
    mv.THUMB_MS = film.VORSCHAU_MS
    faellig = max(dt.datetime(day.year, day.month, day.day, 11, 40, tzinfo=mv.BERLIN) + dt.timedelta(minutes=random.Random(f"wort-{day}").randint(0, 90)),
                  jetzt + dt.timedelta(minutes=12))
    if sofort:
        faellig = dt.datetime.now(mv.BERLIN) + dt.timedelta(minutes=3)
    tf.lege(name, json.dumps({"stand": "begonnen"}).encode(), "application/json")      # vorher vermerken: nie doppelt
    post = mv.create_post(kanal, text, url, "scheduled", faellig, {})
    tf.lege(name, json.dumps(post).encode(), "application/json")
    print("✓", KANAL, post)


if __name__ == "__main__":
    main()
