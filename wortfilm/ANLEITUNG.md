# Wort-Filme (@wdt.social)
GitHub baut und postet jeden Tag einen Film im Tintenbuch-Stil zum Wort des Tages (`.github/workflows/tiktok-wort.yml`), ohne Claude und ohne ElevenLabs-Guthaben. Das Foto kommt weiter abends dazu.

- **Geschichten:** `drehbuch/JJJJ-MM-TT.txt`. Erste Zeile: das Wort, genau wie in der Datenbank. Danach je Einstellung `Text || Bild`. Die Bildsprache steht oben in `bilder.py`. Rund 150 Wörter ergeben gut eine Minute. Zeilen haben mindestens zwei Wörter.
- **Tage ohne Geschichte** oder mit geändertem Wort: `automatik.py` baut ein Rätsel aus Bedeutung, Beispiel und verwandten Wörtern (rund 35 Sekunden). Ernste Wörter bekommen eine stille Fassung.
- **Fakten:** nur Belegbares, Legenden als Legende nennen, Sprachstil wie in `tintenbuch/ANLEITUNG.md`.
- **Probe ohne Posten:** Actions → „TikTok-Film Wort des Tages“ → Run workflow, Tag eintragen. Der Film hängt am Lauf.
- `tintenbuch/film.py`, `nacht.py` und `toene.py` werden mitbenutzt.
