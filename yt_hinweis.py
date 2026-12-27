"""App-Hinweis für jede YouTube-Beschreibung.

Lange Videos: Links zur App (Google Play) und zur Webseite.
Shorts (seit 27.12.2026): keine Links, weil YouTube sie dort nicht anklickbar macht, sondern der Hinweis auf den Link
im Kanalprofil. Dort muss er stehen (linktr.ee/zitatdestages bzw. linktr.ee/wortdestages).

Diese Datei liegt gleich in den Repos zitat-video und wort-des-tages-social.
  mit_hinweis(text, app)   ergänzt, was in der Beschreibung noch fehlt (vor den Hashtags); sonst bleibt der Text, wie er ist
  mit_hinweis(..., short=True)   nimmt die eigenen Links heraus und nennt stattdessen das Kanalprofil
  python yt_hinweis.py     geht alle Videos eines Kanals durch und ergänzt fehlende Hinweise (youtube-hinweis.yml)
Umgebung für den Aufruf: APP (zitat | wort), KANAL (Kanal-ID, optional als Sicherung), AENDERN (ja = wirklich ändern),
  HOECHSTENS (Änderungen je Lauf), YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
Die alten Beschreibungen werden vor jeder Änderung in alte_beschreibungen.json gesichert.
"""
import glob
import json
import os
import re
import sys

APPS = {
    "zitat": {"name": "Zitat des Tages", "store": "https://play.google.com/store/apps/details?id=zitat.des.tages",
              "web": "https://wortdestages.eu/zitat/", "store_da": r"id=zitat\.des\.tages|wortdestages\.eu/zitat-app",
              "web_da": r"wortdestages\.eu(/zitat)?/?(?![\w/-])"},
    "wort": {"name": "Wort des Tages", "store": "https://play.google.com/store/apps/details?id=wort.des.tages",
             "web": "https://wortdestages.eu/", "store_da": r"id=wort\.des\.tages",
             "web_da": r"wortdestages\.eu/?(?![\w/-])"},
}
MAX = 4900  # YouTube erlaubt 5000 Bytes


def groesse(s):
    return len(s.encode("utf-8"))


LINK = re.compile(r"(?<![@\w./])(?:https?://)?(?:www\.)?(?:play\.google\.com|wortdestages\.eu)(?:/[^\s)]*)?")


def ist_short_text(titel, text=""):
    return "#shorts" in f"{titel} {text}".lower()


def ohne_links(text):
    """Eigene Links samt ihrer Zeile und der Überschrift davor („… Google Play:“) entfernen."""
    absaetze = []
    for absatz in text.split("\n\n"):
        neu = []
        for zeile in absatz.split("\n"):
            if not LINK.search(zeile):
                neu.append(zeile)
                continue
            rest = LINK.sub("", zeile).strip()
            if len(rest) > 120:  # Link mitten im Fließtext: nur den Link herausnehmen
                neu.append(re.sub(r"\s{2,}", " ", rest))
            elif not rest and neu and neu[-1].rstrip().endswith(":"):
                neu.pop()
        if any(z.strip() for z in neu):
            absaetze.append("\n".join(neu).strip("\n"))
    return "\n\n".join(absaetze)


def mit_hinweis(text, app, kuerzen=True, short=False):
    a, text = APPS[app], (text or "").strip()
    zeilen = []
    if short:
        text = ohne_links(text)
        if "im Kanalprofil" not in text:
            zeilen.append(f"📱 Die App „{a['name']}“ gibt es kostenlos bei Google Play.\nLink zur App und Webseite im Kanalprofil.")
    elif not re.search(a["store_da"], text):
        zeilen.append(f"📱 Die App „{a['name']}“ kostenlos bei Google Play:\n{a['store']}")
    if not short and not re.search(a["web_da"], text):
        zeilen.append(f"🌐 Zur Webseite:\n{a['web']}")
    if not zeilen:
        return text
    teile = text.split("\n\n") if text else []
    tags = [teile.pop()] if teile and re.fullmatch(r"(#\S+\s*)+", teile[-1]) else []
    ende = "\n\n".join(zeilen + tags)
    rumpf = "\n\n".join(teile)
    while kuerzen and rumpf and groesse(rumpf) + groesse(ende) + 2 > MAX:
        rumpf = rumpf[:-20].rstrip()
    return f"{rumpf}\n\n{ende}" if rumpf else ende


def ist_short(v):
    """Hochkant und höchstens 3 Minuten. Das Seitenverhältnis kommt aus der Größe des eingebetteten Players."""
    t = re.fullmatch(r"P(?:(\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"].get("duration", ""))
    p = v.get("player", {})
    if not t or not p.get("embedWidth") or not p.get("embedHeight"):
        return ist_short_text(v["snippet"]["title"])
    tage, std, minuten, sek = (int(x or 0) for x in t.groups())
    dauer = tage * 86400 + std * 3600 + minuten * 60 + sek
    return dauer <= 181 and int(p["embedHeight"]) > int(p["embedWidth"])


def main():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    app, aendern = os.environ["APP"], os.environ.get("AENDERN") == "ja"
    hoechstens = int(os.environ.get("HOECHSTENS") or 60)
    creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"].strip(),
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YT_CLIENT_ID"].strip(), client_secret=os.environ["YT_CLIENT_SECRET"].strip())
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    try:
        ch = yt.channels().list(part="snippet,contentDetails", mine=True).execute()["items"][0]
    except HttpError as e:
        if b"insufficient" not in (e.content or b"").lower():
            raise
        print("::warning::Die Freigabe dieses Kanals reicht nur zum Hochladen. Bitte einmal am PC youtube_freigabe.py "
              "ausführen, danach ergänzt der nächste tägliche Lauf die alten Videos von selbst.")
        return
    print(f"Kanal: {ch['snippet']['title']} ({ch['id']})", flush=True)
    if os.environ.get("KANAL") and ch["id"] != os.environ["KANAL"]:
        sys.exit("Falscher Kanal, es wird nichts geändert.")

    ids, seite = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", maxResults=50, pageToken=seite,
                                    playlistId=ch["contentDetails"]["relatedPlaylists"]["uploads"]).execute()
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        seite = r.get("nextPageToken")
        if not seite:
            break
    # Die Liste nennt manche Videos doppelt und lässt andere aus: bekannte Tintenbuch-Videos dazunehmen
    for f in sorted(glob.glob("tintenbuch/*/veroeffentlicht.json")):
        with open(f, encoding="utf-8") as d:
            ids += re.findall(r"youtube\.com/shorts/([\w-]{11})", d.read())
    ids = list(dict.fromkeys(ids))
    videos = []
    for i in range(0, len(ids), 50):
        videos += yt.videos().list(part="snippet,contentDetails,player", maxHeight=720,
                                    id=",".join(ids[i:i + 50])).execute()["items"]
    videos = [v for v in videos if v["snippet"]["channelId"] == ch["id"]]

    offen = []
    for v in videos:
        neu = mit_hinweis(v["snippet"].get("description"), app, kuerzen=False, short=ist_short(v))
        if neu != (v["snippet"].get("description") or "").strip():
            offen.append((v, neu))
    print(f"{len(videos)} Videos, davon {sum(map(ist_short, videos))} Shorts; bei {len(offen)} ist der Hinweis anzupassen.", flush=True)
    with open("alte_beschreibungen.json", "w", encoding="utf-8") as f:
        json.dump({v["id"]: {"titel": v["snippet"]["title"], "beschreibung": v["snippet"].get("description", "")}
                   for v, _ in offen}, f, ensure_ascii=False, indent=1)
    if not aendern:
        for v, neu in offen:
            print(f"\n===== {'Short' if ist_short(v) else 'Lang'} {v['id']} {v['snippet']['title']}\n{neu}")
        return

    fehler = fertig = 0
    for v, neu in offen[:hoechstens]:
        s = v["snippet"]
        if groesse(neu) > 5000:
            print(f"✗ {s['title']}: Beschreibung würde zu lang, bitte von Hand kürzen")
            fehler += 1
            continue
        # update ersetzt das ganze snippet, deshalb alles Übrige unverändert mitgeben
        body = {k: s[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in s}
        try:
            yt.videos().update(part="snippet", body={"id": v["id"], "snippet": {**body, "description": neu}}).execute()
            fertig += 1
            print(f"✓ {s['title']}", flush=True)
        except HttpError as e:
            if b"quotaexceeded" in (e.content or b"").lower():
                print("Tageskontingent erreicht, der Rest folgt beim nächsten Lauf.")
                break
            print(f"✗ {s['title']}: {str(e)[:300]}")
            fehler += 1
    print(f"{fertig} Beschreibungen angepasst, {len(offen) - fertig} noch offen.")
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
