"""Film in der Cloud-Sitzung rechnen und an GitHub übergeben, damit dort keine Rechenminuten anfallen.
  python tintenbuch/uebergabe.py tintenbuch/<ordner>         rechnen, Endkontrolle, Film auf den Zweig claude/film-<ordner> legen, <ordner>/film.json schreiben
  python tintenbuch/uebergabe.py tintenbuch/<ordner> geben   nur übergeben (Film ist schon gerechnet und geprüft)
  python tintenbuch/uebergabe.py tintenbuch/<ordner> holen   läuft in tintenbuch.yml: Film abholen und Prüfsummen vergleichen
Der Zweig claude/film-<ordner> hat keine Vorgeschichte und wird nach dem Veröffentlichen gelöscht, der Film landet nie in master."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
WERK = Path(__file__).resolve().parent; REPO = WERK.parent; O = Path(sys.argv[1]).resolve(); ART = sys.argv[2] if len(sys.argv) > 2 else "alles"
V, ZETTEL, ZWEIG = O / "fertig.mp4", O / "film.json", f"claude/film-{O.name}"
git = lambda *a, **k: subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True, **k).stdout.strip()
summe = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def quellen():
    """Alles, woraus Bild und Ton entstehen: Ändert sich davon etwas, muss neu gerechnet werden"""
    return hashlib.sha256("".join(summe(p) for p in [O / n for n in ("szenen.py", "klang.py", "stimme.mp3", "worte.json")] + [WERK / n for n in ("film.py", "nacht.py", "toene.py")]).encode()).hexdigest()


def rechnen():
    film = str(WERK / "film.py")
    for a in ([film, str(O), "bauen"], [str(O / "klang.py")], [film, str(O), "film"], [film, str(O), "fertig"], [str(WERK / "pruefen.py"), str(O)]): subprocess.run([sys.executable, *a], check=True)


def geben():
    P = json.load(open(O / "pruefung.json", encoding="utf8"))
    if not P["bestanden"] or P["video"] != [V.stat().st_size, V.stat().st_mtime_ns]: sys.exit("Endkontrolle fehlt oder nicht bestanden, nichts übergeben")
    if V.stat().st_size > 50e6: sys.exit("Film über 50 MB")
    b = git("hash-object", "-w", str(V)); t = git("mktree", input=f"100644 blob {b}\tfertig.mp4\n"); c = git("commit-tree", t, "-m", f"Film {O.name} (wird nach dem Veröffentlichen gelöscht)")
    git("push", "-f", "origin", f"{c}:refs/heads/{ZWEIG}"); ZETTEL.write_text(json.dumps({"sha256": summe(V), "quellen": quellen()}, indent=1) + "\n"); print(f"übergeben: {ZWEIG}, {V.stat().st_size / 1e6:.0f} MB. Jetzt film.json und AUFTRAG.json committen und pushen.")


def holen():
    if not ZETTEL.exists(): sys.exit("film.json fehlt: Film zuerst mit uebergabe.py rechnen und übergeben")
    Z = json.load(open(ZETTEL)); git("fetch", "-q", "--depth=1", "origin", f"refs/heads/{ZWEIG}")
    with open(V, "wb") as f: subprocess.run(["git", "-C", str(REPO), "cat-file", "blob", "FETCH_HEAD:fertig.mp4"], check=True, stdout=f)
    if summe(V) != Z["sha256"]: sys.exit("Film stimmt nicht mit film.json überein")
    if quellen() != Z["quellen"]: sys.exit("Szenen, Klang oder Werkzeuge nach dem Rechnen geändert: Film neu rechnen und übergeben")
    import imageio_ffmpeg       # pruefen.py erwartet die Tonspur neben dem Film, älter als dieser
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-v", "error", "-i", str(V), "-vn", str(O / "ton.wav")], check=True); alt = V.stat().st_mtime - 60; os.utime(O / "ton.wav", (alt, alt)); print("Film abgeholt, Prüfsummen stimmen")


if ART == "alles": rechnen()
{"alles": geben, "geben": geben, "holen": holen}[ART]()
