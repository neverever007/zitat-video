"""
Social-Media-Statistiken aus Buffer ins Admin-Dashboard holen (wortdestages.eu/admin).

Liest alle veröffentlichten Beiträge aus allen Buffer-Konten, deren Schlüssel gesetzt sind,
samt Kennzahlen (Aufrufe, Reichweite, Likes, Kommentare, Shares …) und schreibt sie in die Tabelle social_metrics.
Läuft täglich, weil die Zahlen eines Beitrags noch Tage nach dem Posten wachsen.

Umgebungsvariablen:
  BUFFER_API_KEY, BUFFER_API_KEY_2, _3          Buffer-Konten
  SUPABASE_URL, SUPABASE_SERVICE_KEY            (oder SUPABASE_SERVICE_ROLE_KEY)
  APP                                           zitat | wort – Beiträge, deren Kanalname eindeutig zur anderen App gehört, werden übersprungen
  YOUTUBE_CHANNEL_ID                            optional: Kanal, dessen Videos nicht über Buffer laufen – Aufrufe und Likes
                                                kommen dann aus dem öffentlichen Kanal-Feed (ohne API, nur die neuesten 15 Videos)
"""

import datetime as dt
import os
import re
import sys
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

import requests

API = "https://api.buffer.com"
BERLIN = ZoneInfo("Europe/Berlin")
APP = (os.environ.get("APP") or "zitat").strip().lower()
OTHER = {"zitat": "wort", "wort": "zitat"}[APP]
PLATFORM = {"twitter": "x"}
# TikTok-Kanäle ohne tägliches Zitat – eigene Spalte im Dashboard (admin.js: PLATFORM_NAMES, NOT_DAILY)
TIKTOK_EXTRA = {"zdt.social": "tiktok-videos", "zitatdestages.animation": "tiktok-animation"}
# Zitat-Kanäle, die nur am Buffer-Konto von Wort des Tages hängen: Der Wort-Lauf speichert sie mit app = zitat in seiner
# Datenbank, das Dashboard holt sie von dort dazu.
MITNEHMEN = {"wort": {"zdt.social"}}.get(APP, set())


def owner(cname: str):
    """Zu welcher App ein Kanal gehört: zitat/zdt… → zitat, wort/wdt… → wort, sonst unbekannt (beide)."""
    c = (cname or "").lower().lstrip("@")
    if "zitat" in c or c.startswith("zdt"):
        return "zitat"
    if "wort" in c or c.startswith("wdt"):
        return "wort"
    return None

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
    orgs = gql(key, "{ account { organizations { id } } }")["account"]["organizations"]
    for org in orgs:
        chans = gql(key, """query C($org: OrganizationId!) { channels(input: { organizationId: $org }) { id name displayName service } }""",
                    {"org": org["id"]})["channels"]
        names = {c["id"]: (c.get("displayName") or c.get("name") or "") for c in chans}
        for c in chans:
            log(f"  Konto {n} · Kanal {c['service']}: displayName='{c.get('displayName')}' name='{c.get('name')}'")
        after, pages = None, 0
        while pages < 200:
            pages += 1
            res = gql(key, POSTS, {"org": org["id"], "after": after})["posts"]
            for e in res["edges"]:
                p = e["node"]
                if not p.get("sentAt"):
                    continue
                sent = dt.datetime.fromisoformat(p["sentAt"].replace("Z", "+00:00"))
                cname = names.get(p["channelId"], "")
                kanal = cname.lower().lstrip("@")
                app = owner(cname) or APP
                if app == OTHER and kanal not in MITNEHMEN:
                    continue  # Kanal gehört eindeutig zur anderen App
                if kanal == "zitatdestages.animation" and "Wort des Tages:" in (p.get("text") or ""):
                    continue  # hieß bis Dezember 2026 @wortdestagesde – die alten Beiträge stehen schon bei Wort des Tages
                ms = p.get("metrics") or []
                rows.append({
                    "post_id": p["id"],
                    "app": app,
                    "platform": TIKTOK_EXTRA[kanal] if p["channelService"] == "tiktok" and app == "zitat" and kanal in TIKTOK_EXTRA
                                else PLATFORM.get(p["channelService"], p["channelService"]),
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
        linked = [r["link"] for r in rows if r["platform"] == pl and r["link"]]
        log(f"  übernommen: {pl} '{cn}' – {k} Beiträge, {len(linked)} mit Link" + (f", z. B. {linked[0]}" if linked else ""))
    log(f"Buffer-Konto {n}: {len(rows)} Beiträge")
    return rows


def youtube_feed(channel_id):
    """Aufrufe und Likes der neuesten Videos aus dem öffentlichen Kanal-Feed – ohne API-Schlüssel."""
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}
    r = requests.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}", timeout=30,
                     headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "de-DE"})
    r.raise_for_status()
    rows = []
    for e in ET.fromstring(r.content).findall("a:entry", ns):
        vid = e.findtext("yt:videoId", namespaces=ns)
        published = e.findtext("a:published", namespaces=ns)
        stats = e.find("m:group/m:community/m:statistics", ns)
        rating = e.find("m:group/m:community/m:starRating", ns)
        if not vid or not published:
            continue
        sent = dt.datetime.fromisoformat(published)
        views = int(stats.get("views")) if stats is not None else None
        likes = int(rating.get("count")) if rating is not None else None
        title = re.sub(r"\s*#Shorts\s*$", "", e.findtext("a:title", "", ns))
        rows.append({
            "post_id": f"yt:{vid}", "platform": "youtube", "channel_name": "YouTube-Feed",
            "sent_at": sent.astimezone(dt.timezone.utc).isoformat(), "day": sent.astimezone(BERLIN).date().isoformat(),
            "link": f"https://www.youtube.com/shorts/{vid}", "text_snippet": title[:160],
            "views": views, "reach": None, "impressions": None, "likes": likes, "comments": None, "shares": None,
            "saves": None, "clicks": None, "follows": None, "watch_time_min": None, "avg_watch_sec": None,
            "eng_rate": None, "metrics": [{"type": "views", "value": views}, {"type": "likes", "value": likes}],
            "metrics_updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        })
    log(f"YouTube-Feed: {len(rows)} Videos, {sum(r['views'] or 0 for r in rows)} Aufrufe")
    return rows


def youtube_app_kanal():
    """Alle Videos des App-Kanals @zitatdestages-app über die YouTube-API (eigene Spalte, nicht täglich)."""
    env = lambda n: (os.environ.get(f"YOUTUBE_APP_{n}") or "").strip()
    if not env("REFRESH_TOKEN"):
        return []
    r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": env("CLIENT_ID"), "client_secret": env("CLIENT_SECRET"),
        "refresh_token": env("REFRESH_TOKEN"), "grant_type": "refresh_token"})
    r.raise_for_status()
    h = {"Authorization": f"Bearer {r.json()['access_token']}"}

    def yt(pfad, **p):
        a = requests.get(f"https://www.googleapis.com/youtube/v3/{pfad}", params=p, headers=h, timeout=30)
        a.raise_for_status()
        return a.json()

    liste = yt("channels", part="contentDetails", mine="true")["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, seite = [], None
    while True:
        a = yt("playlistItems", part="contentDetails", playlistId=liste, maxResults=50, **({"pageToken": seite} if seite else {}))
        ids += [i["contentDetails"]["videoId"] for i in a["items"]]
        seite = a.get("nextPageToken")
        if not seite:
            break
    rows, zahl = [], lambda s, k: int(s[k]) if k in s else None
    for i in range(0, len(ids), 50):
        for v in yt("videos", part="snippet,statistics", id=",".join(ids[i:i + 50]))["items"]:
            s, sent = v["statistics"], dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
            views, likes, comments = zahl(s, "viewCount"), zahl(s, "likeCount"), zahl(s, "commentCount")
            rows.append({
                "post_id": f"yt:{v['id']}", "platform": "youtube-videos", "channel_name": "zitatdestages-app",
                "sent_at": sent.isoformat(), "day": sent.astimezone(BERLIN).date().isoformat(),
                "link": f"https://www.youtube.com/watch?v={v['id']}", "text_snippet": v["snippet"]["title"][:160],
                "views": views, "reach": None, "impressions": None, "likes": likes, "comments": comments, "shares": None,
                "saves": None, "clicks": None, "follows": None, "watch_time_min": None, "avg_watch_sec": None, "eng_rate": None,
                "metrics": [{"type": "views", "value": views}, {"type": "likes", "value": likes}, {"type": "comments", "value": comments}],
                "metrics_updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            })
    log(f"YouTube App-Kanal: {len(rows)} Videos, {sum(r['views'] or 0 for r in rows)} Aufrufe")
    return rows


def main():
    keys = [k for k in (os.environ.get("BUFFER_API_KEY"), os.environ.get("BUFFER_API_KEY_2"), os.environ.get("BUFFER_API_KEY_3"),
                              os.environ.get("BUFFER_API_KEY_4")) if k and k.strip()]
    rows = {}
    for n, key in enumerate(keys, start=1):
        try:
            for r in collect(key.strip(), n):
                rows[r["post_id"]] = r
        except Exception as e:
            log(f"Buffer-Konto {n} fehlgeschlagen: {e}")
    yt = (os.environ.get("YOUTUBE_CHANNEL_ID") or "").strip()
    if yt:
        try:
            for r in youtube_feed(yt):
                vid = r["post_id"][3:]
                # Video schon über Buffer erfasst? Dann nur dessen Zahlen ergänzen (Buffer liefert oft keine)
                same = next((b for b in rows.values() if b["platform"] == "youtube" and vid in (b.get("link") or "")), None)
                if same:
                    for k in ("views", "likes"):
                        if r[k] is not None and r[k] > (same[k] or 0):
                            same[k] = r[k]
                else:
                    rows[r["post_id"]] = r
        except Exception as e:
            log(f"YouTube-Feed fehlgeschlagen: {e}")
    try:
        rows.update({r["post_id"]: r for r in youtube_app_kanal()})
    except Exception as e:
        log(f"YouTube App-Kanal fehlgeschlagen: {e}")
    if not rows:
        log("Keine Beiträge gefunden.")
        return
    skey = (os.environ.get("SUPABASE_SERVICE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
    headers = {"apikey": skey, "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates"}
    if skey.startswith("eyJ"):
        headers["Authorization"] = f"Bearer {skey}"
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    body = [{"app": APP, **r, "updated_at": now} for r in rows.values()]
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
