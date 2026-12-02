"""Vorlese-Aufnahmen (Seraphina) für alle bereits erschienenen Zitate nachträglich erstellen.

Liest die festen Zuordnungen aus quote_schedule (nur Tage bis heute – künftige Zitate würde der
öffentliche Speicher sonst verraten) und legt audio/<Tag>.mp3 an, genau wie app_audio() im
täglichen Lauf. Vorhandene Aufnahmen bleiben, außer OVERWRITE=ja.
"""
import asyncio
import datetime as dt
import os
import time
from zoneinfo import ZoneInfo

import requests

from make_video import APP_VOICE, BUCKET, OUT, _tts, sb_headers, sb_url, upload


def main():
    today = dt.datetime.now(ZoneInfo("Europe/Berlin")).date().isoformat()
    r = requests.get(f"{sb_url()}/rest/v1/quote_schedule",
                     params={"select": "day,quotes(text,author)", "day": f"lte.{today}", "order": "day"},
                     headers=sb_headers(), timeout=60)
    r.raise_for_status()
    days = [d for d in r.json() if d.get("quotes")]

    existing = set()
    lr = requests.post(f"{sb_url()}/storage/v1/object/list/{BUCKET}", headers=sb_headers(),
                       json={"prefix": "audio/", "limit": 5000}, timeout=60)
    if lr.ok:
        existing = {o["name"] for o in lr.json()}
    overwrite = os.environ.get("OVERWRITE", "nein").strip().lower() in ("ja", "yes", "true", "1")

    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "backfill.mp3"
    done = skipped = failed = 0
    for d in days:
        name = f"{d['day']}.mp3"
        if name in existing and not overwrite:
            skipped += 1
            continue
        q = d["quotes"]
        try:
            asyncio.run(_tts(f"{q['text']} … {q['author']}", p, APP_VOICE))
            upload(p, f"audio/{name}", "audio/mpeg")
            done += 1
            print("✓", d["day"], q["author"], flush=True)
        except BaseException as e:  # check() beendet mit SystemExit
            failed += 1
            print("✗", d["day"], q["author"], e, flush=True)
        time.sleep(0.5)

    print(f"Fertig: {done} erstellt, {skipped} vorhanden, {failed} fehlgeschlagen.")
    if failed and not done:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
