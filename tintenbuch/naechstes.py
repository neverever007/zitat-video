"""Entscheidet fest, ob das nächste Video aus dem Vorrat kommt oder neu erstellt wird (Wunsch des Nutzers vom 27.12.2026).
  python tintenbuch/naechstes.py          sagt, was dran ist: "VORRAT <ordner>" oder "NEU"
  python tintenbuch/naechstes.py nehmen   holt den Ordner aus dem Vorrat nach tintenbuch/ und streicht ihn aus der Liste
Regel: Bis einschließlich 31.12.2026 wird neu aufgenommen (halber Preis). Ab 1.1.2027 kommt zuerst der Vorrat dran,
bis er leer ist. Danach heißt es wieder NEU, jeden Tag, dann mit kürzeren Folgen (70 bis 85 Sekunden). Mehrteiler laufen direkt hintereinander.
pruefen.py lehnt ab 1.1.2027 jedes neue Video ab, solange noch Vorrat da ist."""
import datetime as dt, json, sys
from pathlib import Path
from zoneinfo import ZoneInfo
W = Path(__file__).resolve().parent; AB = dt.date(2027, 1, 1)
lies = lambda p: json.load(open(p, encoding="utf8")) if p.exists() else []
def vorrat(w=W):
    """alle verwendbaren Einträge (Aufnahme und Wortzeiten vorhanden, noch nicht veröffentlicht), auch wenn einer in liste.json fehlt"""
    war = {v["ordner"] for v in lies(w / "verlauf.json")}; L = lies(w / "vorrat/liste.json"); da = {e["ordner"] for e in L}
    L += [dict(ordner=d.name) for d in sorted((w / "vorrat").glob("*")) if d.is_dir() and d.name not in da]
    return [e for e in L if e["ordner"] not in war and not (w / e["ordner"]).exists() and all((w / "vorrat" / e["ordner"] / f).exists() for f in ("skript.md", "stimme.mp3", "worte.json"))]
def naechstes(heute=None, w=W):
    heute = heute or dt.datetime.now(ZoneInfo("Europe/Berlin")).date(); V = vorrat(w)
    if heute < AB or not V: return None
    l = (lies(w / "verlauf.json") or [{}])[-1]
    f = [e for e in V if e.get("serie") and e["serie"] == l.get("serie") and e.get("teil") == l.get("teil", 0) + 1]
    if f: return f[0]
    offen = {(e["serie"], e["teil"]) for e in V if e.get("serie")}
    V = [e for e in V if not e.get("serie") or (e["serie"], e["teil"] - 1) not in offen]   # Teil 2 nie vor Teil 1
    stil = max(e.get("stil", 1) for e in V); V = [e for e in V if e.get("stil", 1) == stil]
    # Mehrteiler und Einzelfolgen abwechseln, Aufbau nicht zweimal hintereinander
    return min(V, key=lambda e: (e.get("aufbau") is not None and e.get("aufbau") == l.get("aufbau"), e.get("epoche") == l.get("epoche"), bool(e.get("serie")) == bool(l.get("serie"))))
if __name__ == "__main__":
    e = naechstes()
    if not e:
        lang = dt.datetime.now(ZoneInfo("Europe/Berlin")).date() < AB
        print("NEU"); print("Länge:", "320 bis 370 Wörter, 2 bis 3 Minuten" if lang else "165 bis 200 Wörter, höchstens 1.250 Zeichen, 70 bis 85 Sekunden (immer über einer Minute)"); sys.exit()
    if "nehmen" in sys.argv[1:]:
        (W / "vorrat" / e["ordner"]).rename(W / e["ordner"]); json.dump(e, open(W / e["ordner"] / "vorrat.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
        json.dump([x for x in lies(W / "vorrat/liste.json") if x["ordner"] != e["ordner"]], open(W / "vorrat/liste.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("VORRAT", e["ordner"]); print(json.dumps(e, ensure_ascii=False, indent=1))
