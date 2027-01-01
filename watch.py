"""
Wächter: prüft einmal am Vormittag, ob alles läuft, und schlägt Alarm.

Bei einem Problem endet der Lauf mit Fehler – GitHub schickt dann automatisch eine E-Mail.
Geprüft wird:
  - Social Media heute: gibt es Einträge, und ist keiner fehlgeschlagen?
  - Mehrfach gepostet: gestern mehr Beiträge auf einer Plattform als geplant (siehe GEPLANT)?
  - Planung: sind die nächsten 7 Tage geplant?

Umgebungsvariablen:
  APP                                    zitat | wort
  SUPABASE_URL, SUPABASE_SERVICE_KEY     (oder SUPABASE_SERVICE_ROLE_KEY)
"""

import datetime as dt
import os
import sys
from collections import Counter
from zoneinfo import ZoneInfo

import requests

APP = (os.environ.get("APP") or "zitat").strip().lower()
NAME = {"zitat": "Zitat des Tages", "wort": "Wort des Tages"}[APP]
PLAN_DAYS = 7
TODAY = dt.datetime.now(ZoneInfo("Europe/Berlin")).date()
URL = os.environ["SUPABASE_URL"].rstrip("/")
KEY = (os.environ.get("SUPABASE_SERVICE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
HEADERS = {"apikey": KEY}
if KEY.startswith("eyJ"):
    HEADERS["Authorization"] = f"Bearer {KEY}"
NAMES = {"x": "X", "youtube": "YouTube", "tiktok": "TikTok", "instagram": "Instagram", "facebook": "Facebook",
         "threads": "Threads", "pinterest": "Pinterest"}

# Geplante Beiträge pro Tag, sonst 1. Erst darüber gibt es Alarm.
# instagram, facebook, threads, x: Zitat + 3 Animationen, tiktok: Zitat-Video + Foto, *-animation/-videos: 3 Animationen
GEPLANT = {"zitat": {"instagram": 4, "tiktok": 2, "tiktok-animation": 3, "youtube-videos": 3,
                     "facebook": 4, "threads": 4, "x": 4}, "wort": {}}[APP]

LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


def get(path):
    r = requests.get(f"{URL}/rest/v1/{path}", headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def check_social():
    rows = get(f"social_posts?select=platform,status,message&day=eq.{TODAY}")
    if not rows:
        return [f"Heute wurde noch nichts gepostet (kein Eintrag für {TODAY:%d.%m.})."]
    bad = [r for r in rows if r["status"] in ("failed", "skipped")]
    for r in rows:
        log(f"  {r['platform']}: {r['status']}")
    return [f"{NAMES.get(r['platform'], r['platform'])}: nicht gepostet" + (f" – {r['message']}" if r.get("message") else "")
            for r in bad]


def check_duplicates():
    day = TODAY - dt.timedelta(days=1)
    rows = get(f"social_metrics?select=platform&app=eq.{APP}&day=eq.{day}")
    return [f"{NAMES.get(pl, pl)}: am {day:%d.%m.} {n}× gepostet, geplant {GEPLANT.get(pl, 1)}×" for pl, n in sorted(Counter(r["platform"] for r in rows).items()) if n > GEPLANT.get(pl, 1)]


def check_plan():
    until = TODAY + dt.timedelta(days=PLAN_DAYS)
    if APP == "zitat":
        days = {r["day"] for r in get(f"quote_schedule?select=day&day=gt.{TODAY}&day=lte.{until}")}
    else:
        days = {r["datum"] for r in get(f"words?select=datum&datum=gt.{TODAY}&datum=lte.{until}")}
    missing = [d for d in (TODAY + dt.timedelta(days=i) for i in range(1, PLAN_DAYS + 1)) if d.isoformat() not in days]
    log(f"  Planung: {PLAN_DAYS - len(missing)} von {PLAN_DAYS} Tagen geplant")
    if not missing:
        return []
    hint = " (die App wählt dann selbst ein Zitat)" if APP == "zitat" else ""
    return [f"Planung: {len(missing)} der nächsten {PLAN_DAYS} Tage ohne {'Zitat' if APP == 'zitat' else 'Wort'}, "
            f"zuerst am {missing[0]:%d.%m.}{hint}"]


def upload_log():
    try:
        h = {**HEADERS, "Content-Type": "text/plain", "x-upsert": "true"}
        requests.post(f"{URL}/storage/v1/object/social-videos/logs/watch-{APP}.txt", headers=h,
                      data="\n".join(LOG).encode("utf-8"), timeout=30)
    except Exception:
        pass


def main():
    log(f"Wächter {NAME} – {TODAY:%d.%m.%Y}")
    problems = []
    for name, check in (("Social Media", check_social), ("Mehrfach gepostet", check_duplicates), ("Planung", check_plan)):
        log(name)
        try:
            problems += check()
        except Exception as e:
            problems.append(f"{name}: Prüfung fehlgeschlagen ({e})")
    if problems:
        log("")
        log(f"⚠ {NAME}: {len(problems)} Problem(e)")
        for p in problems:
            log(f"  - {p}")
            print(f"::error title={NAME}::{p}", flush=True)
        upload_log()
        sys.exit(1)
    log("Alles in Ordnung.")
    upload_log()


if __name__ == "__main__":
    main()
