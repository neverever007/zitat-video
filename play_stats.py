"""
Google-Play-Statistiken beider Apps ins Admin-Dashboard holen.

Die Play Console legt täglich CSV-Berichte (Installationen, Bewertungen) in einen Google-Cloud-Speicher.
Dieses Skript liest die Berichte des aktuellen und des Vormonats und schreibt sie in die Tabelle
play_stats im Supabase-Projekt "Zitat des Tages" (wird unter wortdestages.eu/admin angezeigt).

Umgebungsvariablen (GitHub Secrets):
  GOOGLE_PLAY_SA_JSON   Schlüssel (JSON) eines Google-Dienstkontos mit Zugriff auf die Play-Console-Berichte
  PLAY_REPORTS_BUCKET   Name des Berichts-Speichers, z. B. pubsite_prod_rev_01234567890123456789
  SUPABASE_URL, SUPABASE_SERVICE_KEY
"""

import csv
import datetime as dt
import io
import json
import os
import sys
import urllib.parse

import requests

PACKAGES = ["zitat.des.tages", "wort.des.tages"]


def log(*a):
    print(*a, flush=True)


def gcs_session():
    from google.oauth2 import service_account
    from google.auth.transport.requests import AuthorizedSession
    info = json.loads(os.environ["GOOGLE_PLAY_SA_JSON"])
    creds = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/devstorage.read_only"])
    return AuthorizedSession(creds)


def read_csv(session, bucket: str, name: str):
    """Bericht laden (die Play Console speichert ihn als UTF-16). None, wenn es ihn (noch) nicht gibt."""
    url = f"https://storage.googleapis.com/storage/v1/b/{bucket}/o/{urllib.parse.quote(name, safe='')}?alt=media"
    r = session.get(url, timeout=60)
    if r.status_code == 404:
        return None
    if r.status_code == 403:
        raise SystemExit("Kein Zugriff auf die Berichte – ist das Dienstkonto in der Play Console freigegeben?")
    r.raise_for_status()
    raw = r.content
    for enc in ("utf-16", "utf-8-sig"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    return list(csv.DictReader(io.StringIO(text)))


def col(row: dict, *names):
    """Spalte über (Teil-)Namen finden – Google ändert die Überschriften gelegentlich leicht."""
    keys = {k.strip().lower(): k for k in row.keys() if k}
    for n in names:
        for low, k in keys.items():
            if low == n.lower():
                return row[k]
    for n in names:
        for low, k in keys.items():
            if n.lower() in low:
                return row[k]
    return None


def num(v, cast=int):
    if v is None or str(v).strip() in ("", "-"):
        return None
    try:
        return cast(float(str(v).replace(",", "")))
    except ValueError:
        return None


def months(today: dt.date):
    first = today.replace(day=1)
    prev = (first - dt.timedelta(days=1)).replace(day=1)
    return [prev.strftime("%Y%m"), first.strftime("%Y%m")]


def main():
    if not os.environ.get("GOOGLE_PLAY_SA_JSON") or not os.environ.get("PLAY_REPORTS_BUCKET"):
        log("Google-Play-Zugang noch nicht eingerichtet (Secrets GOOGLE_PLAY_SA_JSON / PLAY_REPORTS_BUCKET fehlen) – übersprungen.")
        return
    bucket = os.environ["PLAY_REPORTS_BUCKET"].strip().removeprefix("gs://").split("/")[0]
    session = gcs_session()
    rows = {}

    for pkg in PACKAGES:
        for ym in months(dt.date.today()):
            installs = read_csv(session, bucket, f"stats/installs/installs_{pkg}_{ym}_overview.csv")
            if installs is None:
                log(f"{pkg} {ym}: noch kein Installationsbericht")
            for r in installs or []:
                day = col(r, "Date")
                if not day:
                    continue
                key = (day, pkg)
                rows.setdefault(key, {"day": day, "package": pkg})
                rows[key].update({
                    "daily_user_installs": num(col(r, "Daily User Installs")),
                    "daily_user_uninstalls": num(col(r, "Daily User Uninstalls")),
                    "active_device_installs": num(col(r, "Active Device Installs")),
                    "total_user_installs": num(col(r, "Total User Installs")),
                })
            ratings = read_csv(session, bucket, f"stats/ratings/ratings_{pkg}_{ym}_overview.csv")
            for r in ratings or []:
                day = col(r, "Date")
                if not day:
                    continue
                key = (day, pkg)
                rows.setdefault(key, {"day": day, "package": pkg})
                rows[key].update({
                    "daily_avg_rating": num(col(r, "Daily Average Rating"), float),
                    "total_avg_rating": num(col(r, "Total Average Rating"), float),
                })

    if not rows:
        log("Keine Berichte gefunden. Google legt sie erst 1–2 Tage nach der Freigabe an.")
        return

    fields = ["daily_user_installs", "daily_user_uninstalls", "active_device_installs", "total_user_installs",
              "daily_avg_rating", "total_avg_rating"]
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    body = [{"day": r["day"], "package": r["package"], "updated_at": now, **{f: r.get(f) for f in fields}}
            for r in rows.values()]
    key = os.environ["SUPABASE_SERVICE_KEY"].strip()
    headers = {"apikey": key, "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates"}
    if key.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {key}"
    res = requests.post(f"{os.environ['SUPABASE_URL'].rstrip('/')}/rest/v1/play_stats", headers=headers,
                        json=body, timeout=60)
    if not res.ok:
        raise SystemExit(f"Speichern fehlgeschlagen: HTTP {res.status_code} {res.text[:300]}")
    log(f"{len(body)} Tageswerte gespeichert ({', '.join(PACKAGES)}).")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        log("Fehler:", e)
        sys.exit(1)
