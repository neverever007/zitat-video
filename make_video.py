"""
Zitat des Tages – tägliches Video für Instagram, Threads und Facebook.

Ablauf (läuft jeden Morgen in GitHub Actions):
  1. Zitat des Tages aus Supabase holen (dieselbe Funktion wie die App: daily_quote)
  2. Sprachausgabe erzeugen – jeden Tag eine andere Stimme und andere Sätze
  3. Hintergrundmusik erzeugen – jeden Tag eine andere Tonart, Akkordfolge und Melodie
  4. Hochformat-Video 1080x1920 im Stil der Heute-Karte der App rendern (Pillow + ffmpeg)
  5. Video öffentlich in Supabase Storage ablegen (Bucket social-videos)
  6. Über die Buffer-API für 8:00 Uhr (Europe/Berlin) einplanen

Umgebungsvariablen (GitHub Secrets):
  SUPABASE_URL, SUPABASE_SERVICE_KEY, BUFFER_API_KEY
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

BERLIN = ZoneInfo("Europe/Berlin")
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
BUCKET = "social-videos"
STORE_LINK = "https://play.google.com/store/apps/details?id=zitat.des.tages"
BUFFER_API = "https://api.buffer.com"
SERVICES = ("instagram", "threads", "facebook")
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
WHITE = (255, 255, 255)

WEEKDAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
WEEKDAYS_SHORT = ["MO", "DI", "MI", "DO", "FR", "SA", "SO"]
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]

# Jeden Tag eine andere Stimme (der Reihe nach, damit zwei Tage hintereinander nie gleich klingen)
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

INTROS = [
    "Dein Zitat für {weekday}:",
    "Guten Morgen! Hier ist das Zitat des Tages.",
    "Ein Gedanke für deinen {weekday}:",
    "Das Zitat des Tages, am {date}:",
    "Kurz innehalten. Hier kommt dein Zitat.",
    "Schön, dass du da bist. Das Zitat für heute:",
    "Neuer Tag, neuer Gedanke:",
    "Hör mal kurz hin:",
    "Für deinen {weekday} haben wir dieses Zitat:",
    "Fünf Sekunden für dich. Das heutige Zitat:",
    "Guten Morgen! Ein Satz, der bleibt:",
]

AUTHOR_LINES = [
    "{author}.",
    "Das sagte {author}.",
    "Worte von {author}.",
    "So sah es {author}.",
    "Gesagt von {author}.",
]

OUTROS = [
    "Jeden Tag ein neues Zitat: in der App Zitat des Tages. Kostenlos im Play Store.",
    "Mehr davon? Lade dir Zitat des Tages im Google Play Store.",
    "Speichere deine Lieblingszitate in der App Zitat des Tages. Gratis im Play Store.",
    "Welches Zitat kommt morgen? Finde es heraus, mit der App Zitat des Tages.",
    "Starte jeden Morgen mit einem Gedanken. Zitat des Tages, jetzt im Play Store.",
    "Teste dein Wissen im Zitate-Quiz. In der App Zitat des Tages, kostenlos im Play Store.",
    "Folge uns für mehr, oder hol dir gleich die App Zitat des Tages im Play Store.",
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


BUCKET_CONFIG = {"public": True, "file_size_limit": 20971520,
                 "allowed_mime_types": ["video/mp4", "application/json", "image/png", "text/plain"]}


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


def already_posted(day: dt.date) -> bool:
    r = requests.get(public_url(f"{day.isoformat()}.posted.json"), timeout=20)
    return r.status_code == 200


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


def speak(clips: dict, day: dt.date):
    """Alle Sätze mit derselben Stimme sprechen; fällt eine Stimme aus, die nächste nehmen."""
    fixed = os.environ.get("VOICE")
    start = day.toordinal() % len(VOICES)
    voices = [fixed] if fixed else VOICES[start:] + VOICES[:start]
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

def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def make_music(path: Path, seconds: float, rng: random.Random):
    """Ruhige Klavier-/Flächenmusik, jeden Tag neu zusammengesetzt (keine Lizenzfragen)."""
    sr = 44100
    n = int(seconds * sr)
    left, right = np.zeros(n), np.zeros(n)
    root = rng.choice([55, 57, 58, 60, 62, 63, 65])
    prog = rng.choice([
        [(0, "M"), (7, "M"), (9, "m"), (5, "M")],
        [(9, "m"), (5, "M"), (0, "M"), (7, "M")],
        [(0, "M"), (9, "m"), (5, "M"), (7, "M")],
        [(5, "M"), (0, "M"), (7, "M"), (9, "m")],
        [(0, "M"), (4, "m"), (5, "M"), (7, "M")],
        [(2, "m"), (7, "M"), (0, "M"), (9, "m")],
    ])
    bpm = rng.choice([88, 92, 96, 100, 104])
    beat = 60 / bpm
    bar = beat * 4
    log(f"Musik: Grundton {root}, {bpm} BPM")

    def chord(b):
        deg, q = prog[b % len(prog)]
        return root + deg, (4 if q == "M" else 3)

    # Fläche: weiche Akkorde mit leichter Verstimmung links/rechts
    for b in range(int(seconds / bar) + 2):
        base, third = chord(b)
        i0 = int(b * bar * sr)
        if i0 >= n:
            break
        i1 = min(n, int(((b + 1) * bar + 0.8) * sr))
        tt = np.arange(i1 - i0) / sr
        env = np.minimum(1.0, tt / 0.35) * np.where(tt > bar, np.exp(-(tt - bar) / 0.3), 1.0)
        for k, m in enumerate([base - 24, base - 12, base - 12 + third, base - 5, base]):
            fr = midi(m)
            amp = 0.15 if k == 0 else 0.07
            for det, ch in ((0.997, left), (1.003, right)):
                w = (np.sin(2 * np.pi * fr * det * tt) + 0.25 * np.sin(4 * np.pi * fr * det * tt)
                     + 0.08 * np.sin(6 * np.pi * fr * det * tt))
                ch[i0:i1] += amp * env * w

    # Klavierartige Arpeggios
    pattern = rng.choice([[0, 1, 2, 1], [0, 2, 1, 2], [0, 1, 2, 3], [2, 1, 0, 1], [0, 2, 3, 2], [0, 3, 1, 2]])
    step = beat / 2
    for s in range(int(seconds / step)):
        if rng.random() < 0.12:
            continue
        base, third = chord(int(s * step / bar))
        tones = [base, base + third, base + 7, base + 12]
        fr = midi(tones[pattern[s % len(pattern)]] + 12)
        i0 = int(s * step * sr)
        i1 = min(n, i0 + int(1.4 * sr))
        tt = np.arange(i1 - i0) / sr
        env = np.exp(-tt * 4.0) * np.minimum(1.0, tt / 0.004)
        w = (np.sin(2 * np.pi * fr * tt) + 0.35 * np.sin(4 * np.pi * fr * tt) * np.exp(-tt * 7)
             + 0.1 * np.sin(6 * np.pi * fr * tt) * np.exp(-tt * 10)) * env * 0.09
        pan = 0.5 + 0.3 * math.sin(s * 0.9)
        left[i0:i1] += w * (1 - pan)
        right[i0:i1] += w * pan

    # Hall
    nrng = np.random.default_rng(rng.randrange(1 << 30))
    ir_len = int(1.8 * sr)
    ir_t = np.arange(ir_len) / sr
    nfft = 1 << (n + ir_len - 1).bit_length()
    out = []
    for ch in (left, right):
        ir = nrng.standard_normal(ir_len) * np.exp(-ir_t * 3.0)
        ir[: int(0.02 * sr)] = 0
        wet = np.fft.irfft(np.fft.rfft(ch, nfft) * np.fft.rfft(ir, nfft), nfft)[:n]
        wet *= 0.45 * (np.max(np.abs(ch)) + 1e-9) / (np.max(np.abs(wet)) + 1e-9)
        out.append(ch * 0.8 + wet)
    stereo = np.stack(out, axis=1)
    fade_in, fade_out = int(0.3 * sr), int(1.0 * sr)
    stereo[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
    stereo[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
    stereo *= 0.8 / (np.max(np.abs(stereo)) + 1e-9)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((stereo * 32767).astype("<i2").tobytes())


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


def ease_out(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def gradient_bg():
    col = np.linspace(0, 1, H)[:, None]
    top, bottom = np.array(BG_TOP), np.array(BG_BOTTOM)
    grad = top + (bottom - top) * (col ** 1.3)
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


def with_alpha(img: Image.Image, a: float) -> Image.Image:
    if a >= 1:
        return img
    out = img.copy()
    out.putalpha(img.getchannel("A").point(lambda v: int(v * max(0.0, a))))
    return out


CARD_X, CARD_W, PAD = 56, W - 112, 62
CARD_TOP = 330
CARD_MAX_BOTTOM = 1450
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
        self.quote_top = self.qm_y + self.qm_h + 26

        self.author_font = fonts.get(fonts.sans, 44)
        self.source_font = fonts.get(fonts.sans_italic, 34)
        self.author_lines = [" ".join(l) for l in wrap_words(f"— {self.author}".split(), self.author_font, inner)]
        self.source_lines = [" ".join(l) for l in wrap_words(self.source.split(), self.source_font, inner)] if self.source else []

        # größte Schrift, bei der die Karte noch passt
        for size in range(74, 38, -2):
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


def cta_pill(fonts: Fonts):
    pw, ph = 860, 132
    img = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=ph // 2, fill=ACCENT + (255,))
    icon_path = ROOT / "assets" / "app-icon.png"
    x = 26
    if icon_path.exists():
        img.alpha_composite(rounded_icon(icon_path, 88), (x, (ph - 88) // 2))
        x += 88 + 26
    t1 = fonts.get(fonts.sans_medium, 40)
    t2 = fonts.get(fonts.sans, 30)
    d.text((x, 22), "Jetzt kostenlos laden", font=t1, fill=WHITE + (255,))
    # kleines Play-Dreieck vor "Google Play Store"
    ty = 78
    d.polygon([(x, ty + 4), (x, ty + 30), (x + 22, ty + 17)], fill=(255, 255, 255, 230))
    d.text((x + 34, ty), "im Google Play Store", font=t2, fill=(255, 235, 238, 255))
    return img


# ---------------------------------------------------------------- Video

def render(quote: dict, day: dt.date) -> Path:
    OUT.mkdir(exist_ok=True)
    fonts = Fonts()
    rng = random.Random(day.toordinal() * 7919)
    o = day.toordinal()
    author = quote["author"].strip()
    weekday = WEEKDAYS[day.weekday()]
    date_spoken = f"{day.day}. {MONTHS[day.month - 1]}"
    card = Card(quote, day, fonts)

    # --- Sprache: jeden Tag andere Sätze (der Reihe nach, damit es nie zweimal hintereinander gleich ist)
    clips = {
        "intro": INTROS[o % len(INTROS)].format(weekday=weekday, date=date_spoken),
        "quote": card.text,
        "author": AUTHOR_LINES[o % len(AUTHOR_LINES)].format(author=author),
        "outro": OUTROS[(o * 3) % len(OUTROS)],
    }
    spoken = speak(clips, day)
    gaps = {"intro": 0.15, "quote": 0.25, "author": 0.3, "outro": 0.9}
    t = 0.45
    timeline = {}
    for name in ["intro", "quote", "author", "outro"]:
        p, dur, words = spoken[name]
        timeline[name] = (t, dur, p, words)
        t += dur + gaps[name]
    total = t

    q_start, q_dur, _, bounds = timeline["quote"]
    w_times = [q_start + x - 0.05 for x in word_times(card.words, bounds, q_dur)]
    a_start = timeline["author"][0]
    o_start = timeline["outro"][0]

    # --- Musik + Stimme mischen (Musik wird unter der Stimme leiser)
    music = OUT / "music.wav"
    make_music(music, total + 0.5, rng)
    audio = OUT / "audio.m4a"
    inputs, filters = [], []
    names = ["intro", "quote", "author", "outro"]
    for i, name in enumerate(names):
        start, _, p, _ = timeline[name]
        inputs += ["-i", str(p)]
        filters.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(start * 1000)}:all=1[v{i}]")
    inputs += ["-i", str(music)]
    filters += [
        "[v0][v1][v2][v3]amix=inputs=4:normalize=0,apad,asplit=2[voice][key]",
        "[4:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.32[mus]",
        "[mus][key]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=400[duck]",
        "[voice][duck]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]",
    ]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "[aout]", "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "192k", str(audio)], check=True)

    # --- Statische Ebenen
    bg = gradient_bg()
    title_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title_layer)
    tfont = fonts.get(fonts.serif, 84)
    title = "Zitat des Tages"
    td.text(((W - tfont.getlength(title)) / 2, 118), title, font=tfont, fill=CREAM + (255,))
    td.rounded_rectangle([W / 2 - 60, 252, W / 2 + 60, 262], radius=5, fill=ACCENT_BRIGHT + (255,))
    bg_title = bg.copy()
    bg_title.paste(title_layer, (0, 0), title_layer)

    shadow = Image.new("RGBA", (CARD_W + 80, card.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([40, 52, CARD_W + 40, card.height + 52], radius=58, fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))

    pill = cta_pill(fonts)
    pill_x = (W - pill.width) // 2
    pill_y = min(CARD_TOP + card.height + 56, H - pill.height - 300)

    static = bg_title.copy()
    static.paste(shadow, (CARD_X - 40, CARD_TOP - 40), shadow)
    static.paste(card.image, (CARD_X, CARD_TOP), card.image)
    static.paste(pill, (pill_x, pill_y), pill)
    INTRO_END = 0.75

    # --- Bilder rendern und direkt an ffmpeg geben
    video = OUT / f"{day.isoformat()}.mp4"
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
        if tt < INTRO_END:
            # Titel blendet ein, Karte gleitet von unten herein, Button erscheint
            frame = Image.blend(bg, bg_title, ease_out(tt / 0.4))
            e = ease_out((tt - 0.05) / 0.55)
            dy = int((1 - e) * 220)
            frame.paste(with_alpha(shadow, e), (CARD_X - 40, CARD_TOP - 40 + dy), with_alpha(shadow, e))
            ci = with_alpha(card.image, e)
            frame.paste(ci, (CARD_X, CARD_TOP + dy), ci)
            pe = ease_out((tt - 0.3) / 0.4)
            if pe > 0:
                pi = with_alpha(pill, pe)
                frame.paste(pi, (pill_x, pill_y + int((1 - pe) * 40)), pi)
        else:
            frame = static.copy()
        d = ImageDraw.Draw(frame, "RGBA")

        # Wörter erscheinen, sobald sie gesprochen werden: kurz rot, dann dunkel wie in der App
        for w, (x, y), wt in zip(card.words, card.positions, w_times):
            e = tt - wt
            if e < 0:
                continue
            if e < 0.12:
                col = lerp(CARD, ACCENT, e / 0.12)
            elif e < 0.5:
                col = lerp(ACCENT, CARD_TEXT, (e - 0.12) / 0.38)
            else:
                col = CARD_TEXT
            d.text((CARD_X + x, CARD_TOP + y), w, font=card.q_font, fill=col)

        ea = (tt - a_start + 0.1) / 0.3
        if ea > 0:
            for i, line in enumerate(card.author_lines):
                d.text((CARD_X + PAD, CARD_TOP + card.author_y + i * 58), line, font=card.author_font,
                       fill=lerp(CARD, ACCENT, ea))
            for i, line in enumerate(card.source_lines):
                d.text((CARD_X + PAD, CARD_TOP + card.source_y + i * 46), line, font=card.source_font,
                       fill=lerp(CARD, CARD_MUTED, ea - 0.4))

        # Zum Schluss pulsiert der Store-Button
        if tt >= o_start:
            p = 0.5 + 0.5 * math.sin((tt - o_start) * 5)
            grow = 6 + int(p * 8)
            d.rounded_rectangle([pill_x - grow, pill_y - grow, pill_x + pill.width + grow, pill_y + pill.height + grow],
                                radius=pill.height // 2 + grow, outline=ACCENT_BRIGHT + (int(90 + 140 * p),), width=5)
        enc.stdin.write(frame.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg ist fehlgeschlagen.")
    log(f"Video fertig: {video} ({total:.1f} s, {video.stat().st_size / 1e6:.1f} MB)")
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

def hashtag(author: str) -> str:
    tag = re.sub(r"[^\wäöüÄÖÜß]", "", author.title())
    return f"#{tag}" if tag else ""


def caption(quote: dict, service: str) -> str:
    text = " ".join(quote["text"].split())
    author = quote["author"].strip()
    body = f"„{text}“\n— {author}"
    if service == "instagram":
        return (f"{body}\n\n📲 Jeden Tag ein neues Zitat: Die App „Zitat des Tages“ gibt es kostenlos im "
                f"Google Play Store – Link in der Bio.\n\n"
                f"#zitatdestages #zitat #zitate #weisheit #inspiration #motivation #gedanken {hashtag(author)}").strip()
    if service == "threads":
        return f"{body}\n\n📲 Die App „Zitat des Tages“ – kostenlos im Play Store:\n{STORE_LINK}\n\n#zitate"
    return (f"{body}\n\n📲 Jeden Tag ein neues Zitat: Hol dir die App „Zitat des Tages“ kostenlos im "
            f"Google Play Store:\n{STORE_LINK}\n\n#zitatdestages #zitate {hashtag(author)}").strip()


# ---------------------------------------------------------------- Buffer

def gql(query: str, variables=None):
    r = requests.post(BUFFER_API, json={"query": query, "variables": variables or {}},
                      headers={"Authorization": f"Bearer {os.environ['BUFFER_API_KEY'].strip()}",
                               "Content-Type": "application/json"}, timeout=60)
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
    orgs = gql("{ account { organizations { id name } } }")["account"]["organizations"]
    channels = []
    for org in orgs:
        res = gql("""query Channels($org: OrganizationId!) {
            channels(input: { organizationId: $org }) { id name displayName service isDisconnected }
        }""", {"org": org["id"]})
        channels += res["channels"]
    return channels


CREATE_POST = """mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    __typename
    ... on PostActionSuccess { post { id status dueAt } }
    ... on MutationError { message }
  }
}"""


def metadata_for(service: str):
    if service == "instagram":
        return {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    if service == "facebook":
        return {"facebook": {"type": "reel"}}
    return None


def create_post(channel: dict, text: str, video_url: str, mode: str, due: dt.datetime):
    base = {"channelId": channel["id"], "text": text, "schedulingType": "automatic",
            "assets": [{"video": {"url": video_url}}]}
    if mode == "draft":
        base.update(mode="addToQueue", saveToDraft=True)
    elif mode == "now":
        base.update(mode="shareNow")
    else:
        base.update(mode="customScheduled",
                    dueAt=due.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"))
    meta = metadata_for(channel["service"])
    attempts = [dict(base, metadata=meta), base] if meta else [base]
    errors = []
    for inp in attempts:
        try:
            res = gql(CREATE_POST, {"input": inp})["createPost"]
        except RuntimeError as e:
            errors.append(str(e))
            continue
        if res["__typename"] == "PostActionSuccess":
            return res["post"]
        errors.append(res.get("message") or res["__typename"])
    raise RuntimeError(" | ".join(errors))


# ---------------------------------------------------------------- Ablauf

def run(mode: str, day: dt.date, now: dt.datetime):
    due = dt.datetime(day.year, day.month, day.day, POST_HOUR, 0, tzinfo=BERLIN)
    if mode in ("scheduled", "now") and not os.environ.get("FORCE") and already_posted(day):
        log("Für diesen Tag wurde bereits gepostet – nichts zu tun.")
        return
    quote = fetch_quote(day)
    log(f"Zitat: „{quote['text']}“ — {quote['author']}")
    video = render(quote, day)
    if mode == "render":
        return
    ensure_bucket()

    if mode == "preview":
        sha = (os.environ.get("GITHUB_SHA") or "lokal")[:7]
        upload(video, f"preview/{sha}/video.mp4", "video/mp4")
        for img in preview_images(video):
            upload(img, f"preview/{sha}/{img.name}", "image/png")
        log("Vorschau online:", public_url(f"preview/{sha}/sheet.png"))
        return

    url = upload(video, video.name, "video/mp4")
    log("Video online:", url)

    if mode == "scheduled" and due <= now + dt.timedelta(minutes=5):
        log("8:00 Uhr ist schon vorbei – poste sofort.")
        mode = "now"

    channels = [c for c in buffer_channels() if c["service"] in SERVICES and not c.get("isDisconnected")]
    log("Buffer-Kanäle:", ", ".join(f"{c['service']} ({c.get('displayName') or c['name']})" for c in channels))
    missing = set(SERVICES) - {c["service"] for c in channels}
    if missing:
        log("Achtung, in Buffer nicht gefunden:", ", ".join(sorted(missing)))

    results, failed = {}, []
    for ch in channels:
        try:
            post = create_post(ch, caption(quote, ch["service"]), url, mode, due)
            results[ch["service"]] = post
            log(f"✓ {ch['service']}: {post.get('status')} {post.get('dueAt') or ''}")
        except Exception as e:
            failed.append(ch["service"])
            log(f"✗ {ch['service']}: {e}")

    if results and mode != "draft":
        mark_posted(day, {"video": url, "posts": results, "mode": mode})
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
