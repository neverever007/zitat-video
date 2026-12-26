"""App-Hinweis mit Links zur App (Google Play) und zur Webseite für jede YouTube-Beschreibung.

Diese Datei liegt gleich in den Repos zitat-video und wort-des-tages-social.
  mit_hinweis(text, app)   ergänzt, was in der Beschreibung noch fehlt (vor den Hashtags); sonst bleibt der Text, wie er ist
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


def mit_hinweis(text, app, kuerzen=True):
    a, text = APPS[app], (text or "").strip()
    zeilen = []
    if not re.search(a["store_da"], text):
        zeilen.append(f"📱 Die App „{a['name']}“ kostenlos bei Google Play:\n{a['store']}")
    if not re.search(a["web_da"], text):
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
        videos += yt.videos().list(part="snippet", id=",".join(ids[i:i + 50])).execute()["items"]
    videos = [v for v in videos if v["snippet"]["channelId"] == ch["id"]]

    offen = []
    for v in videos:
        neu = mit_hinweis(v["snippet"].get("description"), app, kuerzen=False)
        if neu != (v["snippet"].get("description") or "").strip():
            offen.append((v, neu))
    print(f"{len(videos)} Videos, bei {len(offen)} fehlt der Hinweis ganz oder teilweise.", flush=True)
    with open("alte_beschreibungen.json", "w", encoding="utf-8") as f:
        json.dump({v["id"]: {"titel": v["snippet"]["title"], "beschreibung": v["snippet"].get("description", "")}
                   for v, _ in offen}, f, ensure_ascii=False, indent=1)
    if not aendern:
        for v, neu in offen:
            print(f"- {v['id']} {v['snippet']['title']}")
        for v, neu in offen[:1] + offen[len(offen) // 2:len(offen) // 2 + 1] + offen[-1:]:
            print(f"\n===== Beispiel {v['snippet']['title']}\n{neu}")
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
    print(f"{fertig} Beschreibungen ergänzt, {len(offen) - fertig} noch offen.")
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
