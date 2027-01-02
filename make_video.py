"""
Zitat des Tages – tägliches Video für Threads, Facebook, X, YouTube und TikTok, auf Instagram als Foto.

Ablauf (läuft jeden Morgen in GitHub Actions):
  1. Zitat des Tages aus Supabase holen (dieselbe Funktion wie die App: daily_quote)
  2. Sprachausgabe erzeugen – Zitat sofort, jeden Tag andere Stimme und andere Sätze danach
  3. Hintergrundmusik erzeugen – jeden Tag eine andere Tonart, Akkordfolge und Melodie
  4. Hochformat-Video 1080x1920 im Stil der Heute-Karte der App rendern (Pillow + ffmpeg)
  5. Video öffentlich in Supabase Storage ablegen (Bucket social-videos)
  6. Über die Buffer-API sofort posten (geplante Läufe starten ab 0:30 Uhr)

Umgebungsvariablen (GitHub Secrets):
  SUPABASE_URL, SUPABASE_SERVICE_KEY,
  BUFFER_API_KEY (Konto 1: Instagram, Threads, Facebook), BUFFER_API_KEY_2 (Konto 2: X),
  BUFFER_API_KEY_3 (Konto 3: TikTok @zdt.social.daily – nur von dort wird TikTok gepostet),
  YOUTUBE_ZDT_CLIENT_ID, YOUTUBE_ZDT_CLIENT_SECRET, YOUTUBE_ZDT_REFRESH_TOKEN (YouTube direkt, siehe youtube_tag.py)
Optional:
  MODE   = scheduled (Standard) | now | draft | render | preview
           render  = nur Video bauen
           preview = Video bauen und mit Standbildern unter preview/<commit>/ in Supabase ablegen
  DAY    = YYYY-MM-DD (Standard: heute in Berlin)
  VOICE  = feste edge-tts-Stimme statt der täglich wechselnden
  FORCE  = 1, um trotz bereits erfolgtem Posting erneut zu posten
"""

import asyncio
import datetime as dt
import json
import math
import os
import random
import re
import subprocess
import sys
import traceback
import wave
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import youtube_tag

BERLIN = ZoneInfo("Europe/Berlin")
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
BUCKET = "social-videos"
STORE_LINK = "https://play.google.com/store/apps/details?id=zitat.des.tages"
SITE_LINK = "https://wortdestages.eu"
BUFFER_API = "https://api.buffer.com"
SERVICES = ("instagram", "threads", "facebook", "twitter", "youtube", "tiktok")
# TikTok-Pause (Shadow-Ban): bis zu diesem Zeitpunkt (UTC) wird auf TikTok nichts veröffentlicht.
# Zum Beenden leeren oder in der Vergangenheit lassen.
TIKTOK_PAUSE_BIS = "2026-12-17T04:20:00+00:00"


# Tägliches Zitat auf TikTok nur auf diesem Kanal (Buffer-Konto 3). Alte bzw. andere TikTok-Kanäle
# (zitatdestagesde, zdt.social für App-Videos, wdt.social für Wort des Tages) bekommen das Tagesvideo nie.
TIKTOK_KANAL = "zdt.social.daily"


def tiktok_due(day: dt.date) -> dt.datetime:
    """Gegen Shadowbans: TikTok nicht jeden Tag auf die Minute gleich (wirkt automatisiert),
    sondern zwischen 7:35 und 9:05 Uhr – je Tag fest, damit Wiederholungsläufe dieselbe Zeit nehmen."""
    rng = random.Random(f"tiktok-{day.isoformat()}")
    return dt.datetime(day.year, day.month, day.day, 7, 35, tzinfo=BERLIN) + dt.timedelta(minutes=rng.randint(0, 90))


def tiktok_paused():
    if not TIKTOK_PAUSE_BIS:
        return False
    return dt.datetime.now(dt.timezone.utc) < dt.datetime.fromisoformat(TIKTOK_PAUSE_BIS)
# Dienste, die nur Text ohne Video bekommen. Seit 02.01.2027 keiner mehr: X und Threads zeigen ebenfalls das Video (Wunsch des Nutzers)
TEXT_ONLY = ()
POST_HOUR = 8
KEEP_DAYS = 14

W, H, FPS = 1080, 1920, 30

# Farben aus der App (Theme.kt): dunkler Hintergrund, helle Heute-Karte
BG_TOP = (21, 17, 14)
BG_BOTTOM = (54, 18, 30)
CREAM = (243, 236, 227)
CREAM_SOFT = (169, 157, 144)
CARD = (250, 246, 241)
CARD_TEXT = (30, 24, 20)
CARD_SECONDARY = (107, 95, 85)
CARD_MUTED = (159, 147, 136)
CARD_BORDER = (228, 218, 208)
SELECTED = (42, 34, 29)
ACCENT = (174, 48, 73)
ACCENT_BRIGHT = (200, 71, 94)

# Jeden Tag eine andere Farbwelt (Hintergrund oben/unten, Akzent, heller Akzent).
# Schrittweite 5 ist teilerfremd zur Anzahl -> zwei Tage hintereinander nie gleich.
PALETTES = [
    ((21, 17, 14), (54, 18, 30), (174, 48, 73), (200, 71, 94)),      # Bordeaux
    ((10, 16, 30), (22, 44, 84), (38, 92, 170), (70, 130, 210)),     # Nachtblau
    ((10, 22, 18), (20, 62, 48), (30, 120, 90), (60, 160, 120)),     # Tannengrün
    ((8, 24, 28), (12, 70, 80), (0, 118, 128), (40, 160, 170)),      # Petrol
    ((22, 12, 28), (64, 28, 78), (122, 60, 150), (160, 100, 190)),   # Aubergine
    ((26, 18, 8), (92, 56, 14), (170, 98, 16), (214, 140, 40)),      # Bernstein
    ((28, 14, 10), (96, 38, 22), (178, 70, 38), (214, 104, 70)),     # Ziegel
    ((16, 18, 22), (52, 60, 72), (78, 96, 124), (120, 140, 166)),    # Schiefer
    ((6, 20, 32), (10, 70, 110), (18, 106, 166), (60, 150, 210)),    # Ozean
    ((20, 22, 12), (62, 70, 28), (100, 114, 34), (150, 164, 70)),    # Olive
    ((30, 16, 22), (110, 50, 72), (180, 70, 112), (220, 120, 155)),  # Rosé
    ((14, 12, 30), (46, 36, 96), (90, 70, 186), (130, 112, 220)),    # Indigo
    ((24, 16, 12), (84, 46, 30), (156, 86, 46), (200, 130, 85)),     # Kupfer
    ((6, 24, 20), (8, 80, 60), (0, 124, 96), (40, 170, 135)),        # Smaragd
]
GRADIENT_CURVE = 1.3


def apply_palette(day: dt.date):
    """Setzt die Farben des Tages (deterministisch: ein erneuter Lauf am selben Tag sieht gleich aus)."""
    global BG_TOP, BG_BOTTOM, ACCENT, ACCENT_BRIGHT, GRADIENT_CURVE
    BG_TOP, BG_BOTTOM, ACCENT, ACCENT_BRIGHT = PALETTES[(day.toordinal() * 5) % len(PALETTES)]
    GRADIENT_CURVE = (0.9, 1.1, 1.3, 1.6)[(day.toordinal() * 3) % 4]

WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
WEEKDAYS_SHORT = ["MO", "DI", "MI", "DO", "FR", "SA", "SO"]
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]

# Feste Stimme der Videos; die Liste dient nur noch als Ersatz, falls sie einmal ausfällt
SOCIAL_VOICE = "de-AT-IngridNeural"
VOICES = [
    "de-DE-KatjaNeural",
    "de-DE-ConradNeural",
    "de-DE-AmalaNeural",
    "de-DE-KillianNeural",
    "de-DE-SeraphinaMultilingualNeural",
    "de-DE-FlorianMultilingualNeural",
    "de-AT-IngridNeural",
    "de-AT-JonasNeural",
]

AUTHOR_LINES = [
    "{author}.",
    "Das sagte {author}.",
    "Worte von {author}.",
    "So sah es {author}.",
    "Gesagt von {author}.",
]

# Schlusssätze mit App-Hinweis – für alle Plattformen außer TikTok
OUTROS_ADS = [
    "Jeden Tag ein neues Zitat: in der App Zitat des Tages. Kostenlos im Play Store.",
    "Mehr davon? Lade dir Zitat des Tages im Google Play Store.",
    "Speichere deine Lieblingszitate in der App Zitat des Tages. Gratis im Play Store.",
    "Welches Zitat kommt morgen? Finde es heraus, mit der App Zitat des Tages.",
    "Starte jeden Morgen mit einem Gedanken. Zitat des Tages, jetzt im Play Store.",
    "Teste dein Wissen im Zitate-Quiz. In der App Zitat des Tages, kostenlos im Play Store.",
    "Folge uns für mehr, oder hol dir gleich die App Zitat des Tages im Play Store.",
]

# Nur TikTok: bewusst keine Werbung (TikTok zeigt werbliche Videos seltener),
# stattdessen eine Frage an die Zuschauer.
OUTROS = [
    "Was denkst du darüber? Schreib es in die Kommentare.",
    "Stimmst du zu? Verrat es uns in den Kommentaren.",
    "Wem würdest du diesen Satz heute schicken?",
    "Welches Wort bleibt bei dir hängen?",
    "Kanntest du dieses Zitat schon?",
    "Nimm diesen Gedanken heute ein Stück mit.",
    "Passt das zu deinem Tag? Erzähl mal.",
]

LOG_LINES = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG_LINES.append(s)


# ---------------------------------------------------------------- Supabase

def sb_headers(extra=None):
    key = os.environ["SUPABASE_SERVICE_KEY"].strip()
    h = {"apikey": key}
    # Alte Schlüssel sind JWTs (eyJ…) und gehören zusätzlich in Authorization.
    # Neue Schlüssel (sb_secret_…) nur im apikey-Header – Supabase setzt die Rolle dann selbst.
    if key.startswith("eyJ"):
        h["Authorization"] = f"Bearer {key}"
    h.update(extra or {})
    return h


def check(r: requests.Response, what: str):
    if not r.ok:
        raise SystemExit(f"{what} fehlgeschlagen: HTTP {r.status_code} {r.text[:400]}")


def sb_url():
    return os.environ["SUPABASE_URL"].rstrip("/")


def fetch_quote(day: dt.date) -> dict:
    r = requests.post(f"{sb_url()}/rest/v1/rpc/daily_quote", headers=sb_headers(),
                      json={"d": day.isoformat()}, timeout=30)
    check(r, "Zitat laden")
    rows = r.json()
    if isinstance(rows, dict):
        rows = [rows]
    if not rows:
        raise SystemExit(f"Kein Zitat für {day} gefunden.")
    return rows[0]


def public_url(name: str) -> str:
    return f"{sb_url()}/storage/v1/object/public/{BUCKET}/{name}"


BUCKET_CONFIG = {"public": True, "file_size_limit": 52428800,
                 "allowed_mime_types": ["video/mp4", "application/json", "image/png", "image/jpeg", "text/plain", "audio/mpeg"]}


def ensure_bucket():
    r = requests.get(f"{sb_url()}/storage/v1/bucket/{BUCKET}", headers=sb_headers(), timeout=30)
    if r.ok:
        r = requests.put(f"{sb_url()}/storage/v1/bucket/{BUCKET}", headers=sb_headers(),
                         json={"id": BUCKET, "name": BUCKET, **BUCKET_CONFIG}, timeout=30)
        if not r.ok:
            log("Bucket-Einstellungen nicht aktualisiert:", r.status_code, r.text[:200])
        return
    log("Speicher-Bucket fehlt – wird angelegt.")
    r = requests.post(f"{sb_url()}/storage/v1/bucket", headers=sb_headers(),
                      json={"id": BUCKET, "name": BUCKET, **BUCKET_CONFIG}, timeout=30)
    check(r, "Bucket anlegen")


def upload_bytes(data: bytes, name: str, content_type: str):
    r = requests.post(f"{sb_url()}/storage/v1/object/{BUCKET}/{name}",
                      headers=sb_headers({"Content-Type": content_type, "x-upsert": "true",
                                          "Cache-Control": "max-age=300"}),
                      data=data, timeout=120)
    check(r, f"Hochladen von {name}")
    return public_url(name)


def upload(path: Path, name: str, content_type: str):
    return upload_bytes(path.read_bytes(), name, content_type)


def posted_info(day: dt.date) -> dict:
    """Was heute schon gepostet wurde (pro Plattform), damit ein zweiter Lauf nichts doppelt postet."""
    r = requests.get(f"{sb_url()}/storage/v1/object/{BUCKET}/{day.isoformat()}.posted.json",
                     headers=sb_headers(), timeout=20)
    if not r.ok:
        return {}
    try:
        return r.json()
    except ValueError:
        return {}


def mark_posted(day: dt.date, info: dict):
    upload_bytes(json.dumps(info, ensure_ascii=False, indent=2).encode(),
                 f"{day.isoformat()}.posted.json", "application/json")


def cleanup_old(today: dt.date):
    """Alte Videos löschen, damit der Speicher klein bleibt (Buffer braucht sie nur bis zum Posten)."""
    r = requests.post(f"{sb_url()}/storage/v1/object/list/{BUCKET}", headers=sb_headers(),
                      json={"prefix": "", "limit": 1000}, timeout=30)
    if not r.ok:
        log("Aufräumen übersprungen:", r.status_code, r.text[:200])
        return
    old = []
    for obj in r.json():
        m = re.match(r"(\d{4}-\d{2}-\d{2})", obj.get("name", ""))
        if m and (today - dt.date.fromisoformat(m.group(1))).days > KEEP_DAYS:
            old.append(obj["name"])
    if old:
        requests.delete(f"{sb_url()}/storage/v1/object/{BUCKET}", headers=sb_headers(),
                        json={"prefixes": old}, timeout=30)
        log(f"{len(old)} alte Dateien gelöscht.")


# ---------------------------------------------------------------- Sprache

async def _tts(text: str, path: Path, voice: str):
    """Sprache speichern und die Zeitpunkte der einzelnen Wörter mitschreiben."""
    import edge_tts
    try:
        com = edge_tts.Communicate(text, voice, rate="+8%", boundary="WordBoundary")
    except TypeError:  # ältere edge-tts-Versionen liefern Wortgrenzen ohnehin
        com = edge_tts.Communicate(text, voice, rate="+8%")
    words = []
    with open(path, "wb") as f:
        async for chunk in com.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append((chunk["offset"] / 1e7, chunk["text"]))
    if path.stat().st_size < 1000:
        raise RuntimeError("keine Audiodaten erhalten")
    return words


APP_VOICE = "de-DE-SeraphinaMultilingualNeural"


def app_audio(quote: dict, day: dt.date):
    """Vorlese-Aufnahme für die App (immer Seraphina): audio/<Tag>.mp3. Fehler stoppen den Lauf nicht."""
    try:
        p = OUT / "app-audio.mp3"
        asyncio.run(_tts(f"{quote['text']} … {quote['author']}", p, APP_VOICE))
        log("Vorlese-Aufnahme online:", upload(p, f"audio/{day.isoformat()}.mp3", "audio/mpeg"))
    except Exception as e:
        log("Vorlese-Aufnahme fehlgeschlagen:", e)


def speak(clips: dict, day: dt.date):
    """Alle Sätze mit derselben Stimme sprechen; fällt eine Stimme aus, die nächste nehmen."""
    # Immer dieselbe Stimme (die vom 8. 12. 2026); nur wenn sie ausfällt, springt eine andere ein
    fixed = os.environ.get("VOICE") or SOCIAL_VOICE
    voices = [fixed] + [v for v in VOICES if v != fixed]
    for voice in voices:
        try:
            result = {}
            for name, text in clips.items():
                p = OUT / f"{name}.mp3"
                for attempt in range(2):
                    try:
                        words = asyncio.run(_tts(text, p, voice))
                        break
                    except Exception:
                        if attempt == 1:
                            raise
                result[name] = (p, duration(p), words)
            log("Stimme:", voice)
            return result
        except Exception as e:
            log(f"Stimme {voice} fehlgeschlagen ({e}) – nehme die nächste.")
    raise SystemExit("Keine Stimme verfügbar.")


def duration(path: Path) -> float:
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


def norm(s: str) -> str:
    return re.sub(r"[^\wäöüß]", "", s.lower())


def word_times(words: list, bounds: list, clip_dur: float):
    """Ordnet jedem angezeigten Wort den Zeitpunkt zu, an dem es gesprochen wird."""
    times, j = [], 0
    for w in words:
        nw, found = norm(w), None
        if nw:
            for k in range(j, min(j + 4, len(bounds))):
                nb = norm(bounds[k][1])
                if nb and (nb in nw or nw in nb):
                    found = k
                    break
        if found is not None:
            times.append(bounds[found][0])
            j = found + 1
        else:
            times.append(None)
    if all(t is None for t in times):
        # Keine Wortgrenzen: gleichmäßig nach Zeichenzahl verteilen
        total = sum(len(w) + 1 for w in words) or 1
        acc, times = 0, []
        for w in words:
            times.append(0.1 + (clip_dur - 0.4) * acc / total)
            acc += len(w) + 1
        return times
    last = 0.0
    for i, t in enumerate(times):
        if t is None:
            times[i] = last + 0.2
        last = times[i]
    return times


# ---------------------------------------------------------------- Musik

MUSIC_FILE = Path(__file__).parent / "assets" / "musik.mp3"
# Gleichmäßiger Teil des Stücks (danach eine Pause bei ca. 127 s): jeden Tag ein anderer Ausschnitt daraus
MUSIC_FROM, MUSIC_TO = 8.0, 124.0


def make_music(path: Path, seconds: float, rng: random.Random):
    """Hintergrundmusik: „Candlelit Relic“ (ElevenLabs, lizenziert), jeden Tag ab einer anderen Stelle."""
    start = rng.uniform(MUSIC_FROM, max(MUSIC_FROM, MUSIC_TO - seconds))
    log(f"Musik: ab {start:.1f} s")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.2f}", "-t", f"{seconds:.2f}", "-i", str(MUSIC_FILE),
                    "-af", f"afade=t=in:d=1.2,afade=t=out:st={max(0.0, seconds - 1.5):.2f}:d=1.5",
                    "-ar", "44100", "-ac", "2", str(path)], check=True)

# ---------------------------------------------------------------- Schriften

def font_file(pattern: str) -> str:
    return subprocess.check_output(["fc-match", "-f", "%{file}", pattern]).decode().strip()


class Fonts:
    """Dieselben Schriften wie die App unter Android: Noto Serif für Zitate, Roboto für den Rest."""

    def __init__(self):
        self.serif = font_file("Noto Serif:style=Regular")
        self.serif_bold = font_file("Noto Serif:style=Bold")
        self.sans = font_file("Roboto:style=Regular")
        self.sans_medium = font_file("Roboto:style=Medium")
        self.sans_italic = font_file("Roboto:style=Italic")
        log("Schriften:", self.serif, self.sans, self.sans_medium)

    @staticmethod
    def get(path, size):
        return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- Bildaufbau

def lerp(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient_bg():
    col = np.linspace(0, 1, H)[:, None]
    top, bottom = np.array(BG_TOP), np.array(BG_BOTTOM)
    grad = top + (bottom - top) * (col ** GRADIENT_CURVE)
    arr = np.repeat(grad[:, None, :], W, axis=1).astype(np.uint8)
    return Image.fromarray(arr.reshape(H, W, 3), "RGB")


def spaced(draw, xy, text, font, fill, spacing):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + spacing


def spaced_width(text, font, spacing):
    return sum(font.getlength(ch) for ch in text) + spacing * (len(text) - 1)


def wrap_words(words, font, max_width):
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if not cur or font.getlength(test) <= max_width:
            cur.append(w)
        else:
            lines.append(cur)
            cur = [w]
    if cur:
        lines.append(cur)
    return lines


def rounded_icon(path: Path, size: int):
    icon = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.26), fill=255)
    icon.putalpha(mask)
    return icon


CARD_X, CARD_W, PAD = 56, W - 112, 62
CARD_TOP = 330
CARD_MAX_BOTTOM = 1450
TITLE_Y = 118
HINT_W = W - 200
MIN_QUOTE = 40  # kleinste Zitatschrift
STRIP_H = 150


class Card:
    """Die Heute-Karte der App: Wochenleiste, Kopfzeile, Anführungszeichen, Zitat, Autor."""

    def __init__(self, quote: dict, day: dt.date, fonts: Fonts):
        self.fonts = fonts
        self.text = " ".join(quote["text"].split())
        self.author = quote["author"].strip()
        self.source = (quote.get("source") or "").strip()
        self.words = self.text.split()
        inner = CARD_W - 2 * PAD

        self.qm_font = fonts.get(fonts.serif_bold, 150)
        qb = self.qm_font.getbbox("”")
        self.qm_h = qb[3] - qb[1]
        self.qm_y = STRIP_H + 126 + 34
        self.quote_top = self.qm_y + self.qm_h - 18

        self.author_font = fonts.get(fonts.sans, 44)
        self.source_font = fonts.get(fonts.sans_italic, 34)
        self.author_lines = [" ".join(l) for l in wrap_words(f"— {self.author}".split(), self.author_font, inner)]
        self.source_lines = [" ".join(l) for l in wrap_words(self.source.split(), self.source_font, inner)] if self.source else []

        # größte Schrift, bei der die Karte noch passt
        for size in range(74, MIN_QUOTE - 2, -2):
            font = fonts.get(fonts.serif, size)
            lines = wrap_words(self.words, font, inner)
            lh = int(size * 1.34)
            if self._height(lh * len(lines)) + CARD_TOP <= CARD_MAX_BOTTOM:
                break
        self.q_font, self.q_lines, self.q_lh = font, lines, lh
        self.height = self._height(lh * len(lines))

        # Wortpositionen (relativ zur Karte)
        self.positions = []
        for li, line in enumerate(self.q_lines):
            x = PAD
            for w in line:
                self.positions.append((x, self.quote_top + li * lh))
                x += font.getlength(w + " ")
        self.author_y = self.quote_top + lh * len(self.q_lines) + 34
        self.source_y = self.author_y + 58 * len(self.author_lines) + 6
        self.image = self._draw_static(day)

    def _height(self, quote_h):
        h = self.quote_top + quote_h + 34 + 58 * len(self.author_lines)
        if self.source_lines:
            h += 6 + 46 * len(self.source_lines)
        return h + 64

    def _draw_static(self, day):
        f = self.fonts
        img = Image.new("RGBA", (CARD_W, self.height), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, CARD_W - 1, self.height - 1], radius=58, fill=CARD + (255,))

        # Wochenleiste wie oben in der App, heute dunkel hinterlegt
        col_w = (CARD_W - 40) / 7
        lab_font, num_font = f.get(f.sans, 30), f.get(f.sans, 46)
        for i in range(7):
            dd = day - dt.timedelta(days=6 - i)
            cx = 20 + col_w * (i + 0.5)
            today = i == 6
            if today:
                d.rounded_rectangle([cx - 56, 24, cx + 56, STRIP_H - 18], radius=30, fill=SELECTED + (255,))
            lab = WEEKDAYS_SHORT[dd.weekday()]
            num = str(dd.day)
            d.text((cx - lab_font.getlength(lab) / 2, 40), lab, font=lab_font,
                   fill=(CARD if today else CARD_SECONDARY) + (255,))
            d.text((cx - num_font.getlength(num) / 2, 78), num, font=num_font,
                   fill=(CARD if today else CARD_TEXT) + (255,))
        d.line([(0, STRIP_H), (CARD_W, STRIP_H)], fill=CARD_BORDER + (255,), width=3)

        # Kopfzeile: ZITAT DES TAGES ............ 27. Oktober
        kick = f.get(f.sans_medium, 31)
        spaced(d, (PAD, STRIP_H + 52), "ZITAT DES TAGES", kick, CARD_SECONDARY + (255,), 5)
        date_font = f.get(f.sans, 34)
        date = f"{day.day}. {MONTHS[day.month - 1]}"
        d.text((CARD_W - PAD - date_font.getlength(date), STRIP_H + 48), date, font=date_font,
               fill=CARD_SECONDARY + (255,))
        d.line([(PAD, STRIP_H + 126), (CARD_W - PAD, STRIP_H + 126)], fill=CARD_BORDER + (255,), width=3)

        # rosa Anführungszeichen
        qb = self.qm_font.getbbox("”")
        d.text((PAD - qb[0], self.qm_y - qb[1]), "”", font=self.qm_font,
               fill=lerp(CARD, ACCENT_BRIGHT, 0.6) + (255,))
        return img


def app_hint(fonts: Fonts, line2: str = "kostenlos im Google Play Store"):
    """Schlichter Hinweis auf die App (bewusst kein Button – im Video kann man nicht klicken)."""
    icon_size, gap = 96, 28
    t1 = fonts.get(fonts.serif, 44)
    t2 = fonts.get(fonts.sans, 32)
    line1 = "Die App „Zitat des Tages“"
    text_w = int(max(t1.getlength(line1), t2.getlength(line2)))
    icon_path = ROOT / "assets" / "app-icon.png"
    has_icon = icon_path.exists()
    hw = text_w + (icon_size + gap if has_icon else 0)
    img = Image.new("RGBA", (hw, icon_size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 0
    if has_icon:
        img.alpha_composite(rounded_icon(icon_path, icon_size), (0, 0))
        x = icon_size + gap
    d.text((x, -4), line1, font=t1, fill=CREAM + (255,))
    d.text((x, 56), line2, font=t2, fill=CREAM_SOFT + (255,))
    return img


def store_hint(fonts: Fonts, text: str = ""):
    """Nur TikTok: Frage an die Zuschauer unter der Karte (keine Werbung für App oder Store)."""
    t1 = fonts.get(fonts.serif, 44)
    lines = [" ".join(l) for l in wrap_words(text.split(), t1, HINT_W)] or [""]
    lh = 60
    hw = int(max(t1.getlength(l) for l in lines)) + 4
    img = Image.new("RGBA", (max(hw, 1), lh * len(lines)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        d.text(((hw - t1.getlength(l)) / 2, i * lh - 4), l, font=t1, fill=CREAM + (255,))
    return img


# ---------------------------------------------------------------- Video

def static_frame(card: "Card", fonts: "Fonts", ads: bool, outro: str, bg=None, hint=None):
    """Alles, was sich im Video nicht bewegt: Hintergrund, Überschrift, Karte, Autor, App-Hinweis.
    bg=None: Farbverlauf; sonst die übergebene Fläche (z. B. transparent fürs Vorschaubild)."""
    bg = gradient_bg() if bg is None else bg
    title_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title_layer)
    tfont = fonts.get(fonts.serif, 84)
    title = "Zitat des Tages"
    td.text(((W - tfont.getlength(title)) / 2, TITLE_Y), title, font=tfont, fill=CREAM + (255,))
    td.rounded_rectangle([W / 2 - 60, TITLE_Y + 134, W / 2 + 60, TITLE_Y + 144], radius=5, fill=ACCENT_BRIGHT + (255,))
    bg_title = bg.copy()
    bg_title.paste(title_layer, (0, 0), title_layer)

    shadow = Image.new("RGBA", (CARD_W + 80, card.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([40, 52, CARD_W + 40, card.height + 52], radius=58, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))

    if hint is None:
        hint = app_hint(fonts) if ads else store_hint(fonts, outro)
    hint_x = (W - hint.width) // 2
    hint_y = min(CARD_TOP + card.height + 64, H - hint.height - 320)

    static = bg_title.copy()
    static.paste(shadow, (CARD_X - 40, CARD_TOP - 40), shadow)
    static.paste(card.image, (CARD_X, CARD_TOP), card.image)
    static.paste(hint, (hint_x, hint_y), hint)
    # Autor und Quelle stehen von Anfang an da – jedes Bild (auch das Vorschaubild) zeigt das ganze Zitat
    sd = ImageDraw.Draw(static)
    for i, line in enumerate(card.author_lines):
        sd.text((CARD_X + PAD, CARD_TOP + card.author_y + i * 58), line, font=card.author_font, fill=ACCENT)
    for i, line in enumerate(card.source_lines):
        sd.text((CARD_X + PAD, CARD_TOP + card.source_y + i * 46), line, font=card.source_font, fill=CARD_MUTED)
    return static


THUMB_MS = 3000  # wird in render() auf das passende Bild gesetzt


def render(quote: dict, day: dt.date, ads: bool = True) -> Path:
    """ads=True: mit App-Hinweis (alle Plattformen), ads=False: ohne Werbung (nur TikTok)."""
    OUT.mkdir(exist_ok=True)
    apply_palette(day)
    fonts = Fonts()
    rng = random.Random(day.toordinal() * 7919)
    o = day.toordinal()
    author = quote["author"].strip()
    card = Card(quote, day, fonts)

    # --- Sprache: das Zitat kommt sofort; Autor- und Schlusssatz wechseln täglich
    # (der Reihe nach, damit es nie zweimal hintereinander gleich ist)
    clips = {
        "quote": card.text,
        "author": AUTHOR_LINES[o % len(AUTHOR_LINES)].format(author=author),
        "outro": (lambda L: L[(o * 3) % len(L)])(OUTROS_ADS if ads else OUTROS),
    }
    names = list(clips)
    spoken = speak(clips, day)
    gaps = {"quote": 0.25, "author": 0.3, "outro": 0.9}
    t = 0.5
    timeline = {}
    for name in names:
        p, dur, words = spoken[name]
        timeline[name] = (t, dur, p, words)
        t += dur + gaps[name]
    total = t

    q_start, q_dur, _, bounds = timeline["quote"]
    w_times = [q_start + x - 0.05 for x in word_times(card.words, bounds, q_dur)]
    # Vorschaubild: kurz nachdem das Zitat ganz vorgelesen ist (alle Wörter wieder ruhig, Autor sichtbar)
    global THUMB_MS
    THUMB_MS = int((q_start + q_dur + 0.6) * 1000)

    # --- Musik + Stimme mischen (Musik wird unter der Stimme leiser)
    music = OUT / "music.wav"
    make_music(music, total + 0.5, rng)
    audio = OUT / "audio.m4a"
    inputs, filters = [], []
    for i, name in enumerate(names):
        start, _, p, _ = timeline[name]
        inputs += ["-i", str(p)]
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(start * 1000)}:all=1[v{i}]")
    inputs += ["-i", str(music)]
    voices_in = "".join(f"[v{i}]" for i in range(len(names)))
    filters += [
        f"{voices_in}amix=inputs={len(names)}:normalize=0,apad,asplit=2[voice][key]",
        f"[{len(names)}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.24[mus]",
        "[mus][key]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=400[duck]",
        "[voice][duck]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]",
    ]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "[aout]", "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "192k", str(audio)], check=True)

    static = static_frame(card, fonts, ads, clips["outro"])
    # Ende des gesprochenen Worts = Beginn des nächsten
    w_ends = w_times[1:] + [w_times[-1] + 0.45] if w_times else []

    # --- Bilder rendern und direkt an ffmpeg geben
    video = OUT / (f"{day.isoformat()}.mp4" if ads else f"{day.isoformat()}-tiktok.mp4")
    enc = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(audio),
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(video),
    ], stdin=subprocess.PIPE)
    n = int(total * FPS)
    for fi in range(n):
        tt = fi / FPS
        frame = static.copy()
        d = ImageDraw.Draw(frame)

        # Das ganze Zitat steht immer da; das gerade gesprochene Wort leuchtet rot auf (Karaoke)
        for w, (x, y), wt, we in zip(card.words, card.positions, w_times, w_ends):
            if tt < wt:
                col = CARD_TEXT
            elif tt < we:
                col = lerp(CARD_TEXT, ACCENT, (tt - wt) / 0.08)
            else:
                col = lerp(ACCENT, CARD_TEXT, (tt - we) / 0.3)
            d.text((CARD_X + x, CARD_TOP + y), w, font=card.q_font, fill=col)
        enc.stdin.write(frame.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg ist fehlgeschlagen.")
    log(f"Video fertig: {video} ({total:.1f} s, {video.stat().st_size / 1e6:.1f} MB)")
    return video


def youtube_fassung(video: Path, quote: dict, day: dt.date) -> Path:
    """Nur für YouTube: unter „Die App …“ steht „Link im Kanalprofil“ statt des Play Stores. Die anderen Plattformen
    behalten das Original. Der Bereich unter der Karte bewegt sich nicht, deshalb genügt ein Ausschnitt darüber."""
    from yt_bild import einblenden
    try:
        apply_palette(day)
        fonts = Fonts()
        card = Card(quote, day, fonts)
        alt, neu = app_hint(fonts), app_hint(fonts, "kostenlos, Link im Kanalprofil")
        y = min(CARD_TOP + card.height + 64, H - alt.height - 320)
        if y < CARD_TOP + card.height + 10:  # sehr langes Zitat: Hinweis läge auf der Karte
            return video
        bg = static_frame(card, fonts, True, "", hint=Image.new("RGBA", alt.size, (0, 0, 0, 0))).convert("RGBA")
        bg.alpha_composite(neu, ((W - neu.width) // 2, y))
        b = max(alt.width, neu.width) // 2 + 12
        kasten = (W // 2 - b, y - 8, W // 2 + b, y + alt.height + 12)
        bild = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bild.paste(bg.crop(kasten), kasten[:2])
        return einblenden(video, bild, video.with_name(f"{day.isoformat()}-youtube.mp4"))
    except Exception:
        log("Hinweis im Bild nicht möglich, YouTube bekommt das Original:", traceback.format_exc())
        return video


def preview_images(video: Path):
    """Standbilder zum Prüfen: Übersicht über das ganze Video, letztes Bild, Tonspur."""
    total = duration(video)
    sheet, final, wave_img = OUT / "sheet.png", OUT / "final.png", OUT / "wave.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf",
                    f"fps={10 / total:.4f},scale=360:-1,tile=5x2", "-frames:v", "1", str(sheet)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0, total - 0.5):.2f}", "-i", str(video),
                    "-frames:v", "1", str(final)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-filter_complex",
                    "showwavespic=s=1600x300", "-frames:v", "1", str(wave_img)], check=True)
    return [sheet, final, wave_img]


# ---------------------------------------------------------------- Texte

# Emojis, Fragen, Hinweise und Hashtags wechseln täglich (und je Plattform), damit kein Post wie der andere aussieht
LEAD_EMOJIS = ["✨", "🌿", "💭", "📖", "🕊️", "🌅", "🍃", "💫", "🌙", "☕", "🌻", "🖋️", "🌊", "🌸", "⭐", "🔥"]
CTA_EMOJIS = ["📲", "👉", "📱", "💡", "🔔", "⬇️", "🙌", "💌"]

CTAS = [
    "Jeden Tag ein neues Zitat: Die App „Zitat des Tages“ gibt es kostenlos im Play Store",
    "Hol dir dein tägliches Zitat aufs Handy – mit der App „Zitat des Tages“",
    "Mehr Zitate, Quiz und Community in der App „Zitat des Tages“",
    "Starte jeden Morgen mit einem Gedanken – „Zitat des Tages“, kostenlos im Play Store",
    "Lieblingszitate sammeln und teilen: „Zitat des Tages“ im Google Play Store",
    "Morgen wartet schon das nächste Zitat – in der App „Zitat des Tages“",
]

QUESTIONS = [
    "Was bedeutet dieser Satz für dich?",
    "Stimmst du zu?",
    "Wem würdest du das heute schicken?",
    "Welches Wort bleibt bei dir hängen?",
    "Kanntest du dieses Zitat schon?",
    "Passt das zu deinem Tag?",
    "Schreib uns deine Gedanken dazu!",
]

HASHTAG_POOL = [
    "#zitate", "#zitat", "#weisheit", "#lebensweisheiten", "#gedanken", "#inspiration", "#motivation",
    "#achtsamkeit", "#nachdenken", "#sprüche", "#worte", "#philosophie", "#literatur", "#mindset",
    "#denkanstoß", "#spruchdestages", "#lebensweisheit", "#zitatezumnachdenken", "#tagesimpuls",
    "#positivdenken", "#gedankenzumtag", "#weisheiten",
]

# Anzahl Hashtags je Plattform (Threads erlaubt nur ein Thema, bei X kosten sie Zeichen)
HASHTAG_COUNT = {"instagram": 8, "facebook": 3, "threads": 1, "twitter": 2, "youtube": 3, "tiktok": 3}
# TikTok: wenige, zum Inhalt passende Hashtags (Massen-Tags wie #motivation/#mindset wirken wie Spam)
TIKTOK_TAGS = ["#zitate", "#weisheit", "#philosophie", "#gedanken", "#literatur", "#lebensweisheit"]
SERVICE_OFFSET = {"instagram": 0, "facebook": 3, "threads": 6, "twitter": 9, "youtube": 12, "tiktok": 15}


def youtube_thumbnail(quote: dict, day: dt.date) -> Image.Image:
    """Vorschaubild für YouTube (ohne Ton/Video): ruhiges Bild mit dem ganzen Zitat. Überschrift, Karte und
    App-Hinweis rücken in die Mitte, weil YouTube die Shorts-Kacheln oben und unten abschneidet."""
    apply_palette(day)
    fonts = Fonts()
    card = Card(quote, day, fonts)
    layer = static_frame(card, fonts, True, "", bg=Image.new("RGBA", (W, H), (0, 0, 0, 0)))
    d = ImageDraw.Draw(layer)
    for w, (x, y) in zip(card.words, card.positions):
        d.text((CARD_X + x, CARD_TOP + y), w, font=card.q_font, fill=CARD_TEXT + (255,))
    box = layer.getbbox()
    content = layer.crop(box)
    safe_w, safe_h = W - 90, 1360
    f = min(1.0, safe_w / content.width, safe_h / content.height)
    if f < 1:
        content = content.resize((int(content.width * f), int(content.height * f)), Image.LANCZOS)
    out = gradient_bg().convert("RGBA")
    out.alpha_composite(content, ((W - content.width) // 2, (H - content.height) // 2))
    return out.convert("RGB")


def hashtag(author: str) -> str:
    tag = re.sub(r"[^\wäöüÄÖÜß]", "", author.title())
    return f"#{tag}" if tag else ""


def pick(items, day: dt.date, service: str, step: int):
    """Der Reihe nach mit einer Schrittweite, die teilerfremd zur Länge ist → zwei Tage hintereinander nie gleich."""
    return items[(day.toordinal() * step + SERVICE_OFFSET.get(service, 0)) % len(items)]


def hashtags(quote: dict, day: dt.date, service: str) -> str:
    n = HASHTAG_COUNT.get(service, 3)
    rng = random.Random(f"{day.isoformat()}-{service}")
    tags = []
    if service not in ("threads", "twitter", "tiktok"):  # TikTok: kein Markenname, wirkt sonst werblich
        tags.append("#zitatdestages")
    author_tag = hashtag(quote["author"].strip())
    if author_tag and service != "threads":
        tags.append(author_tag)
    if service == "tiktok":
        tags = ["#zitate"] + [author_tag] if author_tag else ["#zitate"]
        tags += [t for t in rng.sample(TIKTOK_TAGS, len(TIKTOK_TAGS)) if t not in tags]
    tags += [t for t in rng.sample(HASHTAG_POOL, len(HASHTAG_POOL)) if t not in tags]
    tags = tags[:n]
    if service == "youtube":
        tags.insert(0, "#shorts")
    return " ".join(tags)


def x_length(s: str) -> int:
    """Zeichen, wie X sie zählt: Links = 23, Emojis = 2."""
    s = re.sub(r"https?://\S+", "x" * 23, s)
    return sum(2 if ord(c) > 0xFFFF else 1 for c in s)


def caption(quote: dict, service: str, day: dt.date) -> str:
    text = " ".join(quote["text"].split())
    author = quote["author"].strip()
    lead = pick(LEAD_EMOJIS, day, service, 5)
    cta_emoji = pick(CTA_EMOJIS, day, service, 3)
    cta = pick(CTAS, day, service, 5)
    question = pick(QUESTIONS, day, service, 3)
    tags = hashtags(quote, day, service)
    body = f"{lead} „{text}“\n— {author}"
    if quote.get("funny"):  # freitags: lustiges Zitat
        body = f"😄 Freitags-Kracher\n\n{body}"
    page = f"{SITE_LINK}/zitat/{day.isoformat()}/"  # Einzelseite mit Vorschaubild, zeigt bei Links eine Vorschau-Karte

    if service == "instagram":
        return f"{body}\n\n{question}\n\n{cta_emoji} {cta} – Link in der Bio.\n\n{tags}"
    if service == "tiktok":
        # Bewusst ohne App-, Store- oder Link-Hinweis: werbliche Beschreibungen bremsen die Reichweite.
        return f"{body}\n\n{question}\n\n{tags}"
    if service == "threads":
        # Gegen Shadowbans: keine Links, nur ein Thema-Hashtag
        return f"{body}\n\n{question}\n\n{tags}"
    if service == "youtube":
        return f"{body}\n\n{cta_emoji} {cta}:\n{STORE_LINK}\n\n📖 Zum Teilen: {page}\n\n{question}\n\n{tags}"
    if service == "twitter":
        # X: höchstens 280 Zeichen – notfalls erst Hashtags, dann den Hinweis weglassen, zuletzt kürzen
        # Gegen Shadowbans: keine Links im Post
        options = [
            f"{body}\n\n{question}\n\n{tags}",
            f"{body}\n\n{tags}",
            body,
        ]
        for o in options:
            if x_length(o) <= 275:
                return o
        room = 270 - x_length(f"{lead} „“\n— {author}") - 1
        return f"{lead} „{text[:room].rsplit(' ', 1)[0]}…“\n— {author}"
    # facebook
    return f"{body}\n\n{question}\n\n📖 Zum Teilen: {page}\n\n{cta_emoji} {cta}:\n{STORE_LINK}\n\n{tags}"


def youtube_title(quote: dict) -> str:
    text = " ".join(quote["text"].split())
    author = quote["author"].strip()
    title = f"„{text}“ – {author}"
    limit = 100 - len(" #shorts")
    if len(title) > limit:
        room = limit - len(f"„…“ – {author}")
        title = f"„{text[:max(10, room)].rsplit(' ', 1)[0]}…“ – {author}"
    return title[:limit] + " #shorts"


# ---------------------------------------------------------------- Buffer

def buffer_keys():
    """Ein Schlüssel pro Buffer-Konto (Konto 1: Instagram, Threads, Facebook – Konto 2: X, YouTube, TikTok)."""
    return [k.strip() for k in (os.environ.get("BUFFER_API_KEY"), os.environ.get("BUFFER_API_KEY_2"),
                                os.environ.get("BUFFER_API_KEY_3")) if k and k.strip()]


def gql(key: str, query: str, variables=None):
    r = requests.post(BUFFER_API, json={"query": query, "variables": variables or {}},
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, timeout=60)
    try:
        data = r.json()
    except ValueError:
        raise RuntimeError(f"Buffer HTTP {r.status_code}: {r.text[:300]}")
    if data.get("errors"):
        raise RuntimeError("; ".join(e.get("message", str(e)) for e in data["errors"]))
    if not r.ok:
        raise RuntimeError(f"Buffer HTTP {r.status_code}: {r.text[:300]}")
    return data["data"]


def buffer_channels():
    channels = []
    for n, key in enumerate(buffer_keys(), start=1):
        try:
            orgs = gql(key, "{ account { organizations { id name } } }")["account"]["organizations"]
            for org in orgs:
                res = gql(key, """query Channels($org: OrganizationId!) {
                    channels(input: { organizationId: $org }) { id name displayName service isDisconnected }
                }""", {"org": org["id"]})
                for c in res["channels"]:
                    c["_key"] = key
                    c["_account"] = n
                    channels.append(c)
        except Exception as e:
            log(f"Buffer-Konto {n} nicht erreichbar: {e}")
    return channels


CREATE_POST = """mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    __typename
    ... on PostActionSuccess { post { id status dueAt } }
    ... on MutationError { message }
  }
}"""


def metadata_for(service: str, quote: dict):
    if service == "instagram":
        return {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    if service == "facebook":
        return {"facebook": {"type": "reel"}}
    if service == "youtube":
        return {"youtube": {"title": youtube_title(quote), "categoryId": "22", "madeForKids": False,
                            "notifySubscribers": True}}
    return None


def iso_utc(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def timing_options(mode: str, due: dt.datetime):
    """Wie Buffer den Post veröffentlichen soll – mit Ausweichlösung bei 'now'."""
    if mode == "draft":
        return [{"mode": "addToQueue", "saveToDraft": True}]
    if mode == "now":
        # fest auf "in 2 Minuten" einplanen (prüft dieselbe Funktion wie das tägliche 8-Uhr-Posting);
        # nimmt Buffer das nicht an, wird sofort geteilt
        soon = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2)
        return [{"mode": "customScheduled", "dueAt": iso_utc(soon)}, {"mode": "shareNow"}]
    return [{"mode": "customScheduled", "dueAt": iso_utc(due)}]


def create_post(channel: dict, text: str, video_url: str, mode: str, due: dt.datetime, quote: dict, bild_url: str = ""):
    """bild_url: Foto statt Video posten"""
    service = channel["service"]
    base = {"channelId": channel["id"], "text": text, "schedulingType": "automatic"}
    if service not in TEXT_ONLY:
        base["assets"] = [{"video": {"url": video_url, "metadata": {"thumbnailOffset": THUMB_MS}}}]
    meta = metadata_for(service, quote)
    if bild_url:
        base["assets"] = [{"image": {"url": bild_url}}]
        meta = {"instagram": {"type": "post", "shouldShareToFeed": True}} if service == "instagram" else None
    errors = []
    for timing in timing_options(mode, due):
        for m in ([meta, None] if meta else [None]):
            inp = {**base, **timing, **({"metadata": m} if m else {})}
            try:
                res = gql(channel["_key"], CREATE_POST, {"input": inp})["createPost"]
            except RuntimeError as e:
                errors.append(f"{timing['mode']}{'' if m else ' ohne Zusatzangaben'}: {e}")
                continue
            if res["__typename"] == "PostActionSuccess":
                for err in errors:
                    log(f"  {service}: vorher abgelehnt – {err}")
                return res["post"]
            errors.append(f"{timing['mode']}: {res.get('message') or res['__typename']}")
    raise RuntimeError(" | ".join(errors))


# ---------------------------------------------------------------- Ablauf

POST_STATUS = """query PostStatus($id: PostId!) {
  post(input: { id: $id }) { id status dueAt externalLink error { message } }
}"""


PLATFORM = {"twitter": "x"}  # so heißen die Plattformen im Admin-Dashboard


def record_social(day: dt.date, rows: list):
    """Ergebnis je Plattform in die Tabelle social_posts schreiben (Historie im Admin-Dashboard)."""
    if not rows:
        return
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    # PostgREST verlangt in einer Sammelanfrage überall dieselben Felder
    body = [{"day": day.isoformat(), "updated_at": now, "link": None, "message": None, "post_id": None,
             **r, "platform": PLATFORM.get(r["platform"], r["platform"])} for r in rows]
    try:
        r = requests.post(f"{sb_url()}/rest/v1/social_posts",
                          headers=sb_headers({"Content-Type": "application/json",
                                              "Prefer": "resolution=merge-duplicates"}),
                          json=body, timeout=30)
        if not r.ok:
            log("Historie nicht gespeichert:", r.status_code, r.text[:200])
    except Exception as e:
        log("Historie nicht gespeichert:", e)


def report_status(day: dt.date):
    """Fragt bei Buffer nach, was aus den Posts des Tages geworden ist (veröffentlicht, Fehler, …)."""
    posts = posted_info(day).get("posts", {})
    if not posts:
        log("Für diesen Tag sind keine Posts vermerkt.")
        return
    keys = {c["id"]: c["_key"] for c in buffer_channels()}
    rows = []
    for channel_id, info in posts.items():
        service = info.get("service") or "?"
        if channel_id == youtube_tag.ID:
            try:
                status, url, err = youtube_tag.status(info["id"])
                log(f"{service}: {status} {url or ''}" + (f" – Fehler: {err}" if err else ""))
                rows.append({"platform": service, "status": status, "link": url, "message": err, "post_id": info["id"]})
            except Exception as e:
                log(f"{service}: Status nicht abrufbar ({e})")
            continue
        if service == "youtube" and youtube_tag.ID in posts:
            continue  # abgelehnter Buffer-Beitrag, inzwischen direkt hochgeladen
        key = keys.get(channel_id)
        if not key:
            log(f"{service}: Kanal nicht mehr gefunden")
            continue
        try:
            p = gql(key, POST_STATUS, {"id": info["id"]})["post"]
            err = (p.get("error") or {}).get("message")
            log(f"{service}: {p.get('status')} {p.get('externalLink') or ''}" + (f" – Fehler: {err}" if err else ""))
            status = {"sent": "sent", "error": "failed"}.get(p.get("status"), "scheduled")
            rows.append({"platform": service, "status": status, "link": p.get("externalLink"),
                         "message": err, "post_id": info["id"]})
        except Exception as e:
            log(f"{service}: Status nicht abrufbar ({e})")
    record_social(day, rows)


def instagram_foto(quote: dict, day: dt.date) -> Path:
    """Zitat des Tages als Foto im Format 4:5. Auf Instagram gibt es statt des Tagesvideos ein Foto (Wunsch des Nutzers vom 27.12.2026)."""
    import tagesfoto
    p = OUT / f"{day}-zitat-instagram.jpg"
    tagesfoto.zitat_bild(quote, day).crop((0, 285, W, 285 + 1350)).save(p, "JPEG", quality=95, subsampling=0)      # aller Text steht zwischen y 296 und 1620
    return p


def run(mode: str, day: dt.date, now: dt.datetime):
    global THUMB_MS
    due = dt.datetime(day.year, day.month, day.day, POST_HOUR, 0, tzinfo=BERLIN)
    if mode == "status":
        report_status(day)
        return

    channels, posted = [], {}
    if mode in ("scheduled", "now", "draft"):
        channels = [c for c in buffer_channels() if c["service"] in SERVICES and not c.get("isDisconnected")]
        konto3 = (os.environ.get("BUFFER_API_KEY_3") or "").strip()
        # TikTok nur auf dem Tageskanal aus Konto 3, alle anderen Plattformen nur aus Konto 1 und 2
        channels = [c for c in channels
                    if (c["service"] == "tiktok" and c["_key"] == konto3
                        and TIKTOK_KANAL in ((c.get("name") or "").lower(), (c.get("displayName") or "").lower().lstrip("@")))
                    or (c["service"] != "tiktok" and c["_key"] != konto3)]
        if mode == "now" and youtube_tag.verfuegbar():  # YouTube ohne Buffer (dort nur 1 Beitrag je 24 Stunden)
            channels = [c for c in channels if c["service"] != "youtube"] + [youtube_tag.kanal()]
        nur = (os.environ.get("NUR") or "").strip().lower()
        if nur:  # nur diese Plattform (z. B. TikTok nachholen), alle anderen unangetastet
            channels = [c for c in channels if c["service"] == nur]
        if tiktok_paused():
            channels = [c for c in channels if c["service"] != "tiktok"]
            log(f"TikTok-Pause bis {TIKTOK_PAUSE_BIS} – heute kein TikTok-Video.")
        log("Buffer-Kanäle:", ", ".join(f"{c['service']} ({c.get('displayName') or c['name']}, Konto {c['_account']})"
                                        for c in channels) or "keine")
        missing = set(SERVICES) - {c["service"] for c in channels}
        if missing:
            log("Achtung, in Buffer nicht gefunden:", ", ".join(sorted(missing)))
        if mode != "draft" and not os.environ.get("FORCE"):
            posted = posted_info(day).get("posts", {})
            done = [c["service"] for c in channels if c["id"] in posted]
            if done:
                log("Heute schon gepostet:", ", ".join(done))
            channels = [c for c in channels if c["id"] not in posted]
            if not channels:
                log("Für diesen Tag wurde überall bereits gepostet – nichts zu tun.")
                return

    quote = fetch_quote(day)
    log(f"Zitat: „{quote['text']}“ — {quote['author']}")
    video = render(quote, day, ads=True)
    # TikTok bekommt einen eigenen gezeichneten Kurzfilm (kurzfilm/film.py). Das Kartenvideo hatte dort dauerhaft null Aufrufe.
    # Klappt der Film nicht, geht auf TikTok nichts raus: Der nächste stündliche Lauf versucht es erneut, alle anderen Kanäle laufen weiter.
    thumb = THUMB_MS
    video_tiktok, text_tiktok, thumb_tiktok, ohne_tiktok = None, "", thumb, []
    if any(c["service"] == "tiktok" for c in channels) or mode in ("render", "preview"):
        try:
            from kurzfilm import film
            video_tiktok, text_tiktok = film.zitat(quote, day)
            thumb_tiktok = film.VORSCHAU_MS
        except Exception:
            log("TikTok-Kurzfilm fehlgeschlagen:", traceback.format_exc())
            ohne_tiktok = ["tiktok"]
            channels = [c for c in channels if c["service"] != "tiktok"]
    if mode == "render":
        return
    ensure_bucket()

    if mode == "preview":
        sha = (os.environ.get("GITHUB_SHA") or "lokal")[:7]
        upload(video, f"preview/{sha}/video.mp4", "video/mp4")
        if video_tiktok:
            upload(video_tiktok, f"preview/{sha}/video-tiktok.mp4", "video/mp4")
        for img in preview_images(video):
            upload(img, f"preview/{sha}/{img.name}", "image/png")
        texts = "\n\n".join(f"===== {s} =====\n{caption(quote, s, day)}" for s in SERVICES)
        texts += f"\n\n===== youtube-titel =====\n{youtube_title(quote)}"
        upload_bytes(texts.encode("utf-8"), f"preview/{sha}/texte.txt", "text/plain")
        log("Vorschau online:", public_url(f"preview/{sha}/sheet.png"))
        return

    url = upload(video, video.name, "video/mp4")
    log("Video online:", url)
    url_tiktok = upload(video_tiktok, video_tiktok.name, "video/mp4") if video_tiktok else url
    if video_tiktok:
        log("TikTok-Fassung online:", url_tiktok)
    app_audio(quote, day)

    if mode == "scheduled" and due <= now + dt.timedelta(minutes=5):
        log("8:00 Uhr ist schon vorbei – poste sofort.")
        mode = "now"

    results, failed, history = {}, list(ohne_tiktok), []
    for ch in channels:
        try:
            if ch["id"] == youtube_tag.ID:
                post = youtube_tag.hochladen(youtube_fassung(video, quote, day), youtube_title(quote), caption(quote, "youtube", day))
                results[ch["id"]] = {"service": "youtube", **post}
                log(f"✓ youtube: direkt hochgeladen {post['link']}")
                history.append({"platform": "youtube", "status": "sent", "post_id": post["id"], "link": post["link"]})
                continue
            m, d = mode, due
            if ch["service"] == "tiktok" and mode in ("now", "scheduled"):
                d = tiktok_due(day)
                m = "scheduled" if d > dt.datetime.now(BERLIN) + dt.timedelta(minutes=5) else "now"
            if ch["service"] == "instagram":
                foto = instagram_foto(quote, day)
                post = create_post(ch, caption(quote, "instagram", day), "", m, d, quote, bild_url=upload(foto, foto.name, "image/jpeg"))
                results[ch["id"]] = {"service": "instagram", **post}
                log(f"✓ instagram (Foto): {post.get('status')} {post.get('dueAt') or ''}")
                history.append({"platform": "instagram", "status": "scheduled", "post_id": post.get("id"), "message": f"Foto, eingeplant für {post.get('dueAt') or 'sofort'}"})
                continue
            THUMB_MS = thumb_tiktok if ch["service"] == "tiktok" else thumb
            post = create_post(ch, text_tiktok if ch["service"] == "tiktok" else caption(quote, ch["service"], day), url_tiktok if ch["service"] == "tiktok" else url, m, d, quote)
            results[ch["id"]] = {"service": ch["service"], **post}
            log(f"✓ {ch['service']}: {post.get('status')} {post.get('dueAt') or ''}")
            history.append({"platform": ch["service"], "status": "scheduled", "post_id": post.get("id"),
                            "message": f"Eingeplant für {post.get('dueAt') or 'sofort'}"})
        except Exception as e:
            failed.append(ch["service"])
            log(f"✗ {ch['service']}: {e}")
            history.append({"platform": ch["service"], "status": "failed", "message": str(e)[:300]})
    if mode != "draft":
        record_social(day, history)

    if results and mode != "draft":
        posted = {**posted_info(day).get("posts", {}), **results}
        mark_posted(day, {"video": url, "posts": posted})
    try:
        cleanup_old(day)
    except Exception as e:
        log("Aufräumen fehlgeschlagen:", e)
    if failed or not channels:
        raise SystemExit(f"Fehlgeschlagen: {', '.join(failed) or 'keine Kanäle gefunden'}")


def main():
    mode = (os.environ.get("MODE") or "scheduled").strip().lower()
    now = dt.datetime.now(BERLIN)
    day = dt.date.fromisoformat(os.environ["DAY"]) if os.environ.get("DAY") else now.date()
    log(f"Tag {day}, Modus {mode}")
    code = 0
    try:
        run(mode, day, now)
    except BaseException as e:
        log("".join(traceback.format_exception(e)).strip())
        code = e.code if isinstance(e, SystemExit) and isinstance(e.code, int) else 1
    finally:
        # Protokoll ablegen, damit es sich auch ohne GitHub-Zugang prüfen lässt
        if mode != "render":
            try:
                sha = (os.environ.get("GITHUB_SHA") or "lokal")[:7]
                upload_bytes("\n".join(LOG_LINES).encode("utf-8"), f"logs/{day.isoformat()}-{mode}-{sha}.txt",
                             "text/plain")
            except BaseException as e:
                print("Protokoll nicht hochgeladen:", e, flush=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
