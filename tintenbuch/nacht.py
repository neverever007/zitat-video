"""Nachtseiten: dunkle Bildwelt der Tintenbuch-Reihe. Schwarze Flächen, harte Lichtkanten, wenige Farben, Holzschnitt-Rillen.
Nur Prozessor (numpy, OpenCV, Pillow). Jede Einstellung besteht aus Ebenen mit eigener Tiefe; die Kamera fährt durch sie hindurch."""
from pathlib import Path
import math

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
class Fett(ImageFont.FreeTypeFont):
    """Fetter Schnitt aus dem normalen: Der mitgelieferte fette Schnitt der freien EB Garamond hat keine Umlaute."""
    def getmask2(self, text, mode="", direction=None, features=None, language=None, stroke_width=0, *a, **k): return super().getmask2(text, mode, direction, features, language, stroke_width + self.size * .010, *a, **k)


def schrift(name, gr):
    """Garamond der Reihe: EB Garamond (freie Lizenz, Ordner schriften/), überall gleich"""
    f = {"GARABD.TTF": "EBGaramond12-Regular.otf", "GARAIT.TTF": "EBGaramond12-Italic.otf", "GARA.TTF": "EBGaramond12-Regular.otf"}.get(name, name)
    return (Fett if name == "GARABD.TTF" else ImageFont.truetype)(str(Path(__file__).resolve().parent / "schriften" / f), int(gr * .96))


def fehlende(text, f):
    """Zeichen, die die Schrift nicht kennt (sie erscheinen im Bild als leeres Kästchen)"""
    leer = bytes(f.getmask("\uffff")); return sorted({c for c in text if not c.isspace() and bytes(f.getmask(c)) == leer})


SCHWARZ, NACHT, BLAU, HELLBLAU = (7, 7, 10), (14, 19, 28), (36, 54, 72), (112, 146, 166)
KNOCHEN, KNOCHEN2, KNOCHEN3 = (226, 211, 178), (158, 140, 110), (92, 78, 60)
BLUT, BLUT2, BLUT3 = (176, 20, 18), (98, 10, 13), (48, 6, 9)
GOLD, GOLD2, GLUT = (214, 156, 60), (122, 80, 26), (255, 150, 54)
HAUT, HAUT2, HOLZ, STEIN = (196, 140, 100), (110, 66, 46), (58, 38, 26), (52, 54, 60)


def kurve(pts, zu=True, schritt=4.0):
    """Catmull-Rom-Kurve durch die Punkte."""
    p = np.asarray(pts, float)
    if len(p) < 3: return p
    e = np.vstack([p[-1], p, p[0], p[1]]) if zu else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, 12, endpoint=False)[:, None]; q = []
    for a, b, c, d in zip(e[:-3], e[1:-2], e[2:-1], e[3:]): q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(q) if zu else np.vstack(q + [p[-1:]])


def form(x, y, s=1.0, flip=False, dreh=0.0):
    c, si = math.cos(dreh), math.sin(dreh)

    def f(pts):
        p = np.asarray(pts, float).reshape(-1, 2).copy()
        if flip: p[:, 0] *= -1
        return np.c_[x + s * (p[:, 0] * c - p[:, 1] * si), y + s * (p[:, 0] * si + p[:, 1] * c)]
    f.s = s
    return f


sp = lambda p: list(p) + [(-x, y) for x, y in reversed(p)]     # Hälfte -> spiegelgleiche Form
kreis = lambda x, y, a, b=None, n=20: [(x + a * math.cos(q), y + (a if b is None else b) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, n + 1)[:-1]]


def rauschfeld(seed, zellen=8, okt=4, w=W, h=H):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); s = 0
    for o in range(okt):
        n = zellen * 2 ** o; g = r.random((max(2, n * h // w) + 2, n + 2)).astype(np.float32); out += cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC) * .5 ** o; s += .5 ** o
    out /= s; return np.clip((out - out.min()) / (out.max() - out.min()), 0, 1)


class Ebene:
    """tiefe: 0 = fern (fährt kaum mit), 1 = Motiv, >1 = ganz vorn. weg(t) -> (dx, dy, größe, drehung, deckkraft) um den Punkt mitte."""
    def __init__(self, tiefe=1.0, licht=False, weg=None, mitte=(540, 700), leben=1.0, flacker=0.0, unschaerfe=0):
        self.tiefe, self.licht, self.weg, self.mitte, self.leben, self.flacker, self.un = tiefe, licht, weg, mitte, leben, flacker, unschaerfe
        self.im = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im); self.r = np.random.default_rng(int(tiefe * 100) + 3); self.zusatz = None

    _x = staticmethod(lambda p: [(float(a) * 2, float(b) * 2) for a, b in p])

    def f(self, pts, col, rund=True):
        """Fläche"""
        p = kurve(pts) if rund else np.asarray(pts, float); self.d.polygon(self._x(p), fill=tuple(col) + (() if len(col) == 4 else (255,))); return p

    def maske(self, p):
        m = Image.new("L", (W * 2, H * 2)); ImageDraw.Draw(m).polygon(self._x(p), fill=255); return m

    def in_(self, basis, pts, col, rund=True):
        """Fläche, aber nur innerhalb der Form basis (Schatten- und Lichtflächen)"""
        p = kurve(pts) if rund else np.asarray(pts, float); b = np.asarray(basis)
        x0, y0 = [max(0, int(v * 2) - 4) for v in np.maximum(b.min(0), p.min(0))]; x1, y1 = [int(v * 2) + 4 for v in np.minimum(b.max(0), p.max(0))]; x1, y1 = min(x1, W * 2), min(y1, H * 2)
        if x1 <= x0 or y1 <= y0: return p
        def m(q): i = Image.new("L", (x1 - x0, y1 - y0)); ImageDraw.Draw(i).polygon([(a * 2 - x0, c * 2 - y0) for a, c in q], fill=255); return i
        self.im.paste(tuple(col), (x0, y0, x1, y1), ImageChops.multiply(m(b), m(p))); return p

    def s(self, pts, w, col, rund=True, spitz=True):
        """Pinselstrich, an den Enden spitz"""
        q = kurve(pts, False) if rund else np.asarray(pts, float); n = max(6, int(np.hypot(*np.diff(q, axis=0).T).sum() / 3)); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, c[-1], n)
        p = np.c_[np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1])]; g = np.gradient(p, axis=0); g /= np.hypot(*g.T)[:, None] + 1e-6; k = (np.sin(np.pi * np.linspace(.03, .97, n)) ** .6 if spitz else np.ones(n)) * w / 2; nrm = np.c_[-g[:, 1], g[:, 0]] * k[:, None]
        self.d.polygon(self._x(np.vstack([p + nrm, (p - nrm)[::-1]])), fill=tuple(col) + (() if len(col) == 4 else (255,)))

    def rillen(self, basis, winkel, abstand, w, col, von=0.0, bis=1.0, seed=1):
        """Holzschnitt-Rillen: Keile, die auf einer Seite der Form breit beginnen und auslaufen (von/bis: Lage entlang der Rille)"""
        r = np.random.default_rng(seed); b = np.asarray(basis); c, s = math.cos(winkel), math.sin(winkel); q = np.c_[b[:, 0] * c + b[:, 1] * s, -b[:, 0] * s + b[:, 1] * c]; a, e = q, np.roll(q, -1, 0)
        for y in np.arange(q[:, 1].min() + abstand * .6, q[:, 1].max(), abstand):
            y += r.uniform(-.2, .2) * abstand; m = (a[:, 1] > y) != (e[:, 1] > y); xs = np.sort(a[m, 0] + (y - a[m, 1]) / (e[m, 1] - a[m, 1]) * (e[m, 0] - a[m, 0]))
            for x0, x1 in zip(xs[::2], xs[1::2]):
                L = x1 - x0
                if L < 6: continue
                p0, p1 = x0 + L * von, x0 + L * (bis if bis < von else von + (bis - von) * r.uniform(.55, 1)); p1 = x0 + L * (von - (von - bis) * r.uniform(.55, 1)) if bis < von else p1
                k = np.array([(p0, y - w / 2), (p1, y), (p0, y + w / 2)]); self.d.polygon(self._x(np.c_[k[:, 0] * c - k[:, 1] * s, k[:, 0] * s + k[:, 1] * c]), fill=tuple(col) + (255,))

    def text(self, xy, txt, font, col, anker="mm", dreh=0):
        f = font.font_variant(size=font.size * 2)
        if dreh:
            i = Image.new("RGBA", self.im.size); ImageDraw.Draw(i).text((xy[0] * 2, xy[1] * 2), txt, font=f, fill=tuple(col) + (255,), anchor=anker); self.im.alpha_composite(i.rotate(dreh, Image.BICUBIC, center=(xy[0] * 2, xy[1] * 2)))
        else: self.d.text((xy[0] * 2, xy[1] * 2), txt, font=f, fill=tuple(col) + (255,), anchor=anker)

    def schein(self, x, y, r, col, k=1.0, hoch=1.0):
        """Lichtschein (nur auf Lichtebenen)"""
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(xx - x, (yy - y) / hoch) / r; g = (np.clip(1 - d, 0, 1) ** 2.2 * k)[..., None] * np.array(col, np.float32); self.zusatz = g if self.zusatz is None else self.zusatz + g; return self

    def strahl(self, pts, col, k=.5, weich=26, seed=4):
        """Lichtbahn mit Staub"""
        m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon([tuple(p) for p in pts], fill=255); g = np.asarray(m.filter(ImageFilter.GaussianBlur(weich)), np.float32) / 255; y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
        g = g * (.55 + .45 * rauschfeld(seed, 5, 4)) * np.clip(1.1 - (np.arange(H)[:, None] - y0) / max(1, y1 - y0) * .8, .1, 1); g = (g * k)[..., None] * np.array(col, np.float32); self.zusatz = g if self.zusatz is None else self.zusatz + g; return self

    def fertig(self, korn):
        if self.licht: self.a = np.clip(self.zusatz, 0, 255).astype(np.uint8); self.im = self.d = self.zusatz = None; return self
        im = self.im.resize((W, H), Image.BOX)
        if self.un: im = im.filter(ImageFilter.GaussianBlur(self.un))
        a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; rgb = a[..., :3]
        hell = rgb.max(-1, keepdims=True) / 255; rgb = rgb * (1 - .42 * np.clip(hell * 1.5, 0, 1) * korn[..., None])      # Druckfarbe: helle Flächen leicht abgerieben
        self.a = np.concatenate([rgb * al, al * 255], -1).astype(np.uint8); self.im = self.d = None; return self


def grund(oben, unten, seed=1, fleck=.5, mitte=None):
    """Hintergrund: Verlauf mit rauer, wolkiger Tusche"""
    v = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; a = np.array(oben, np.float32) * (1 - v) + np.array(unten, np.float32) * v; n = rauschfeld(seed, 4, 6); n2 = rauschfeld(seed + 9, 90, 2)
    a = a * (1 - fleck + 2 * fleck * n ** 1.3)[..., None] * (.93 + .14 * n2)[..., None]; e = Ebene(.0); e.a = np.concatenate([np.clip(a, 0, 255), np.full((H, W, 1), 255, np.float32)], -1).astype(np.uint8); e.im = e.d = None; return e


# ── Figuren ─────────────────────────────────────────────────────────────────────────────────
HIRN = [(0, -215), (85, -205), (150, -150), (172, -70), (158, 0), (148, 45), (120, 72), (112, 120), (88, 158), (76, 204), (40, 230), (0, 234)]
HUT = [(160, -96), (156, -200), (118, -330), (50, -436), (0, -470)]


def hut(e, f, licht=KNOCHEN, dunkel=KNOCHEN3, seite=1, band=GOLD):
    """Kegelförmige Papsthaube mit Goldreif und Kreuz"""
    p = e.f(f(sp(HUT)[:5] + [(-x, y) for x, y in reversed(HUT)][1:] + [(0, -62)]), licht)
    e.in_(p, f([(seite * 30, -500), (seite * 10, -330), (seite * 48, -200), (seite * 20, -40), (seite * 300, -40), (seite * 300, -500)]), dunkel); e.in_(p, f([(seite * 95, -500), (seite * 82, -300), (seite * 122, -180), (seite * 110, -40), (seite * 300, -40), (seite * 300, -500)]), SCHWARZ)
    e.rillen(p, .1, 17 * f.s, 5 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .5, 5)
    b = e.f(f([(-168, -150), (-90, -122), (0, -112), (90, -122), (168, -150), (166, -84), (90, -56), (0, -46), (-90, -56), (-166, -84)]), band); e.in_(b, f([(seite * 40, -200), (seite * 60, 0), (seite * 300, 0), (seite * 300, -200)]), GOLD2, False)
    for i in range(-3, 4): e.f(f(kreis(i * 46, -84 - abs(i) ** 1.6 * 4.2, 12)), BLUT if i % 2 else SCHWARZ)
    e.f(f([(-9, -330), (9, -330), (9, -286), (46, -286), (46, -268), (9, -268), (9, -190), (-9, -190), (-9, -268), (-46, -268), (-46, -286), (-9, -286)]), BLUT, False)


def schaedel(e, f, seite=1, mund=0.0, haube=True, glimmen=None, licht=KNOCHEN):
    p = e.f(f(sp(HIRN)), licht)
    e.in_(p, f([(seite * 60, -260), (seite * 40, -120), (seite * 78, -40), (seite * 52, 60), (seite * 80, 130), (seite * 40, 260), (seite * 300, 260), (seite * 300, -260)]), KNOCHEN2)
    e.in_(p, f([(seite * 118, -260), (seite * 104, -90), (seite * 132, -20), (seite * 92, 70), (seite * 66, 140), (seite * 60, 260), (seite * 300, 260), (seite * 300, -260)]), SCHWARZ)
    e.rillen(p, -.12, 13 * f.s, 5 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .52, 7)
    for v in (-1, 1):
        e.f(f([(v * x, y) for x, y in ((24, -26), (56, -58), (112, -54), (132, -10), (110, 38), (64, 44), (30, 20))]), SCHWARZ)
        e.in_(p, f([(v * x, y) for x, y in ((156, 44), (112, 58), (80, 104), (90, 158), (124, 120))]), SCHWARZ)
        e.s(f([(v * 22, -46), (v * 60, -78), (v * 122, -72)]), 9 * f.s, SCHWARZ)
        if glimmen: e.f(f(kreis(v * 74, -6, 9)), glimmen); e.f(f(kreis(v * 74, -6, 4)), (255, 220, 190))
    e.f(f([(0, 24), (24, 66), (27, 92), (9, 99), (0, 84), (-9, 99), (-27, 92), (-24, 66)]), SCHWARZ)
    m = mund * 34
    if m > 1: e.f(f([(-74, 134), (0, 146), (74, 134), (66, 158 + m), (0, 168 + m), (-66, 158 + m)]), SCHWARZ)
    for v, y in ((0, 0), (1, m)):
        for i in range(-4, 5): x = i * 15.5; yy = 142 - abs(i) ** 1.7 * .9 + y; e.f(f([(x - 7, yy - 16 + 20 * v), (x + 7, yy - 16 + 20 * v), (x + 6, yy + 1 + 20 * v), (x - 6, yy + 1 + 20 * v)]), KNOCHEN if x * seite < 24 else KNOCHEN2, False); e.s(f([(x + 8, yy - 24 + 20 * v), (x + 8, yy + 6 + 20 * v)]), 3.4 * f.s, SCHWARZ)
    e.s(f([(-82, 128), (-40, 143), (0, 147), (40, 143), (82, 128)]), 7 * f.s, SCHWARZ)
    for q in ([(-60, -200), (-44, -160), (-66, -130), (-40, -96)], [(-44, -160), (-20, -148)], [(-130, -90), (-112, -76), (-118, -56)], [(-30, 190), (-14, 206), (-24, 224)]): e.s(f(q), 5 * f.s, SCHWARZ)
    if haube: hut(e, f, seite=seite)


def papstkopf(e, f, seite=1, augen=(255, 236, 200), haube=True, mund=0.0, licht=HAUT):
    """Stephan: hager, von unten beleuchtet"""
    p = e.f(f(sp([(0, -140), (112, -130), (130, -30), (114, 70), (84, 150), (40, 208), (0, 220)])), licht)
    e.in_(p, f([(seite * 14, -200), (seite * 8, -60), (seite * 26, 30), (seite * 10, 110), (seite * 30, 240), (seite * 260, 240), (seite * 260, -200)]), HAUT2); e.in_(p, f([(seite * 70, -200), (seite * 56, 0), (seite * 34, 90), (seite * 50, 240), (seite * 260, 240), (seite * 260, -200)]), SCHWARZ)
    if haube: e.in_(p, f([(-200, -200), (200, -200), (200, -92), (0, -78), (-200, -92)]), SCHWARZ)
    for v in (-1, 1):
        e.f(f([(v * x, y) for x, y in ((12, -26), (44, -70), (112, -84), (120, -40), (82, -12), (36, -4))]), SCHWARZ); e.f(f([(v * x, y) for x, y in ((34, -30), (62, -44), (92, -42), (70, -27))]), augen); e.f(f(kreis(v * 62, -36, 7.5)), SCHWARZ); e.s(f([(v * 12, -40), (v * 50, -76), (v * 118, -92)]), 20 * f.s, SCHWARZ)
        e.in_(p, f([(v * x, y) for x, y in ((122, 4), (84, 34), (62, 104), (76, 168), (112, 90))]), SCHWARZ); e.s(f([(v * 34, 66), (v * 60, 100), (v * 62, 140)]), 6 * f.s, SCHWARZ)
    e.f(f([(seite * 2, -40), (seite * 18, 20), (seite * 40, 66), (seite * 18, 82), (0, 74), (seite * -22, 78), (seite * -8, 66), (seite * 8, 20)]), SCHWARZ)
    e.f(f([(-54, 128), (-20, 116), (0, 121), (20, 116), (54, 128), (26, 130 + 40 * mund), (0, 132 + 44 * mund), (-26, 130 + 40 * mund)]), SCHWARZ); e.s(f([(-28, 162 + 24 * mund), (0, 168 + 24 * mund), (28, 162 + 24 * mund)]), 5 * f.s, SCHWARZ)
    e.rillen(p, .25, 14 * f.s, 4 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .55, 8)
    if haube: hut(e, f, seite=seite)


def schultern(e, f, farbe=BLUT, dunkel=BLUT2, seite=1, lang=900):
    """Brustbild: Mantel mit Pallium"""
    p = e.f(f([(-70, 190), (-190, 250), (-330, 330), (-400, 520), (-440, lang), (440, lang), (400, 520), (330, 330), (190, 250), (70, 190)]), farbe)
    e.in_(p, f([(seite * 60, 150), (seite * 90, 400), (seite * 30, lang + 60), (seite * 600, lang + 60), (seite * 600, 150)]), dunkel); e.in_(p, f([(seite * 220, 150), (seite * 200, 450), (seite * 160, lang + 60), (seite * 600, lang + 60), (seite * 600, 150)]), SCHWARZ)
    for x in (-330, -250, -170, 150, 240): e.f(f([(x, 360 + abs(x) * .3), (x + 16, 620), (x + 6, lang), (x - 26, lang), (x - 12, 620)]), SCHWARZ)
    e.rillen(p, .2, 26 * f.s, 9 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .55, 3)
    for v in (-1, 1): q = e.f(f([(v * 150, 236), (v * 214, 262), (v * 40, 520), (0, 560), (v * -8, 480)]), KNOCHEN if v != seite else KNOCHEN2, False)
    e.f(f([(-36, 480), (36, 480), (40, lang), (-40, lang)]), KNOCHEN, False); e.f(f([(seite * 8, 500), (seite * 36, 480), (seite * 40, lang), (seite * 12, lang)]), KNOCHEN3, False)
    for x, y in ((0, 600), (0, 780), (-104, 372), (104, 372)):
        for a, b in ((7, 28), (28, 7)): e.f(f([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]), SCHWARZ, False)


def knochen(e, a, b, w, col=KNOCHEN, rand=SCHWARZ):
    """Fingerglied mit verdickten Enden"""
    a, b = np.array(a, float), np.array(b, float); n = (b - a) / (np.hypot(*(b - a)) + 1e-6); q = np.array([-n[1], n[0]])
    for k, c in ((1.32, rand), (1.0, col)):
        v = w * k; e.d.polygon(e._x([a + q * v * .5, a + (b - a) * .5 + q * v * .3, b + q * v * .5, b - q * v * .5, a + (b - a) * .5 - q * v * .3, a - q * v * .5]), fill=c + (255,))
        for z in (a, b): e.f(kreis(z[0], z[1], v * .62), c)
    e.s([a + (b - a) * .15 - q * w * .22, b - (b - a) * .15 - q * w * .22], w * .3, KNOCHEN2)


def knochenhand(e, f, finger=(0, 1, 2, 3, 4), segen=False, nur=False):
    """Skeletthand, Finger nach oben. segen: Ring- und kleiner Finger gekrümmt. nur: nur die Finger, ohne Mittelhand"""
    W_ = [(-74, -40, -1.05, .72), (-46, -92, -.24, .98), (-10, -104, -.03, 1.1), (28, -96, .15, 1.0), (62, -76, .36, .8)]
    if not nur:
        for v in (-26, 26): knochen(e, f([(v * .8, 250)])[0], f([(v, 60)])[0], 34 * f.s)
        for i, (x, y) in enumerate(((-34, 44), (-4, 50), (28, 44), (-22, 20), (12, 22), (38, 16))): e.f(f(kreis(x, y, 22, 17)), SCHWARZ); e.f(f(kreis(x, y, 17, 13)), KNOCHEN if i % 3 else KNOCHEN2)
        for i, (x, y, w, l) in enumerate(W_): knochen(e, f([(x * .42, 4)])[0], f([(x, y)])[0], 19 * f.s)
    for i, (x, y, w, l) in enumerate(W_):
        if i not in finger: continue
        krumm = segen and i in (3, 4); a = np.array([x, y - 10.]); v = w
        for j, g in enumerate((78, 52, 38) if i else (62, 46)):
            v += (.95 if j else .35) * (1 if krumm else 0) * (-1.6 if j else 1); b = a + g * l * np.array([math.sin(v), -math.cos(v)]); knochen(e, f([a])[0], f([b])[0], (18 - j * 2.5) * f.s); a = b + 9 * np.array([math.sin(v), -math.cos(v)])


def thron(e, f, gold=GOLD):
    p = e.f(f([(-300, 560), (-300, -600), (-190, -680), (0, -840), (190, -680), (300, -600), (300, 560)]), (30, 20, 18), False); e.in_(p, f([(-262, 560), (-262, -570), (-170, -640), (0, -780), (170, -640), (262, -570), (262, 560)]), (54, 12, 14), False)
    e.rillen(np.array(f([(-262, 560), (-262, -570), (262, -570), (262, 560)])), 1.57, 34 * f.s, 12 * f.s, (20, 6, 8), 0, 1, 2)
    e.s(f([(-280, 560), (-280, -585), (-180, -662), (0, -812), (180, -662), (280, -585), (280, 560)]), 9 * f.s, gold, False, False); e.s(f([(-252, 560), (-252, -565), (-165, -630), (0, -766), (165, -630), (252, -565), (252, 560)]), 4 * f.s, GOLD2, False, False)
    for v in (-1, 1): e.f(f(kreis(v * 300, -640, 34)), gold); e.f(f(kreis(v * 292, -632, 24)), GOLD2); e.f(f([(v * 288, -676), (v * 300, -770), (v * 312, -676)]), gold, False)
    e.f(f(kreis(0, -690, 34)), gold); e.f(f(kreis(0, -690, 22)), BLUT); e.f(f([(-10, -930), (10, -930), (10, -895), (40, -895), (40, -877), (10, -877), (10, -820), (-10, -820), (-10, -877), (-40, -877), (-40, -895), (-10, -895)]), gold, False)


def thronleiche(e, f, seite=1, dreh=.16, mund=.5, glimmen=None):
    """Der Tote im Ornat auf dem Thron"""
    p = e.f(f([(-64, -310), (-190, -262), (-262, -90), (-276, 70), (-226, 190), (-270, 560), (270, 560), (226, 190), (276, 70), (262, -90), (190, -262), (64, -310)]), BLUT)
    e.in_(p, f([(seite * 50, -340), (seite * 90, -60), (seite * 40, 200), (seite * 90, 600), (seite * 400, 600), (seite * 400, -340)]), BLUT2); e.in_(p, f([(seite * 190, -340), (seite * 176, -60), (seite * 150, 220), (seite * 190, 600), (seite * 400, 600), (seite * 400, -340)]), SCHWARZ)
    for x, y0 in ((-200, 210), (-140, 160), (-84, 220), (84, 180), (140, 210), (200, 190)): e.f(f([(x * .8, y0), (x + 14, 400), (x + 10, 570), (x - 22, 570), (x - 10, 400)]), SCHWARZ)
    e.f(f([(-150, 40), (-60, 110), (60, 112), (150, 40), (120, 120), (0, 156), (-120, 120)]), SCHWARZ); e.rillen(p, .15, 24 * f.s, 8 * f.s, SCHWARZ, 1.0 if seite > 0 else 0, .6, 3)
    for v in (-1, 1): e.f(f([(v * 120, -284), (v * 168, -262), (v * 30, -60), (0, -30), (v * -8, -96)]), KNOCHEN if v != seite else KNOCHEN2, False)
    e.f(f([(-28, -90), (28, -90), (32, 470), (-32, 470)]), KNOCHEN, False); e.f(f([(seite * 8, -80), (seite * 28, -90), (seite * 32, 470), (seite * 10, 470)]), KNOCHEN3, False)
    for x, y in ((0, 10), (0, 180), (0, 340), (-82, -170), (82, -170)):
        for a, b in ((5, 20), (20, 5)): e.f(f([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]), SCHWARZ, False)
    for v in (-1, 1):
        a = e.f(f([(v * 200, -240), (v * 268, -120), (v * 320, 20), (v * 330, 80), (v * 226, 96), (v * 196, 10), (v * 170, -80)]), BLUT if v != seite else BLUT2); e.f(f([(v * 330, 72), (v * 226, 92), (v * 230, 112), (v * 334, 94)]), GOLD if v != seite else GOLD2, False)
        e.f(f([(v * 214, 128), (v * 352, 116), (v * 356, 156), (v * 214, 164)]), GOLD2, False); e.f(f([(v * 330, 150), (v * 352, 150), (v * 352, 560), (v * 330, 560)]), GOLD2, False)
        c = f([(v * 288, 100)])[0]; knochenhand(e, form(c[0], c[1], f.s * .42, v > 0, math.pi + v * .12), finger=(0, 1, 2, 3, 4))
    k = f([(-14 * seite, -420)])[0]
    for y in (-326, -300): e.f(f(kreis(-4 * seite, y, 26, 15)), SCHWARZ); e.f(f(kreis(-4 * seite, y, 21, 11)), KNOCHEN2)
    schaedel(e, form(k[0], k[1], f.s * .62, False, dreh), seite, mund, True, glimmen)


def saeulenwand(e, y0=0, y1=1500, farbe=(26, 32, 42), licht=(52, 64, 80), breit=6, mitte=540, loch=(6, 8, 12)):
    """Kirchenschiff: Rundbögen und Säulen, zur Mitte hin fluchtend"""
    e.f([(-60, y0), (W + 60, y0), (W + 60, y1), (-60, y1)], farbe, False)
    for v in (-1, 1):
        x = 250.0; b = 90.0
        for i in range(breit):
            a, c = mitte + v * x, mitte + v * (x + b); h = 330 + x * .62; yb = 960 - h * .55
            e.f([(a, y1), (a, yb), *[(a + (c - a) * (.5 - .5 * math.cos(q)), yb - abs(c - a) * .62 * math.sin(q)) for q in np.linspace(0, math.pi, 12)], (c, yb), (c, y1)], loch, False)
            pw = b * .30; xa = mitte + v * (x + b); e.f([(xa, yb - 14), (xa + v * pw, yb - 14), (xa + v * pw, y1), (xa, y1)], licht, False); e.f([(xa + v * pw * .55, yb - 14), (xa + v * pw, yb - 14), (xa + v * pw, y1), (xa + v * pw * .55, y1)], SCHWARZ, False); e.f([(xa - v * 8, yb - 34), (xa + v * (pw + 8), yb - 34), (xa + v * pw, yb - 8), (xa, yb - 8)], licht, False)
            x += b + pw; b *= 1.28


def menge(e, y, n, h, col, seed=1, haube=0, x0=-40, x1=1120, licht=None):
    """Menschenmenge als Schattenriss"""
    r = np.random.default_rng(seed)
    for i, x in enumerate(np.linspace(x0, x1, n)):
        x += r.uniform(-.25, .25) * (x1 - x0) / n; k = h * r.uniform(.85, 1.15); yy = y + r.uniform(-.12, .12) * h; f = form(x, yy, k / 100, r.random() < .5)
        p = e.f(f([(-16, 24), (-52, 44), (-66, 120), (-70, 900), (70, 900), (66, 120), (52, 44), (16, 24)]), col); q = e.f(f([(-24, -4), (-20, -30), (0, -40), (20, -30), (25, -4), (17, 24), (0, 34), (-17, 24)]), col)
        if r.random() < haube: e.f(f([(-28, -14), (-22, -70), (0, -112), (22, -70), (28, -14)]), col)
        if licht: e.s(f([(-24, -4), (-20, -30), (0, -40)]), 5 * k / 100, licht); e.s(f([(-20, 26), (-52, 44), (-66, 120)]), 6 * k / 100, licht)


def fackel(e, licht, x, y, s=1.0, dreh=0.0, k=.5):
    f = form(x, y, s, False, dreh); e.f(f([(-9, 0), (9, 0), (7, 300), (-7, 300)]), HOLZ, False); e.f(f([(-20, 0), (20, 0), (13, 44), (-13, 44)]), SCHWARZ, False)
    e.f(f([(-26, 6), (-34, -40), (-14, -84), (-18, -124), (12, -96), (20, -140), (36, -60), (28, 6), (0, 20)]), (232, 92, 24)); e.f(f([(-15, 4), (-19, -30), (-4, -62), (6, -90), (18, -34), (15, 4), (0, 13)]), (255, 214, 120))
    if licht is not None: q = f([(0, -40)])[0]; licht.schein(q[0], q[1], 330 * s, GLUT, k)


def kerze(e, licht, x, y, h=150, w=22, k=.4, r=260):
    e.f([(x - w / 2, y), (x + w / 2, y), (x + w / 2 + 2, y + h), (x - w / 2 - 2, y + h)], KNOCHEN, False); e.f([(x + w * .1, y), (x + w / 2, y), (x + w / 2 + 2, y + h), (x + w * .1, y + h)], KNOCHEN3, False); e.f([(x - w / 2, y - 3), (x - w / 2 - 3, y + h * .3), (x - w / 4, y + h * .18)], KNOCHEN)
    e.f([(x - 9, y - 12), (x - 11, y - 34), (x, y - 72), (x + 11, y - 34), (x + 9, y - 12), (x, y - 4)], (255, 176, 70)); e.f([(x - 5, y - 14), (x - 5, y - 30), (x, y - 50), (x + 5, y - 30), (x + 5, y - 14)], (255, 240, 200))
    if licht is not None: licht.schein(x, y - 34, r, GLUT, k)
