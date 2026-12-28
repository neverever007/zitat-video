"""YouTube-Vorschaubild eines Tintenbuch-Videos: python vorschau.py <ordner> -> <ordner>/vorschau.jpg (1080x1920).
Zeichnet ein Bild aus dem Film ohne Untertitel und Zitattafel und setzt eine große Schlagzeile darunter. In video.json:
  vorschau_text     ["Zeile 1", "Zeile 2"], höchstens drei kurze Zeilen; fehlt es, wird der Titel vor der Klammer verwendet
  vorschau_zusatz   kleine Zeile darunter, bei Mehrteilern das Thema des Teils
  vorschau_sekunde  Zeitpunkt im Film; fehlt es, gilt bild_sekunde
YouTube schneidet in den Shorts-Kacheln oben und unten ab: Alles Wichtige liegt zwischen y 280 und 1640."""
import json, os, sys, textwrap
from pathlib import Path
O = Path(sys.argv[1]).resolve(); os.environ["TINTE_ORDNER"] = str(O); sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image
import film as R
M = json.load(open(O / "video.json", encoding="utf8")); t = float(M.get("vorschau_sekunde", M["bild_sekunde"]))
Z = M.get("vorschau_text") or textwrap.wrap(M["titel"].split(" (")[0], 18)[:3]
R.PH, R.QU = [], []; R.szenen.TITEL = None; R.szenen.SCHLUSS = None; R.szenen.KOPF = []
name = next(s for s in reversed(R.S) if s[1] <= t + 1e-6)[0]; R.CACHE.mkdir(exist_ok=True); R.speichern(name); b = R.teil((0, [int(t * R.FPS)], None))[0].astype(np.float32)
breite = lambda s, g: sum(R._d.textlength(c, font=R.schrift("GARABD.TTF", g)) for c in s) + 2 * (len(s) - 1)
g = 170
while max(breite(z, g) for z in Z) > 940 and g > 70: g -= 2
lh = g * 1.08; y0 = (1380 if M.get("vorschau_zusatz") else 1420) - (len(Z) - 1) * lh / 2; yy = np.arange(R.H)[:, None, None]; oben = y0 - g
b *= 1 - .8 * np.clip((yy - oben + 60) / 200, 0, 1)      # dunkler Grund für die Schrift
c, a = R.verlauf([(z, y0 + i * lh, "GARABD.TTF", g, 2, i == len(Z) - 1) for i, z in enumerate(Z)] + ([(M["vorschau_zusatz"], y0 + len(Z) * lh - g * .12, "GARAIT.TTF", 84, 0, False)] if M.get("vorschau_zusatz") else []))
Image.fromarray(np.clip(b * (1 - a) + c * a, 0, 255).astype(np.uint8)).save(O / "vorschau.jpg", quality=90); print("vorschau.jpg", O.name, Z, g)
