"""
Social-Media-Statistiken aus Buffer ins Admin-Dashboard holen (wortdestages.eu/admin).

Liest alle veröffentlichten Beiträge der letzten 45 Tage aus allen Buffer-Konten, deren Schlüssel gesetzt sind,
samt Kennzahlen (Aufrufe, Reichweite, Likes, Kommentare, Shares …) und schreibt sie in die Tabelle social_metrics.
Läuft täglich, weil die Zahlen eines Beitrags noch Tage nach dem Posten wachsen.

Umgebungsvariablen:
  BUFFER_API_KEY, BUFFER_API_KEY_2              Buffer-Konten
  SUPABASE_URL, SUPABASE_SERVICE_KEY            (oder SUPABASE_SERVICE_ROLE_KEY)
  APP                                           zitat | wort – Beiträge, deren Kanalname eindeutig zur anderen App gehört, werden übersprungen
"""

import datetime as dt
import os
import sys
from zoneinfo import ZoneInfo

import requests

API = "https://api.buffer.com"
DAYS = 45
BERLIN = ZoneInfo("Europe/Berlin")
APP = (os.environ.get("APP") or "zitat").strip().lower()
OTHER = {"zitat": "wort", "wort": "zitat"}[APP]
PLATFORM = {"twitter": "x"}

POSTS = """query P($org: OrganizationId!, $after: String) {
  posts(input: { organizationId: $org, filter: { status: [sent] } }, first: 50, after: $after) {
    edges { node { id channelId channelService text sentAt externalLink metricsUpdatedAt metrics { type value } } }
    pageInfo { hasNextPage endCursor }
  }
}"""


LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


def upload_log():
    """Protokoll in Supabase Storage ablegen (logs/social-metrics-<app>.txt), lesbar ohne GitHub-Zugang."""
    try:
        skey = (os.environ.get("SUPABASE_SERVICE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
        h = {"apikey": skey, "Content-Type": "text/plain", "x-upsert": "true"}
        if skey.startswith("eyJ"):
            h["Authorization"] = f"Bearer {skey}"
        requests.post(f"{os.environ['SUPABASE_URL'].rstrip('/')}/storage/v1/object/social-videos/logs/social-metrics-{APP}.txt",
                      headers=h, data="\n".join(LOG).encode("utf-8"), timeout=30)
    except Exception:
        pass



def gql(key, q, v=None):
    r = requests.post(API, json={"query": q, "variables": v or {}},
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, timeout=60)
    data = r.json()
    if data.get("errors"):
        raise RuntimeError("; ".join(e.get("message", "") for e in data["errors"]))
    return data["data"]


def metric(ms, *types):
    for t in types:
        for m in ms:
            if m["type"] == t:
                return m["value"]
    return None


def collect(key, n):
    rows = []
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=DAYS)
    orgs = gql(key, "{ account { organizations { id } } }")["account"]["organizations"]
    for org in orgs:
        chans = gql(key, """query C($org: OrganizationId!) { channels(input: { organizationId: $org }) { id name displayName service } }""",
                    {"org": org["id"]})["channels"]
        names = {c["id"]: (c.get("displayName") or c.get("name") or "") for c in chans}
        for c in chans:
            log(f"  Konto {n} · Kanal {c['service']}: displayName='{c.get('displayName')}' name='{c.get('name')}'")
        after, pages = None, 0
        while pages < 40:
            pages += 1
            res = gql(key, POSTS, {"org": org["id"], "after": after})["posts"]
            for e in res["edges"]:
                p = e["node"]
                if not p.get("sentAt"):
                    continue
                sent = dt.datetime.fromisoformat(p["sentAt"].replace("Z", "+00:00"))
                if sent < since:
                    continue  # Reihenfolge der API ist nicht garantiert – ältere einfach überspringen
                cname = names.get(p["channelId"], "")
                if OTHER in cname.lower() and APP not in cname.lower():
                    continue  # Kanal gehört eindeutig zur anderen App
                ms = p.get("metrics") or []
                rows.append({
                    "post_id": p["id"],
                    "platform": PLATFORM.get(p["channelService"], p["channelService"]),
                    "channel_name": cname,
                    "sent_at": p["sentAt"],
                    "day": sent.astimezone(BERLIN).date().isoformat(),
                    "link": p.get("externalLink"),
                    "text_snippet": (p.get("text") or "")[:160],
                    "views": metric(ms, "views", "viewers", "impressions"),  # X, Facebook, Pinterest liefern nur Impressionen
                    "reach": metric(ms, "reach"),
                    "impressions": metric(ms, "impressions"),
                    "likes": metric(ms, "likes", "reactions"),
                    "comments": metric(ms, "comments"),
                    "shares": metric(ms, "shares", "reposts"),
                    "saves": metric(ms, "saves"),
                    "clicks": metric(ms, "clicks"),
                    "follows": metric(ms, "follows"),
                    "watch_time_min": metric(ms, "totalTimeWatched"),
                    "avg_watch_sec": metric(ms, "averageTimeWatched"),
                    "eng_rate": metric(ms, "engagementRate"),
                    "metrics": ms,
                    "metrics_updated_at": p.get("metricsUpdatedAt"),
                })
            info = res.get("pageInfo") or {}
            if not info.get("hasNextPage"):
                break
            after = info.get("endCursor")
    from collections import Counter
    types = {}
    for r in rows:
        for m in r["metrics"]:
            t = types.setdefault(r["platform"], {})
            t[m["type"]] = t.get(m["type"], 0) + (m["value"] or 0)
    for pl, t in sorted(types.items()):
        log(f"  Kennzahlen {pl}: " + ", ".join(f"{k}={round(v, 1)}" for k, v in sorted(t.items())))
    per_day = Counter((r["platform"], r["day"]) for r in rows)
    doubles = sorted((pl, d, k) for (pl, d), k in per_day.items() if k > 1)
    for pl, d, k in doubles:
        log(f"  Mehrfach gepostet: {pl} am {d} – {k} Beiträge")
    for (pl, cn), k in sorted(Counter((r["platform"], r["channel_name"]) for r in rows).items()):
        log(f"  übernommen: {pl} '{cn}' – {k} Beiträge")
    log(f"Buffer-Konto {n}: {len(rows)} Beiträge")
    return rows


def main():
    keys = [k for k in (os.environ.get("BUFFER_API_KEY"), os.environ.get("BUFFER_API_KEY_2")) if k and k.strip()]
    rows = {}
    for n, key in enumerate(keys, start=1):
        try:
            for r in collect(key.strip(), n):
                rows[r["post_id"]] = r
        except Exception as e:
            log(f"Buffer-Konto {n} fehlgeschlagen: {e}")
    if not rows:
        log("Keine Beiträge gefunden.")
        return
    skey = (os.environ.get("SUPABASE_SERVICE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
    headers = {"apikey": skey, "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates"}
    if skey.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {skey}"
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    body = [{**r, "app": APP, "updated_at": now} for r in rows.values()]
    res = requests.post(f"{os.environ['SUPABASE_URL'].rstrip('/')}/rest/v1/social_metrics", headers=headers, json=body, timeout=60)
    if not res.ok:
        raise SystemExit(f"Speichern fehlgeschlagen: HTTP {res.status_code} {res.text[:300]}")
    log(f"{len(body)} Beiträge gespeichert.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        if e.code not in (None, 0):
            log(str(e.code))
        upload_log()
        raise
    except Exception as e:
        log("Fehler:", e)
        upload_log()
        sys.exit(1)
    upload_log()
