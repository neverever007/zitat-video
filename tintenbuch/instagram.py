"""Animationsvideos als Reel auf Instagram (Kanal von „Zitat des Tages“, über Buffer). Wunsch des Nutzers vom 27.12.2026.
Neue Folgen schickt posten.py selbst. Von Hand für eine schon erschienene Folge: python tintenbuch/instagram.py <ordner>
(Video aus dem Zwischenspeicher, liegt dort 14 Tage). Der Merker im Bucket tintenbuch verhindert doppelte Beiträge."""
import datetime as dt, json, os, sys
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import make_video as mv
BUCKET = "tintenbuch"; HIER = Path(__file__).resolve().parent


def kanal():
    konto3 = (os.environ.get("BUFFER_API_KEY_3") or "").strip()      # Konto 3 trägt nur die TikTok-Kanäle
    c = [c for c in mv.buffer_channels() if c["service"] == "instagram" and not c.get("isDisconnected") and c["_key"] != konto3]
    if len(c) != 1: raise RuntimeError(f"Instagram-Kanal nicht eindeutig: {[x.get('name') for x in c]}")
    return c[0]


def senden(name, M, due=None):
    """Das schon hochgeladene Video <name>.mp4 als Reel einplanen; ohne due sofort"""
    c = kanal(); mv.THUMB_MS = int(M["bild_sekunde"] * 1000)
    p = mv.create_post(c, M.get("instagram") or M["tiktok"], f"{mv.sb_url()}/storage/v1/object/public/{BUCKET}/{name}.mp4", "scheduled" if due else "now", due or dt.datetime.now(dt.timezone.utc), {})
    return {"buffer": p["id"], "kanal": c.get("name"), "zeit": p.get("dueAt") or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}


if __name__ == "__main__":
    n = Path(sys.argv[1]).name; M = json.load(open(HIER / n / "video.json", encoding="utf8")); SB = f"{mv.sb_url()}/storage/v1/object"
    r = requests.get(f"{SB}/{BUCKET}/{n}.json", headers=mv.sb_headers(), timeout=30)
    if not r.ok: sys.exit(f"Merker nicht lesbar ({r.status_code}), Abbruch, damit nichts doppelt gepostet wird")
    d = r.json()
    if "instagram" in d: sys.exit(print("Schon erledigt:", d["instagram"]))
    if not requests.head(f"{SB}/public/{BUCKET}/{n}.mp4", timeout=30).ok: sys.exit("Video liegt nicht mehr im Zwischenspeicher")
    def merke(v): d["instagram"] = v; mv.check(requests.post(f"{SB}/{BUCKET}/{n}.json", headers=mv.sb_headers({"Content-Type": "application/json", "x-upsert": "true"}), data=json.dumps(d, ensure_ascii=False).encode(), timeout=60), "Merker")
    merke("begonnen")
    try: e = senden(n, M)
    except Exception as x: merke(f"Fehler, vor einem neuen Versuch prüfen: {str(x)[:200]}"); sys.exit(f"✗ {x}")
    merke(e); print("✓ instagram:", e)
