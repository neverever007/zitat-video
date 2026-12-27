"""Wort des Tages als gezeichneter Kurzfilm auf TikTok @wdt.social (Buffer-Konto 3), läuft in tiktok-wort.yml.

Derselbe Filmtyp wie das tägliche Zitat-Video auf TikTok (kurzfilm/film.py): Text nur aus der Datenbank, Stimme edge-tts, Musik selbst
berechnet (musik.py). Keine Texte von Claude, nichts von ElevenLabs (Wunsch des Nutzers vom 27.12.2026).
Das Foto des Tages kommt zusätzlich abends aus tagesfoto.py. Der Merker <tag>-wortfilm.json im Bucket tagesfoto wird VOR dem Posten
gesetzt, damit nie doppelt gepostet wird.
MODE = scheduled (Standard) | jetzt (von Hand: sofort posten, aber jeden Film nur einmal) | probe (nur bauen, nichts posten; TAGE = Tage)
     | pruefen (zeigt nur, welche TikTok-Kanäle heute schon etwas veröffentlicht haben)"""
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


def faellig_am(day, jetzt):
    """Mittags ab 11:40 Uhr. Startet GitHub zu spät: gleich danach, aber mit Abstand zum Foto (17:30 bis 18:30 Uhr)"""
    r = random.Random(f"wort-{day}")
    f = max(dt.datetime(day.year, day.month, day.day, 11, 40, tzinfo=mv.BERLIN) + dt.timedelta(minutes=r.randint(0, 90)), jetzt + dt.timedelta(minutes=12))
    if f.hour * 60 + f.minute >= 16 * 60 + 15:
        f = max(f, dt.datetime(day.year, day.month, day.day, 20, 0, tzinfo=mv.BERLIN) + dt.timedelta(minutes=r.randint(0, 25)))
    return f


def bauen(day):
    """(Video, Beschreibung, Vorschaubild in ms)"""
    import film
    return (*film.wort(*wort_laden(day), day), film.VORSCHAU_MS)


def aufraeumen(day):
    """Eigene Filme nach 3 Tagen löschen, Buffer braucht sie nur bis zum Posten"""
    alt = [f"{day - dt.timedelta(days=n)}-wort-tiktok.mp4" for n in range(3, 20)]
    requests.delete(f"{mv.sb_url()}/storage/v1/object/{mv.BUCKET}", headers=mv.sb_headers(), json={"prefixes": alt}, timeout=30)


def main():
    jetzt = dt.datetime.now(mv.BERLIN)
    day = jetzt.date()
    if os.environ.get("MODE") == "pruefen":      # nur nachsehen
        for c in mv.buffer_channels():
            if c["service"] == "tiktok":
                print(c.get("name"), "heute schon online:", heute_schon_online(c, day))
        return
    if os.environ.get("MODE") == "probe":
        for t in [dt.date.fromisoformat(x) for x in os.environ.get("TAGE", "").split()] or [day]:
            v, text, _ = bauen(t)
            print(f"{v.name}: {v.stat().st_size / 1e6:.1f} MB\n{text}\n", flush=True)
        return
    sofort = os.environ.get("MODE") == "jetzt"
    if jetzt.hour >= 22 and not sofort:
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
    video, text, mv.THUMB_MS = bauen(day)
    mv.ensure_bucket()
    url = mv.upload(video, video.name, "video/mp4")
    jetzt = dt.datetime.now(mv.BERLIN)           # das Rechnen dauert einige Minuten
    faellig = jetzt + dt.timedelta(minutes=3) if sofort else faellig_am(day, jetzt)
    tf.lege(name, json.dumps({"stand": "begonnen"}).encode(), "application/json")      # vorher vermerken: nie doppelt
    post = mv.create_post(kanal, text, url, "scheduled", faellig, {})
    tf.lege(name, json.dumps(post).encode(), "application/json")
    print("✓", KANAL, post)
    aufraeumen(day)


if __name__ == "__main__":
    main()
