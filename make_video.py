"""
Zitat des Tages – tägliches Video für Instagram, Threads und Facebook.

Ablauf (läuft jeden Morgen in GitHub Actions):
  1. Zitat des Tages aus Supabase holen (dieselbe Funktion wie die App: daily_quote)
  2. Sprachausgabe erzeugen (Microsoft-Neural-Stimme über edge-tts)
  3. Hochformat-Video 1080x1920 rendern (Pillow + ffmpeg)
  4. Video öffentlich in Supabase Storage ablegen (Bucket social-videos)
  5. Über die Buffer-API für 8:00 Uhr (Europe/Berlin) einplanen

Umgebungsvariablen (GitHub Secrets):
  SUPABASE_URL, SUPABASE_SERVICE_KEY, BUFFER_API_KEY
Optional:
  MODE   = scheduled (Standard) | now | draft | render   (render = nur Video bauen, nichts hochladen)
  DAY    = YYYY-MM-DD (Standard: heute in Berlin)
  VOICE  = edge-tts-Stimme (Standard: de-DE-ConradNeural)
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
from pathlib import Path
from zoneinfo import ZoneInfo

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

# Farben aus der App (dunkles Theme)
BG = (21, 17, 14)
TEXT = (243, 236, 227)
TEXT_SECONDARY = (169, 157, 144)
ACCENT = (200, 71, 94)
ACCENT_LIGHT = (224, 122, 140)
GOLD = (240, 217, 181)

MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]


def log(*a):
    print(*a, flush=True)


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


def ensure_bucket():
    r = requests.get(f"{sb_url()}/storage/v1/bucket/{BUCKET}", headers=sb_headers(), timeout=30)
    if r.ok:
        return
    log("Speicher-Bucket fehlt – wird angelegt.")
    r = requests.post(f"{sb_url()}/storage/v1/bucket", headers=sb_headers(),
                      json={"id": BUCKET, "name": BUCKET, "public": True,
                            "file_size_limit": 104857600,
                            "allowed_mime_types": ["video/mp4", "application/json"]}, timeout=30)
    check(r, "Bucket anlegen")


def upload(path: Path, name: str, content_type: str):
    with open(path, "rb") as f:
        r = requests.post(f"{sb_url()}/storage/v1/object/{BUCKET}/{name}",
                          headers=sb_headers({"Content-Type": content_type, "x-upsert": "true",
                                              "Cache-Control": "max-age=86400"}),
                          data=f, timeout=120)
    check(r, f"Hochladen von {name}")
    return public_url(name)


def already_posted(day: dt.date) -> bool:
    r = requests.get(public_url(f"{day.isoformat()}.posted.json"), timeout=20)
    return r.status_code == 200


def mark_posted(day: dt.date, info: dict):
    p = OUT / "posted.json"
    p.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    upload(p, f"{day.isoformat()}.posted.json", "application/json")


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
    import edge_tts
    await edge_tts.Communicate(text, voice, rate="-6%").save(str(path))


def tts(text: str, path: Path) -> float:
    voice = os.environ.get("VOICE") or "de-DE-ConradNeural"
    for attempt in range(3):
        try:
            asyncio.run(_tts(text, path, voice))
            break
        except Exception as e:  # edge-tts ist ein inoffizieller Dienst – kurz erneut versuchen
            log(f"Sprachausgabe fehlgeschlagen ({e}), Versuch {attempt + 1}/3")
            if attempt == 2:
                raise
    return duration(path)


def duration(path: Path) -> float:
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


# ---------------------------------------------------------------- Schriften

def font_file(pattern: str) -> str:
    return subprocess.check_output(["fc-match", "-f", "%{file}", pattern]).decode().strip()


class Fonts:
    def __init__(self):
        self.serif = font_file("P052:style=Roman:fontformat=CFF")
        self.serif_italic = font_file("P052:style=Italic:fontformat=CFF")
        self.serif_bold = font_file("P052:style=Bold:fontformat=CFF")
        self.sans = font_file("DejaVu Sans:style=Book")
        self.sans_bold = font_file("DejaVu Sans:style=Bold")
        log("Schriften:", self.serif, self.serif_italic, self.serif_bold)

    @staticmethod
    def get(path, size):
        return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- Bildaufbau

def radial_glow(size, center, radius, color, alpha):
    """Weicher, farbiger Lichtfleck als RGBA-Ebene."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    rx, ry = radius
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=color + (alpha,))
    return layer.filter(ImageFilter.GaussianBlur(max(rx, ry) * 0.45))


def make_background():
    img = Image.new("RGBA", (W, H), BG + (255,))
    for center, radius, color, alpha in [
        ((W // 2, int(H * 0.42)), (620, 760), ACCENT, 70),
        ((W // 2, int(H * 0.42)), (360, 420), (232, 184, 106), 26),
        ((80, H - 120), (420, 420), ACCENT, 45),
        ((W - 60, 140), (380, 380), (232, 184, 106), 30),
    ]:
        img = Image.alpha_composite(img, radial_glow((W, H), center, radius, color, alpha))
    # feine Diagonalen wie im Banner
    lines = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lines)
    for x in range(-H, W, 46):
        d.line([(x, H), (x + H, 0)], fill=TEXT + (8,), width=2)
    return Image.alpha_composite(img, lines)


class Layer:
    """Ein Bildbaustein, der ein- und ausgeblendet werden kann."""

    def __init__(self, img: Image.Image, x: int, y: int, t_in: float, fade=0.6, rise=24):
        self.img, self.x, self.y = img, x, y
        self.t_in, self.fade, self.rise = t_in, fade, rise
        self._alpha = img.getchannel("A")

    def draw(self, frame: Image.Image, t: float):
        if t < self.t_in:
            return
        p = min(1.0, (t - self.t_in) / self.fade) if self.fade > 0 else 1.0
        e = 1 - (1 - p) ** 3  # ease-out
        img = self.img
        if e < 1:
            img = self.img.copy()
            img.putalpha(self._alpha.point(lambda v: int(v * e)))
        frame.alpha_composite(img, (self.x, int(self.y + (1 - e) * self.rise)))


def text_image(lines, font, color, line_height, width, align="center", shadow=True):
    h = int(line_height * len(lines) + font.size * 0.5)
    img = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        lw = d.textlength(line, font=font)
        x = (width - lw) / 2 if align == "center" else 0
        y = i * line_height
        if shadow:
            d.text((x + 3, y + 4), line, font=font, fill=(0, 0, 0, 130))
        d.text((x, y), line, font=font, fill=color + (255,))
    return img


def wrap(text, font, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if font.getlength(test) <= max_width or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_quote(text, fonts, max_w=900, max_h=700):
    for size in range(78, 34, -2):
        font = fonts.get(fonts.serif_italic, size)
        lines = wrap(text, font, max_w)
        lh = int(size * 1.36)
        if lh * len(lines) <= max_h:
            return font, lines, lh
    font = fonts.get(fonts.serif_italic, 36)
    return font, wrap(text, font, max_w), int(36 * 1.36)


def rounded_icon(path: Path, size: int):
    icon = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.24), fill=255)
    icon.putalpha(mask)
    return icon


def store_card(fonts):
    """Hinweis-Karte: App-Icon + 'Jetzt kostenlos im Google Play Store'."""
    cw, ch = 880, 190
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=40, fill=(32, 27, 23, 235), outline=(58, 49, 41, 255), width=3)
    icon_path = ROOT / "assets" / "app-icon.png"
    if icon_path.exists():
        card.alpha_composite(rounded_icon(icon_path, 130), (30, 30))
    title = fonts.get(fonts.serif_bold, 46)
    d.text((190, 34), "Zitat des Tages", font=title, fill=TEXT + (255,))
    sub = fonts.get(fonts.sans, 31)
    # Play-Dreieck
    px, py = 192, 112
    d.polygon([(px, py), (px, py + 34), (px + 29, py + 17)], fill=ACCENT_LIGHT + (255,))
    d.text((px + 44, py - 2), "Jetzt kostenlos im Play Store", font=sub, fill=ACCENT_LIGHT + (255,))
    return card


def german_date(day: dt.date):
    return f"{day.day}. {MONTHS[day.month - 1]} {day.year}"


# ---------------------------------------------------------------- Video

def render(quote: dict, day: dt.date) -> Path:
    OUT.mkdir(exist_ok=True)
    fonts = Fonts()
    text = " ".join(quote["text"].split())
    author = quote["author"].strip()

    # --- Sprache: Intro, Zitat, Autor, Abschluss als einzelne Clips → exakte Zeiten
    clips = [
        ("intro", f"Das Zitat des Tages, am {day.day}. {MONTHS[day.month - 1]}."),
        ("quote", text),
        ("author", f"{author}."),
        ("outro", "Jeden Tag ein neues Zitat: Hol dir die App Zitat des Tages, kostenlos im Google Play Store."),
    ]
    gaps = {"intro": 0.5, "quote": 0.45, "author": 0.9, "outro": 1.6}
    t = 0.4
    timeline = {}
    for name, spoken in clips:
        p = OUT / f"{name}.mp3"
        dur = tts(spoken, p)
        timeline[name] = (t, dur, p)
        t += dur + gaps[name]
    total = t

    # --- Bausteine
    bg = make_background()
    layers = []

    small = fonts.get(fonts.sans_bold, 30)
    kicker = text_image(["Z I T A T   D E S   T A G E S"], small, ACCENT_LIGHT, 40, W, shadow=False)
    layers.append(Layer(kicker, 0, 250, 0.0, fade=0.8))
    date_img = text_image([german_date(day)], fonts.get(fonts.serif_italic, 40), TEXT_SECONDARY, 50, W, shadow=False)
    layers.append(Layer(date_img, 0, 305, 0.25, fade=0.8))

    # großes Anführungszeichen
    qmark = text_image(["„"], fonts.get(fonts.serif_bold, 300), ACCENT, 300, 300, shadow=False)
    qa = qmark.getchannel("A").point(lambda v: int(v * 0.55))
    qmark.putalpha(qa)

    qfont, qlines, lh = fit_quote(f"„{text}“", fonts)
    block_h = lh * len(qlines)
    top = int(H * 0.42 - block_h / 2)
    layers.append(Layer(qmark, 70, top - 300, 0.2, fade=1.0, rise=0))

    q_start, q_dur, _ = timeline["quote"]
    total_chars = sum(len(l) for l in qlines) or 1
    acc = 0
    for i, line in enumerate(qlines):
        img = text_image([line], qfont, TEXT, lh, W)
        # jede Zeile erscheint, kurz bevor sie gesprochen wird
        t_line = q_start + q_dur * (acc / total_chars) - 0.15
        layers.append(Layer(img, 0, top + i * lh, max(0.0, t_line), fade=0.55))
        acc += len(line)

    a_start = timeline["author"][0]
    afont = fonts.get(fonts.serif, 46)
    author_lines = wrap(f"— {author}", afont, 900)
    aimg = text_image(author_lines, afont, GOLD, 58, W)
    layers.append(Layer(aimg, 0, top + block_h + 50, a_start - 0.1, fade=0.7))
    divider = Image.new("RGBA", (W, 20), (0, 0, 0, 0))
    dd = ImageDraw.Draw(divider)
    dd.line([(W // 2 - 150, 10), (W // 2 - 22, 10)], fill=ACCENT + (220,), width=4)
    dd.line([(W // 2 + 22, 10), (W // 2 + 150, 10)], fill=ACCENT + (220,), width=4)
    dd.ellipse([W // 2 - 9, 1, W // 2 + 9, 19], fill=ACCENT + (255,))
    layers.append(Layer(divider, 0, top + block_h + 14, a_start - 0.3, fade=0.6, rise=0))

    card = store_card(fonts)
    card_x, card_y = (W - card.width) // 2, 1350
    layers.append(Layer(card, card_x, card_y, 0.3, fade=0.9, rise=40))
    o_start = timeline["outro"][0]

    # schwebende Lichtpunkte
    rnd = random.Random(day.toordinal())
    dots = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.2, 3.6), rnd.uniform(8, 26), rnd.randint(30, 120))
            for _ in range(70)]

    # --- Tonspur zusammenmischen
    audio = OUT / "voice.m4a"
    inputs, filters = [], []
    for i, name in enumerate(["intro", "quote", "author", "outro"]):
        start, _, p = timeline[name]
        inputs += ["-i", str(p)]
        ms = int(start * 1000)
        filters.append(f"[{i}:a]adelay={ms}|{ms},aresample=44100[a{i}]")
    filters.append("[a0][a1][a2][a3]amix=inputs=4:normalize=0,apad[aout]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "[aout]", "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "160k", str(audio)], check=True)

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
    for f in range(n):
        tt = f / FPS
        frame = bg.copy()
        d = ImageDraw.Draw(frame)
        for x, y, r, speed, a in dots:
            yy = (y - tt * speed) % H
            xx = x + math.sin(tt * 0.6 + y) * 6
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=TEXT + (a,))
        for layer in layers:
            layer.draw(frame, tt)
        # Abschluss: Karte pulsiert sanft mit Akzent-Rahmen
        if tt >= o_start:
            pulse = 0.5 + 0.5 * math.sin((tt - o_start) * 4)
            d.rounded_rectangle([card_x - 6, card_y - 6, card_x + card.width + 5, card_y + card.height + 5],
                                radius=46, outline=ACCENT + (int(120 + 135 * pulse),), width=5)
        # sanftes Ausblenden am Ende
        if tt > total - 0.6:
            k = (total - tt) / 0.6
            frame = Image.blend(Image.new("RGBA", (W, H), BG + (255,)), frame, max(0.0, k))
        enc.stdin.write(frame.convert("RGB").tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg ist fehlgeschlagen.")
    log(f"Video fertig: {video} ({total:.1f} s, {video.stat().st_size / 1e6:.1f} MB)")
    return video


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
                      headers={"Authorization": f"Bearer {os.environ['BUFFER_API_KEY']}",
                               "Content-Type": "application/json"}, timeout=60)
    try:
        data = r.json()
    except ValueError:
        r.raise_for_status()
        raise
    if data.get("errors"):
        raise RuntimeError("; ".join(e.get("message", str(e)) for e in data["errors"]))
    r.raise_for_status()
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
    last = None
    for inp in attempts:
        try:
            res = gql(CREATE_POST, {"input": inp})["createPost"]
        except RuntimeError as e:
            last = str(e)
            continue
        if res["__typename"] == "PostActionSuccess":
            return res["post"]
        last = res.get("message") or res["__typename"]
    raise RuntimeError(last)


# ---------------------------------------------------------------- Ablauf

def main():
    mode = (os.environ.get("MODE") or "scheduled").strip().lower()
    now = dt.datetime.now(BERLIN)
    day = dt.date.fromisoformat(os.environ["DAY"]) if os.environ.get("DAY") else now.date()
    due = dt.datetime(day.year, day.month, day.day, POST_HOUR, 0, tzinfo=BERLIN)
    log(f"Tag {day}, Modus {mode}")

    if mode in ("scheduled", "now") and not os.environ.get("FORCE") and already_posted(day):
        log("Für diesen Tag wurde bereits gepostet – nichts zu tun.")
        return

    quote = fetch_quote(day)
    log(f"Zitat: „{quote['text']}“ — {quote['author']}")
    video = render(quote, day)
    if mode == "render":
        return

    ensure_bucket()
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
        sys.exit(1)


if __name__ == "__main__":
    main()
