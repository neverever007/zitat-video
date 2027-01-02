"""Endkontrolle eines Videos. Aufruf: python pruefen.py <ordner>. Ergebnis pruefung.json; nur mit "bestanden": true darf veröffentlicht werden."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
O = Path(sys.argv[1]).resolve(); os.environ["TINTE_ORDNER"] = str(O); WERK = Path(__file__).resolve().parent; sys.path.insert(0, str(WERK))
import numpy as np, film as R
from nacht import fehlende
V = O / "fertig.mp4"; F, H = [], []; fehler = lambda ok, s: None if ok else F.append(s); hinweis = lambda ok, s: None if ok else H.append(s)
M = json.load(open(O / "video.json", encoding="utf8")); sk = open(O / "skript.md", encoding="utf8").read()
ff = lambda *a: subprocess.run([R.FF, "-hide_banner", *a], capture_output=True)
roh = lambda *a: np.frombuffer(ff("-v", "error", *a, "-f", "rawvideo", "-pix_fmt", "rgb24", "-").stdout, np.uint8)
with ThreadPoolExecutor(4) as ex:
    a = ex.submit(ff, "-i", str(V), "-map", "0:v", "-c", "copy", "-f", "null", "-"); b = ex.submit(ff, "-i", str(V), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-")
    c = ex.submit(roh, "-i", str(V), "-vf", "fps=3,scale=90:160"); d = ex.submit(roh, "-i", str(V), "-frames:v", "1", "-vf", "scale=90:160")
    a, b, c, d = a.result().stderr.decode("utf8", "replace"), b.result().stderr.decode("utf8", "replace"), c.result(), d.result()
# Bild
n = int(re.findall(r"frame=\s*(\d+)", a)[-1]); soll = int(R.DAUER * R.FPS); fehler(n == soll, f"Bilderzahl {n} statt {soll}"); fehler("1080x1920" in a, "Format ist nicht 1080x1920"); fehler(62 <= R.DAUER <= 175, f"Länge {R.DAUER:.1f} s (62 bis 175 erlaubt, unter 60 s keine TikTok-Vergütung)")
hell = lambda x: float(np.percentile(x.reshape(-1, 3).max(1), 97)); fehler(hell(d) > 60, "erstes Bild ist fast schwarz")
c = c.reshape(-1, 160, 90, 3); dunkel = [round(i / 3, 1) for i, x in enumerate(c) if hell(x) < 28]; lang = [t for t in dunkel if round(t + 1 / 3, 1) in dunkel and round(t + 2 / 3, 1) in dunkel]; fehler(not lang, f"fast schwarz ab {lang[:4]} s")
still = [i / 3 for i in range(len(c) - 6) if np.abs(c[i].astype(int) - c[i + 6]).mean() < .25]; fehler(not still, f"Standbild ab {[round(x, 1) for x in still[:4]]} s")
z = [y[1] - x[1] for x, y in zip(R.S, R.S[1:])]; fehler(max(z) <= 7.2, f"Szene mit {max(z):.1f} s zu lang"); fehler(min(z) >= 1.3, f"Szene mit {min(z):.1f} s zu kurz"); fehler(2.6 <= sum(z) / len(z) <= 4.2, f"im Schnitt {sum(z) / len(z):.1f} s je Szene (2,6 bis 4,2 ist abgenommen)")
# Schrift
fehler(len(R.Q) >= 2, "weniger als zwei Zitate")
for a_, e_, p in R.PH:
    L = R.zeilen(p, R.FONT, R.CAP_W); br = max(R._d.textlength(" ".join(x[0] for x in l), font=R.FONT) for l in L); s = " ".join(x[0] for x in p); fehler(len(L) <= 2, f"Untertitel mit {len(L)} Zeilen: {s}"); fehler(br <= R.CAP_W, f"Untertitel zu breit: {s}"); fehler(e_ - a_ > .45, f"Untertitel zu kurz sichtbar: {s}")
for _, _, p, _, s1, s2 in R.QU: fehler(len(R.zeilen(p, R.FQ, R.CAP_W)) <= 6, f"Zitat zu lang: {p[0][0]}…"); fehler(all(R._d.textlength("— " + s, font=R.FQ_S) <= 720 for s in (s1, s2)), f"Quellenzeile zu breit: {s1} / {s2}"); fehler(s1.strip() and s2.strip(), "Zitat ohne Quelle")
for zeil in ([R.szenen.TITEL[1]] if R.X("TITEL", None) else []) + ([R.szenen.SCHLUSS] if R.X("SCHLUSS", None) else []):
    for txt, y, fo, gr, sp, _ in zeil: br = sum(R._d.textlength(x, font=R.schrift(fo, gr)) for x in txt) + sp * (len(txt) - 1); fehler(br <= 900, f"Titelzeile zu breit: {txt}")
texte = [(x[0], R.FONT) for _, _, p, *_ in [(0, 0, q[2]) for q in R.PH] for x in p] + [(x[0], R.FQ) for q in R.QU for x in q[2]] + [("— " + s, R.FQ_S) for q in R.QU for s in q[4:6]]
texte += [(z_[0], R.schrift(z_[2], z_[3])) for zeil in ([R.szenen.TITEL[1]] if R.X("TITEL", None) else []) + ([R.szenen.SCHLUSS] if R.X("SCHLUSS", None) else []) for z_ in zeil]
for f_ in {id(f): f for _, f in texte}.values(): weg = fehlende("".join(s for s, f in texte if f is f_), f_); fehler(not weg, f"Schrift kennt diese Zeichen nicht (leere Kästchen im Bild): {weg}")
# Text und Belege
fehler("## Belege" in sk, "skript.md ohne Belege"); bel = sk.split("## Belege")[-1]; fehler(len(re.findall(r"^- Zitat", bel, re.M)) >= len(R.Q), "nicht jedes Zitat ist belegt"); fehler(not re.search(r"\[[^\]]+\]", sk.split("## Belege")[0]), "Regieanweisung in eckigen Klammern im Sprechtext")
offen = re.findall(r"^- (?=.*(?:OFFEN|UNGEPRÜFT)).*$", bel, re.M); fehler(not offen, f"ungeprüfte Belege: {offen}")
# Ton
T = json.load(open(O / "ton.json")); fehler(T["musik_unter_stimme"] >= 21.5, f"Musik nur {T['musik_unter_stimme']} dB unter der Stimme (mindestens 21,5)"); lu = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", b)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", b)[-1]); fehler(-18 <= lu <= -14, f"Lautheit {lu} LUFS (-18 bis -14)"); fehler(pk <= -.9, f"Tonspitze {pk} dBFS"); fehler((O / "ton.wav").stat().st_mtime < V.stat().st_mtime, "Ton ist neuer als das Video")
# Abwechslung gegen die letzten Videos
VL = [v for v in json.load(open(WERK / "verlauf.json", encoding="utf8")) if v["ordner"] != O.name]; fehler(M["thema"] not in [v["thema"] for v in VL], "Thema gab es schon")
if VL:
    l = VL[-1]
    reihe = M.get("serie") and M["serie"] == l.get("serie")   # Teile einer Reihe dürfen gleich aussehen und klingen
    if M.get("aufbau"): fehler(M["aufbau"] != l.get("aufbau"), f"Aufbau wie im letzten Video: {M['aufbau']}")
    for k, w in () if reihe else (("palette", "Farbwelt"), ("klang", "Musik"), ("einstieg", "Einstieg"), ("epoche", "Epoche")): fehler(M[k] != l[k], f"{w} wie im letzten Video: {M[k]}")
    neu = set(M["motive"]); alt = set(m for v in VL[-3:] for m in v["motive"]); fehler(reihe or len(neu & alt) <= len(neu) * .4, f"zu viele Motive der letzten drei Videos: {sorted(neu & alt)}")
if M.get("serie"):   # Teile einer Reihe müssen auf den ersten Blick zusammengehören (Wunsch des Nutzers vom 28.12.2026)
    teil = f"Teil {M['teil']}"; name = (M.get("vorschau_text") or [""])[0]; fehler((M.get("vorschau_text") or [])[1:] == [teil], f"Mehrteiler: vorschau_text muss [gemeinsamer Name, {teil}] sein"); fehler(all(x.startswith(f"{name}, {teil}") for x in (M["titel"], M["youtube"]["title"])), f"Mehrteiler: Titel müssen mit „{name}, {teil}“ beginnen")
    for v in VL:
        if v.get("serie") == M["serie"]: n_ = json.load(open(WERK / v["ordner"] / "video.json", encoding="utf8")).get("vorschau_text", [""])[0]; fehler(n_ == name, f"Mehrteiler: anderer Teil heißt „{n_}“, dieser „{name}“")
# Vorrat zuerst, Hashtags, Länge neuer Folgen
from naechstes import NEUE_STIMMEN, naechstes
import datetime as _dt
rest = naechstes(); fehler((O / "vorrat.json").exists() or NEUE_STIMMEN, "Nur vorhandene Aufnahmen aus dem Vorrat verwenden, neue Stimmen sind abgeschaltet (Wunsch des Nutzers vom 02.01.2027)"); fehler((O / "vorrat.json").exists() or not rest, f"Es gibt noch Vorrat, zuerst diesen verwenden: {rest and rest['ordner']}")
for k, t_ in (("TikTok", M["tiktok"]), ("YouTube", M["youtube"]["description"])): z_ = len(re.findall(r"#\w+", t_)); fehler(3 <= z_ <= 5, f"{k}: {z_} Hashtags statt 3 bis 5")
if not (O / "vorrat.json").exists():   # neue Folgen: bis 31.12.2026 lang, nach dem Vorrat wieder kurz, aber über einer Minute
    if _dt.date(2026, 12, 28) <= _dt.date.today() < _dt.date(2027, 1, 1): fehler(R.DAUER >= 115, f"neue Folgen sollen 2 bis 3 Minuten lang sein, nicht {R.DAUER:.0f} s")
    elif _dt.date.today() >= _dt.date(2027, 1, 1): fehler(R.DAUER <= 100, f"neue Folgen sollen nach dem Vorrat 70 bis 85 s lang sein (höchstens 100), nicht {R.DAUER:.0f} s")
fehler(len(M["youtube"]["title"]) <= 100, "YouTube-Titel über 100 Zeichen"); fehler("Mit KI erstellt" in M["youtube"]["description"], "KI-Hinweis fehlt bei YouTube"); fehler(len(M["tiktok"]) <= 2000 and "#" in M["tiktok"], "TikTok-Text fehlt oder ist zu lang"); fehler(not re.search(r'[\\/:*?"<>|]', M["titel"]), "unerlaubtes Zeichen im Titel")
E = dict(bestanden=not F, fehler=F, hinweise=H, laenge=round(R.DAUER, 1), szenen=len(R.S), lautheit=lu, spitze=pk, video=[V.stat().st_size, V.stat().st_mtime_ns], **T); json.dump(E, open(O / "pruefung.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print(json.dumps(E, ensure_ascii=False, indent=1)); sys.exit(bool(F))
