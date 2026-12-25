"""Tägliche Foto-Beiträge für TikTok über Buffer – zusätzlich zu den Videos.

  zdt.social.daily         Zitat des Tages (1 Bild)
  wdt.social               Wort des Tages (1 Bild)
  zitatdestages.animation  ein Beitrag mit beiden Bildern zum Wischen

Aufruf: python tagesfoto.py          Umgebung wie make_video.py, dazu
  MODE = draft (Standard: nur Entwürfe in Buffer) | scheduled (abends einplanen) | render (nur Bilder nach out/)
  DAY  = YYYY-MM-DD (Standard: heute in Berlin)
Bilder und Merker liegen im eigenen Bucket „tagesfoto“. Jeder Kanal wird VOR dem Anlegen vermerkt, damit nie doppelt
gepostet wird. Steht dort „begonnen“ oder „Fehler“, erst bei Buffer nachsehen, dann den Eintrag von Hand entfernen.
"""
import datetime as dt
import io
import json
import os
import random
import re
import sys

import requests
from PIL import Image, ImageDraw

import make_video as mv

BUCKET, W, H = "tagesfoto", mv.W, mv.H
# Kanal: (Bilder, früheste Uhrzeit). Zufällig bis 60 Minuten später, mit Abstand zu den Videos (Tintenbuch: 8, 13, 18 Uhr)
KANAELE = {"zdt.social.daily": (("zitat",), (17, 0)),
           "wdt.social": (("wort",), (17, 30)),
           "zitatdestages.animation": (("zitat", "wort"), (20, 0))}
CYAN, HELL, GRAU, KARTE = (34, 211, 216), (250, 250, 250), (163, 163, 163), (24, 25, 28)
WORT_FRAGEN = ["Kanntest du dieses Wort schon?", "Wann hast du es zuletzt benutzt?", "Wem würdest du dieses Wort schenken?",
               "Bilde einen Satz damit!", "Welches Wort fehlt dir im Alltag?"]


# ---------------------------------------------------------------- Daten und Bilder

def wort_laden(day):
    """Wort des Tages mit den öffentlichen Schlüsseln der Webseite (config.js)."""
    r = requests.get(f"{mv.SITE_LINK}/config.js", timeout=30)
    r.raise_for_status()
    block = re.search(r"wort\s*:\s*\{(.*?)\}", r.text, re.S).group(1)
    url, key = (re.search(k + r"\s*:\s*[\"']([^\"']+)", block).group(1) for k in ("url", "key"))
    r = requests.get(f"{url.rstrip('/')}/rest/v1/words", params={"select": "*", "datum": f"eq.{day}"},
                     headers={"apikey": key, "Authorization": f"Bearer {key}"}, timeout=30)
    r.raise_for_status()
    if not r.json():
        raise RuntimeError(f"Kein Wort für {day} gefunden")
    return r.json()[0]


def zitat_bild(q, day):
    mv.apply_palette(day)
    f = mv.Fonts()
    karte = mv.Card(q, day, f)
    img = mv.static_frame(karte, f, False, mv.pick(mv.QUESTIONS, day, "foto", 3)).convert("RGB")
    d = ImageDraw.Draw(img)
    for w, (x, y) in zip(karte.words, karte.positions):
        d.text((mv.CARD_X + x, mv.CARD_TOP + y), w, font=karte.q_font, fill=mv.CARD_TEXT)
    return img


def wort_bild(w, day):
    f = mv.Fonts()
    img = Image.new("RGB", (W, H), (9, 10, 12))
    d = ImageDraw.Draw(img)
    t = f.get(f.serif, 84)
    d.text(((W - t.getlength("Wort des Tages")) / 2, 118), "Wort des Tages", font=t, fill=HELL)
    d.rounded_rectangle([W / 2 - 60, 252, W / 2 + 60, 262], radius=5, fill=CYAN)
    x0, innen = mv.CARD_X + mv.PAD, mv.CARD_W - 2 * mv.PAD
    gross = next((s for s in range(132, 50, -2) if f.get(f.serif_bold, s).getlength(w["wort"]) <= innen), 50)
    syn = [s for s in (w.get("synonyme") or []) if s][:4]
    meta = "  ·  ".join(s for s in (w.get("lautschrift"), w.get("wortart")) if s)
    for k in range(54, 33, -2):  # größte Schrift, bei der alles in die Karte passt
        teile = [([w["wort"]], f.get(f.serif_bold, gross), HELL, 1.25, 24)]
        for text, schrift, farbe, abstand in ((meta, f.get(f.serif, 36), CYAN, 50),
                                              (w.get("definition"), f.get(f.serif, k), HELL, 54),
                                              (f"„{w['beispielsatz']}“" if w.get("beispielsatz") else "", f.get(f.serif, k - 8), GRAU, 54),
                                              ("Ähnlich: " + ", ".join(syn) if syn else "", f.get(f.sans, 36), CYAN, 0)):
            if text:
                teile.append(([" ".join(z) for z in mv.wrap_words(text.split(), schrift, innen)], schrift, farbe, 1.4, abstand))
        hoehe = 190 + sum(len(z) * s.size * lh + ab for z, s, _, lh, ab in teile) + 60
        if mv.CARD_TOP + hoehe <= mv.CARD_MAX_BOTTOM:
            break
    unten = mv.CARD_TOP + int(hoehe)
    d.rounded_rectangle([mv.CARD_X, mv.CARD_TOP, mv.CARD_X + mv.CARD_W, unten], radius=58, fill=KARTE, outline=(48, 50, 56), width=3)
    datum = f"{mv.WEEKDAYS[day.weekday()]}, {day.day}. {mv.MONTHS[day.month - 1]}"
    d.text((x0, mv.CARD_TOP + 58), datum, font=f.get(f.sans, 36), fill=GRAU)
    d.line([(x0, mv.CARD_TOP + 130), (x0 + innen, mv.CARD_TOP + 130)], fill=(56, 58, 64), width=3)
    y = mv.CARD_TOP + 165
    for zeilen, schrift, farbe, lh, abstand in teile:
        for z in zeilen:
            d.text((x0, y), z, font=schrift, fill=farbe)
            y += schrift.size * lh
        y += abstand
    frage = mv.store_hint(f, mv.pick(WORT_FRAGEN, day, "wort", 2))
    img.paste(frage, ((W - frage.width) // 2, min(unten + 64, H - frage.height - 320)), frage)
    return img


def texte(q, w, day):
    zitat = mv.caption(q, "tiktok", day) if q else ""
    wort = (f"📖 {w['wort']}: {w.get('definition') or ''}\n\n{mv.pick(WORT_FRAGEN, day, 'wort', 2)}\n\n"
            "#wortdestages #deutsch #wortschatz") if w else ""
    beide = (f"„{' '.join(q['text'].split())}“\n— {q['author'].strip()}\n\n📖 Wort des Tages: {w['wort']}\n"
             "Wisch weiter für die Bedeutung.\n\n#zitate #wortschatz #deutsch") if q and w else ""
    return {("zitat",): zitat, ("wort",): wort, ("zitat", "wort"): beide}


# ---------------------------------------------------------------- Speicher und Buffer

def sb(methode, pfad, **k):
    extra = k.pop("kopf", None)
    return requests.request(methode, f"{mv.sb_url()}/storage/v1/{pfad}", headers=mv.sb_headers(extra), timeout=60, **k)


def lege(name, daten, typ):
    mv.check(sb("POST", f"object/{BUCKET}/{name}", data=daten,
                kopf={"Content-Type": typ, "x-upsert": "true", "Cache-Control": "max-age=300"}), f"Hochladen von {name}")
    return f"{mv.sb_url()}/storage/v1/object/public/{BUCKET}/{name}"


def eimer():
    if not sb("GET", f"bucket/{BUCKET}").ok:
        mv.check(sb("POST", "bucket", json={"id": BUCKET, "name": BUCKET, "public": True, "file_size_limit": 10485760,
                                            "allowed_mime_types": ["image/jpeg", "application/json"]}), "Bucket anlegen")


def merker_lesen(name):
    r = sb("GET", f"object/{BUCKET}/{name}")
    if r.ok:
        return r.json()
    if r.status_code in (400, 404):
        return {}
    sys.exit(f"Merker nicht lesbar ({r.status_code}), Abbruch, damit nichts doppelt gepostet wird")


def aufraeumen(heute):
    r = sb("POST", f"object/list/{BUCKET}", json={"prefix": "", "limit": 1000})
    alt = [o["name"] for o in (r.json() if r.ok else []) if re.match(r"\d{4}-\d\d-\d\d", o["name"])
           and (heute - dt.date.fromisoformat(o["name"][:10])).days > mv.KEEP_DAYS]
    if alt:
        sb("DELETE", f"object/{BUCKET}", json={"prefixes": alt})


def beitrag(kanal, text, urls, mode, faellig):
    zeit = {"mode": "addToQueue", "saveToDraft": True} if mode == "draft" else {"mode": "customScheduled", "dueAt": mv.iso_utc(faellig)}
    e = mv.gql(kanal["_key"], mv.CREATE_POST, {"input": {"channelId": kanal["id"], "text": text, "schedulingType": "automatic",
                                                         "assets": [{"image": {"url": u}} for u in urls], **zeit}})["createPost"]
    if e["__typename"] != "PostActionSuccess":
        raise RuntimeError(e.get("message") or e["__typename"])
    return e["post"]


def story_pruefen(key):
    """Kennt die Buffer-Schnittstelle Storys für TikTok? (nur Ausgabe im Protokoll)"""
    try:
        typen = mv.gql(key, "{ __schema { types { name inputFields { name } enumValues { name } } } }")["__schema"]["types"]
        for t in typen:
            namen = [x["name"] for x in (t.get("inputFields") or []) + (t.get("enumValues") or [])]
            if "tiktok" in t["name"].lower() or "story" in [n.lower() for n in namen]:
                print("Schnittstelle:", t["name"], namen)
    except Exception as x:
        print("Schnittstelle nicht abfragbar:", str(x)[:200])


def main():
    mode = (os.environ.get("MODE") or "draft").strip()
    if mode not in ("draft", "scheduled", "render"):
        sys.exit(f"Unbekannter Modus {mode}")
    jetzt = dt.datetime.now(mv.BERLIN)
    day = dt.date.fromisoformat(os.environ["DAY"]) if os.environ.get("DAY") else jetzt.date()
    fehler, daten, bilder = [], {}, {}
    for art, laden, malen in (("zitat", mv.fetch_quote, zitat_bild), ("wort", wort_laden, wort_bild)):
        try:
            daten[art] = laden(day)
            puffer = io.BytesIO()
            malen(daten[art], day).save(puffer, "JPEG", quality=93, subsampling=0)
            bilder[art] = puffer.getvalue()
        except (Exception, SystemExit) as x:
            fehler.append(art)
            print(f"✗ {art}: {str(x)[:300]}")
    text = texte(daten.get("zitat"), daten.get("wort"), day)
    mv.OUT.mkdir(exist_ok=True)
    for art, b in bilder.items():
        (mv.OUT / f"{day}-{art}.jpg").write_bytes(b)
    if mode == "render":
        sys.exit(1 if fehler else 0)

    eimer()
    urls = {art: lege(f"{day}-{art}.jpg", b, "image/jpeg") for art, b in bilder.items()}
    name = f"{day}-{mode}.json"
    fertig = merker_lesen(name)
    alle = [c for c in mv.buffer_channels() if c["service"] == "tiktok" and not c.get("isDisconnected")]
    if mode == "draft" and alle:
        story_pruefen(alle[0]["_key"])
    for kanal, (arten, (std, minute)) in KANAELE.items():
        if kanal in fertig:
            print(f"{kanal}: schon erledigt ({fertig[kanal]})")
            continue
        if any(a not in urls for a in arten):
            print(f"✗ {kanal}: Bild fehlt")
            fehler.append(kanal)
            continue
        c = next((c for c in alle if kanal in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@"))), None)
        if not c:
            print(f"✗ {kanal}: bei Buffer nicht verbunden")
            fehler.append(kanal)
            continue
        faellig = dt.datetime(day.year, day.month, day.day, std, minute, tzinfo=mv.BERLIN) \
            + dt.timedelta(minutes=random.Random(f"foto-{kanal}-{day}").randint(0, 60))
        if mode == "scheduled" and faellig < jetzt + dt.timedelta(minutes=5):
            print(f"… {kanal}: Uhrzeit für heute vorbei, ausgelassen")
            continue
        try:
            fertig[kanal] = "begonnen"
            lege(name, json.dumps(fertig, ensure_ascii=False).encode(), "application/json")
            fertig[kanal] = beitrag(c, text[arten], [urls[a] for a in arten], mode, faellig)
            print(f"✓ {kanal}: {fertig[kanal]}")
        except (Exception, SystemExit) as x:
            fertig[kanal] = f"Fehler: {str(x)[:200]}"
            fehler.append(kanal)
            print(f"✗ {kanal}: {str(x)[:400]}")
        lege(name, json.dumps(fertig, ensure_ascii=False).encode(), "application/json")
    aufraeumen(day)
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
