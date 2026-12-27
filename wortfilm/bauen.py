"""Wort des Tages als Film im Tintenbuch-Stil. Läuft vollständig in GitHub Actions (tiktok-wort.yml), ohne Claude.
  film(wort, weitere, tag) -> (Pfad, Beschreibung)
Text und Bilder: drehbuch/<tag>.txt (erste Zeile das Wort, dann „Text || Bild“, siehe bilder.py). Fehlt die Datei oder passt das Wort
nicht mehr zur Datenbank, schreibt automatik.py das Drehbuch aus Bedeutung, Beispiel und verwandten Wörtern.
Stimme: edge-tts (kostenlos), deshalb braucht der Ablauf kein ElevenLabs-Guthaben."""
import asyncio, json, os, re, shutil, subprocess, sys, zlib
from pathlib import Path
HIER = Path(__file__).resolve().parent; WURZEL = HIER.parent; sys.path[:0] = [str(HIER), str(WURZEL), str(WURZEL / "tintenbuch")]
import automatik
STIMMEN = ["de-DE-FlorianMultilingualNeural", "de-DE-ConradNeural", "de-DE-KillianNeural", "de-DE-SeraphinaMultilingualNeural"]   # immer die erste, die anderen nur als Ersatz
TEMPO = "+2%"; VORSCHAU_MS = 1000
norm = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())


def lesen(w, weitere, tag):
    p = HIER / "drehbuch" / f"{tag}.txt"
    if p.exists():
        Z = [z.strip() for z in p.read_text(encoding="utf8").splitlines() if z.strip()]
        if Z[0].lower() == w["wort"].strip().lower(): return [tuple(x.strip() for x in z.split("||")) for z in Z[1:]], True
        print(f"Drehbuch gehört zu {Z[0]!r}, heute ist {w['wort']!r}: automatische Fassung")
    return automatik.drehbuch(w, weitere, tag), False


async def _sprich(text, ziel, stimme):
    import edge_tts
    G = []
    with open(ziel, "wb") as f:
        async for c in edge_tts.Communicate(text, stimme, rate=TEMPO, boundary="WordBoundary").stream():
            if c["type"] == "audio": f.write(c["data"])
            elif c["type"] == "WordBoundary": G.append((c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7, c["text"]))
    if ziel.stat().st_size < 20000 or len(G) < 20: raise RuntimeError("zu wenig Ton erhalten")
    return G


def zuordnen(woerter, G):
    """Jedem geschriebenen Wort Beginn und Ende geben; Lücken gleichmäßig füllen"""
    import difflib
    a, b = [norm(x) for x in woerter], []
    for s, e, t in G: b += [(s, e, x) for x in norm(t).split()]
    n = len(a); start, ende = [None] * n, [None] * n
    for i, j, k in difflib.SequenceMatcher(None, a, [x[2] for x in b], False).get_matching_blocks():
        for q in range(k): start[i + q], ende[i + q] = b[j + q][:2]
    quote = sum(x is not None for x in start) / n; i = 0; start[0] = start[0] or b[0][0]
    while i < n:
        if start[i] is None:
            j = i
            while j < n and start[j] is None: j += 1
            v = ende[i - 1] or start[i - 1]; h = start[j] if j < n else b[-1][1]; [start.__setitem__(q, v + (h - v) * (q - i) / (j - i)) for q in range(i, j)]; i = j
        else: i += 1
    return [[w, round(start[i], 3), round(max(start[i] + .05, ende[i] or (start[i + 1] if i + 1 < n else b[-1][1])), 3)] for i, w in enumerate(woerter)], quote


def szenen(O, w, Z, tag):
    """szenen.py des Films schreiben: Plan mit eindeutigen Wortfolgen, Titel und Kopfzeile"""
    W = [norm(x) for t, _ in Z for x in t.split()]; i, plan = 0, []; q = zlib.crc32(str(tag).encode())
    for k, (t, s) in enumerate(Z):
        n = 1
        while next(j for j in range(len(W)) if W[j:j + n] == W[i:i + n]) != i: n += 1
        g = s.split(":")[0].split("/"); te = "" if len(g) > 1 and g[1] in ("schnee", "schneit", "feuerwerk", "konfetti") else {"nacht": "staub", "gelb": "gold", "rot": "glut", "abend": "gold", "honig": "staub", "grau": "nebel"}.get(g[0], "")
        plan.append((f"s{k:02d}", None if k == 0 else " ".join(W[i:i + n]), te, "" if k == 0 else "schlag" if "~fall" in s else "tinte" if (k + q) % 7 == 0 else "blende" if (k + q) % 11 == 0 else "hart")); i += len(t.split())
    from bilder import passt, FB
    wort = w["wort"].strip(); g = passt(wort, 780, 190, 60); meta = "  ·  ".join(x for x in (w.get("wortart"),) if x); g2 = min(54, passt(f"Wort des Tages: {wort}", 740, 54, 26))
    kopf = [([("WORT DES TAGES", 322, "GARABD.TTF", 54, 6, True), (wort, 440, "GARABD.TTF", g, 0, False)] + ([(meta, 556, "GARAIT.TTF", 46, 0, False)] if meta else []), 0, 0), ([(f"Wort des Tages: {wort}", 306, "GARABD.TTF", g2, 0, False)], 1, len(Z) - 1)]
    (O / "szenen.py").write_text(f'''import sys
sys.path[:0] = [{str(HIER)!r}, {str(WURZEL / "tintenbuch")!r}]
import bilder
ZEILEN = {[s for _, s in Z]!r}
def mache(k): return lambda: bilder.einstellung(ZEILEN[k], k, k == 0)
for k in range(len(ZEILEN)): globals()[f"s{{k:02d}}"] = mache(k)
PLAN = {plan!r}
MAXMB = 26
KOPF = {kopf!r}
SCHLUSS = {[("WORT DES TAGES", 250, "GARABD.TTF", 54, 6, True), (wort, 370, "GARABD.TTF", min(g, 150), 0, False)]!r}
''', encoding="utf8")


def vorbereiten(w, weitere, tag, probe=False):
    O = WURZEL / "out" / f"wortfilm-{tag}"; shutil.rmtree(O, ignore_errors=True); O.mkdir(parents=True); Z, eigen = lesen(w, weitere, tag); woerter = " ".join(t for t, _ in Z).split()
    if probe:                                               # ohne Netz: Rauschen statt Stimme, gleichmäßige Wortzeiten
        import imageio_ffmpeg; G = [(.1 + i * .39, .1 + i * .39 + .33, x) for i, x in enumerate(woerter)]; subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-f", "lavfi", "-i", f"anoisesrc=d={G[-1][1] + .3}:c=pink:a=0.3", str(O / "stimme.mp3")], check=True)
    else:
        fehler = []
        for st in STIMMEN * 2:
            try: G = asyncio.run(_sprich(" ".join(woerter), O / "stimme.mp3", st)); print("Stimme:", st); break
            except Exception as x: fehler.append(f"{st}: {x}")
        else: raise RuntimeError("Keine Stimme verfügbar: " + " | ".join(fehler))
    worte, quote = zuordnen(woerter, G); print(f"{w['wort']}: {'eigene Geschichte' if eigen else 'automatische Fassung'}, {len(Z)} Einstellungen, {len(worte)} Wörter, {quote:.0%} Wortzeiten gemessen, {worte[-1][2]:.1f} s")
    if quote < .85: raise RuntimeError("Wortzeiten unsicher")
    (O / "worte.json").write_text(json.dumps(worte, ensure_ascii=False), encoding="utf8"); (O / "info.json").write_text(json.dumps({"tag": str(tag), "zeilen": [s for _, s in Z]}, ensure_ascii=False), encoding="utf8"); szenen(O, w, Z, tag); return O, Z


def pruefen(O):
    """Endkontrolle: Länge, Größe, Bildmaß, Ton. Lieber kein Film als ein kaputter."""
    import imageio_ffmpeg, cv2
    v = O / "fertig.mp4"; c = cv2.VideoCapture(str(v)); n, fps = c.get(7), c.get(5); m = (int(c.get(3)), int(c.get(4))); mb = v.stat().st_size / 1e6; hell = []
    for u in (.0, .25, .5, .75): c.set(1, int(n * u)); ok, b = c.read(); hell.append(float(b.mean()) if ok else 0)
    t = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-i", str(v), "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr; laut = float(re.search(r"mean_volume: (-?[\d.]+)", t).group(1))
    print(f"Endkontrolle: {n / fps:.1f} s, {m}, {mb:.1f} MB, Helligkeit {[round(x) for x in hell]}, Lautstärke {laut} dB")
    if not (20 < n / fps < 120 and m == (1080, 1920) and mb < 48 and min(hell) > 12 and -30 < laut < -8): raise RuntimeError("Endkontrolle nicht bestanden")
    return v


def film(w, weitere, tag, probe=False):
    O, Z = vorbereiten(w, weitere, tag, probe); py = sys.executable; F = str(WURZEL / "tintenbuch" / "film.py"); lauf = lambda *a: subprocess.run([py, *map(str, a)], check=True)
    lauf(F, O, "bauen"); lauf(HIER / "klang.py", O); lauf(F, O, "bogen"); lauf(F, O, "film"); lauf(F, O, "fertig"); v = pruefen(O); ziel = O.parent / f"{tag}-wort-tiktok.mp4"; shutil.copy(v, ziel); shutil.copy(O / "bogen.jpg", O.parent / f"{tag}-wort-bogen.jpg")
    return ziel, beschreibung(w, Z)


def beschreibung(w, Z):
    s = re.split(r"(?<=[.!?])\s", " ".join(t for t, _ in Z)); d = " ".join((w.get("definition") or "").split()); tag = "#" + re.sub(r"[^a-zäöüß]", "", w["wort"].lower())
    return f"{s[0]}\n\n{w['wort']}: {d}\n\nMit KI erstellt. #wortdestages {tag} #deutsch #wortschatz #lernenmittiktok"
