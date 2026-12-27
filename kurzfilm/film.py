"""Tägliche TikTok-Kurzfilme für Zitat des Tages und Wort des Tages: gezeichnete, bewegte Szenen, Rätsel, Musik und Geräusche.
Ersetzt nur auf TikTok das alte Kartenvideo (das kam dort über null Aufrufe nicht hinaus). Alle anderen Plattformen bleiben, wie sie sind.

  zitat(quote, day, sprich) / wort(w, weitere, day, sprich) -> (Path, Beschreibung)
  python kurzfilm/film.py probe     Probelauf mit echten Daten, legt mp4 und Übersichtsbild nach out/ und postet nichts
"""
import datetime as dt
import math
import os
import random
import subprocess
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).resolve().parent
sys.path[:0] = [str(HIER), str(HIER.parent)]
import szenen as sz
import texte as tx

VORSCHAU_MS = 1500          # Bild für die Kachel im Profil (setzen zitat() und wort())
W, H, FPS, SR, RAND = 1080, 1920, 30, 44100, sz.RAND
# Sichtbarer Bereich auf TikTok: oben Suchleiste (bis y 280), rechts Knöpfe (ab x 945), unten Beschreibung (ab y 1640)
X0, X1, OBEN, UNTEN = 150, 930, 310, 1610
MITTE = (X0 + X1) // 2
WEISS, GRUEN, ROT = (255, 252, 244), (96, 214, 130), (226, 92, 84)

STICHWORTE = [("winterdorf", "schnee winter weihnacht frost eis januar kalt raun advent christ stern­singer krippe heilig"), ("meer", "meer see wasser schiff wein tropfen welle insel fisch sturm strom reise"),
              ("sternwarte", "stern himmel welt nacht mond unendlich ewig wahrheit gott licht traum all"), ("lager", "feuer flamme glut fackel freund wärme gäste gemein"),
              ("wald", "wald baum natur geheim furcht angst dunkel still weg­los"), ("feld", "feld blume wind herbst sommer garten erde frei ernte frühling leben liebe glück"),
              ("berge", "berg gipfel mut ziel hoch kraft wagen edle groß stark ausdauer"), ("weg", "weg gehen wandre schritt anfang beginn aufbruch zeit suchen irr zukunft"),
              ("stadt", "stadt mensch gesell nachbar haus volk staat leute arbeit"), ("bruecke", "brücke fluss fließ vergeh erinner sehn abschied heim"),
              ("buehne", "bühne rolle theater faust hamlet lachen komö spiel kunst könig narr"), ("stube", "buch wort schreib brief lesen denk lernen wissen sprache satz gedicht vernunft")]
KLANG = {"berge": "wind", "feld": "wind", "winterdorf": "wind", "sternwarte": "grillen", "meer": "wellen", "bruecke": "wellen", "stube": "feuer", "lager": "feuer",
         "weg": "grillen", "wald": "grillen", "stadt": "wind", "buehne": ""}


# ---------------------------------------------------------------- Schrift

def schriftdatei(muster):
    return subprocess.check_output(["fc-match", "-f", "%{file}", muster]).decode().strip()


_datei, _schrift, _bild = {}, {}, {}


def schrift(art, gr):
    if art not in _datei:
        _datei[art] = schriftdatei({"serif": "Noto Serif:style=Bold", "kursiv": "Noto Serif:style=Italic", "fett": "Noto Sans:style=Bold", "sans": "Noto Sans:style=Regular"}[art])
    if (art, gr) not in _schrift:
        _schrift[art, gr] = ImageFont.truetype(_datei[art], gr)
    return _schrift[art, gr]


def umbruch(woerter, f, breite):
    z = [[]]
    for i, w in enumerate(woerter):
        if z[-1] and f.getlength(" ".join([woerter[k] for k in z[-1]] + [w])) > breite:
            z.append([])
        z[-1].append(i)
    return z


def passend(woerter, art, von, bis, breite, hoehe, lh=1.3):
    """Größte Schrift, bei der alles in den Kasten passt"""
    for gr in range(von, bis - 1, -2):
        f = schrift(art, gr)
        z = umbruch(woerter, f, breite)
        if len(z) * gr * lh <= hoehe and max(f.getlength(w) for w in woerter) <= breite:
            break
    return f, z, gr * lh


def premult(im):
    a = np.asarray(im).astype(np.uint16)
    al = a[..., 3:]
    return np.concatenate([a[..., 2::-1] * al // 255, al], -1).astype(np.uint8)


def block(schluessel, woerter, f, z, lh, farben, y, mitte=MITTE, anker="oben"):
    """Textblock mit weichem Schatten; farben: je Wort Farbe oder None (unsichtbar). Ergebnis (Bild, x, y)"""
    if schluessel in _bild:
        return _bild[schluessel]
    p, b = 40, int(max(f.getlength(" ".join(woerter[k] for k in q)) for q in z)) + 80
    h = int(len(z) * lh) + 80
    im = Image.new("RGBA", (b, h), (0, 0, 0, 0))
    m = Image.new("L", (b, h))
    d, dm = ImageDraw.Draw(im), ImageDraw.Draw(m)
    for i, q in enumerate(z):
        x, yy = (b - f.getlength(" ".join(woerter[k] for k in q))) / 2, p + i * lh
        for k in q:
            if farben[k]:
                dm.text((x, yy + 3), woerter[k], font=f, fill=255, stroke_width=5, stroke_fill=255)
            x += f.getlength(woerter[k] + " ")
    s = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(225, int(v * 1.15)))
    im = Image.merge("RGBA", (*Image.new("RGB", (b, h), (8, 8, 16)).split(), s))
    d = ImageDraw.Draw(im)
    for i, q in enumerate(z):
        x, yy = (b - f.getlength(" ".join(woerter[k] for k in q))) / 2, p + i * lh
        for k in q:
            if farben[k]:
                d.text((x, yy), woerter[k], font=f, fill=farben[k] + (255,))
            x += f.getlength(woerter[k] + " ")
    y0 = {"oben": y, "mitte": y - len(z) * lh / 2, "unten": y - len(z) * lh}[anker]
    if len(_bild) > 60:
        _bild.pop(next(iter(_bild)))
    _bild[schluessel] = (premult(im), int(mitte - b / 2), int(y0 - p))
    return _bild[schluessel]


def lege(ziel, was, a=1.0, g=1.0):
    """Bild (vorvervielfachtes BGRA) auf den Rahmen legen, mit Deckkraft a und Größe g um die eigene Mitte"""
    im, x, y = was
    if a <= .01:
        return
    if g != 1:
        h, b = im.shape[:2]
        im = cv2.resize(im, (max(1, int(b * g)), max(1, int(h * g))), interpolation=cv2.INTER_LINEAR)
        x, y = int(x + (b - im.shape[1]) / 2), int(y + (h - im.shape[0]) / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + im.shape[1]), min(H, y + im.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    q = im[y0 - y:y1 - y, x0 - x:x1 - x]
    if a < .99:
        q = cv2.convertScaleAbs(q, alpha=a)
    z = ziel[y0:y1, x0:x1]
    al = cv2.bitwise_not(q[..., 3])
    cv2.multiply(z, cv2.merge([al] * 4), dst=z, scale=1 / 255)
    cv2.add(z, q, dst=z)


def sanft(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def federn(u):
    """Kurzes Aufspringen: 0 -> leicht über 1 -> 1"""
    return 1.0 if u >= 1 else max(.01, 1 - (1 - u) ** 3 * math.cos(u * 5))


# ---------------------------------------------------------------- Bild

def szene_malen(ziel, ctx, s, t, dauer):
    u = sanft(t / dauer) if dauer < 6 else t / dauer
    fx, fy = s.fahrt
    for e in s.ebenen:
        tiefe = e.tiefe if isinstance(e, sz.Ebene) else e[0]
        z = 1.02 + .085 * u * (.25 + tiefe)
        dx, dy = fx * (u - .5) * 120 * tiefe, fy * (u - .5) * 60 * tiefe
        cx, cy = 540, 1050
        ox, oy = cx - z * cx + dx, cy - z * cy + dy            # Bild = z * p + o
        if not isinstance(e, sz.Ebene):
            ctx.save()
            ctx.translate(ox, oy)
            ctx.scale(z, z)
            e[1](ctx, t)
            ctx.restore()
            ctx.get_target().flush()
            continue
        y0, y1 = max(0, int(z * (e.y0 - RAND) + oy)), min(H, int(z * (e.y1 - RAND) + oy) + 1)
        if y1 <= y0:
            continue
        M = np.float32([[z, 0, ox - z * RAND], [0, z, oy + z * (e.y0 - RAND) - y0]])
        q = cv2.warpAffine(e.a, M, (W, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if e.deckt else cv2.BORDER_CONSTANT)
        if e.deckt:
            ziel[y0:y1] = q
        else:
            lege(ziel, (q, 0, y0))
        ctx.get_target().mark_dirty()


_VIGNETTE = None


def nachbelichten(ziel, dunkel):
    """Rand etwas dunkler; dunkel = zusätzliche Abdunklung hinter viel Text"""
    global _VIGNETTE
    if _VIGNETTE is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = 1 - .42 * np.clip(np.hypot((xx - 540) / 900, (yy - 960) / 1350) - .35, 0, 1) ** 1.3
        _VIGNETTE = cv2.merge([(v * 255).astype(np.uint8)] * 4)
    cv2.multiply(ziel, _VIGNETTE, dst=ziel, scale=(1 - dunkel) / 255)


def pille(ctx, x, y, b, h, f, a, rand=None):
    r = h / 2
    ctx.new_path()
    ctx.arc(x + b - r, y + r, r, -math.pi / 2, math.pi / 2)
    ctx.arc(x + r, y + r, r, math.pi / 2, 1.5 * math.pi)
    ctx.close_path()
    sz.col(ctx, f, a)
    ctx.fill_preserve()
    sz.col(ctx, rand or f, 1 if rand else 0)
    ctx.set_line_width(4)
    ctx.stroke()


def haeppchen(woerter, zeiten, grenze=30):
    """Untertitel in kurze Stücke teilen, möglichst an Satzzeichen"""
    st, cur = [], []
    for i, w in enumerate(woerter):
        cur.append(i)
        n = len(" ".join(woerter[k] for k in cur))
        naechst = len(woerter[i + 1]) + 1 if i + 1 < len(woerter) else 99
        if n + naechst > grenze or (w[-1] in ".!?:;" and n > 5) or (w[-1] == "," and n > grenze * .6):
            st.append(cur)
            cur = []
    if cur:
        st.append(cur)
    if len(st) > 1 and len(st[-1]) == 1 and len(woerter[st[-1][0]]) < 7 and woerter[st[-2][-1]][-1] not in ".!?":
        rest = st.pop()
        st[-1] += rest
    return st


class Abschnitt:
    def __init__(self, daten, start, dauer, ende, zeiten, szene, farbe):
        self.d, self.start, self.dauer, self.ende, self.szene, self.farbe = daten, start, dauer, ende, szene, farbe
        self.woerter = (daten.get("text") or "").split()
        self.zeiten = zeiten                          # Beginn jedes Worts, gemessen ab Abschnittsbeginn
        self.st = haeppchen(self.woerter, zeiten)
        self.erster = start < .5                     # erster Abschnitt: alles sofort da, kein Einblenden

    def aktiv(self, t):
        return max([i for i, z in enumerate(self.zeiten) if t >= z - .05], default=-1)

    def untertitel(self, ziel, t, y=1390, von=0):
        a = self.aktiv(t)
        if a < von:
            return
        k = next(i for i, q in enumerate(self.st) if a in q)
        q = [i for i in self.st[k] if i >= von]
        w = [self.woerter[i] for i in q]
        f, z, lh = passend(w, "fett", 66, 44, X1 - X0, 190, 1.24)
        farben = [self.farbe if i == a and t < self.zeiten[a] + .9 else WEISS for i in q]
        u = (t - self.zeiten[q[0]] + .05) / .18
        lege(ziel, block((id(self), "u", k, a if self.farbe in farben else -1), w, f, z, lh, farben, y, anker="mitte"), min(1, u * 2), .86 + .14 * federn(u))

    def zeichne(self, ziel, ctx, t):
        art = self.d["art"]
        getattr(self, "z_" + art)(ziel, ctx, t)

    # -- große Schrift am Himmel
    def z_haken(self, ziel, ctx, t):
        w = self.woerter
        f, z, lh = passend(w, "serif", 108, 54, X1 - X0, 560, 1.2)
        a = self.aktiv(t + .1)
        # der ganze Satz steht vom ersten Bild an da: Er muss beim Scrollen sofort lesbar sein
        lege(ziel, block((id(self), a), w, f, z, lh, [self.farbe if i == a else WEISS for i in range(len(w))], 410), 1, .97 + .03 * sanft(t))

    z_frage = z_haken

    def z_erklaerung(self, ziel, ctx, t):
        self.untertitel(ziel, t)
        if self.d.get("wort"):
            w = [self.d["wort"]]
            f, z, lh = passend(w, "serif", 104, 40, X1 - X0, 170)
            lege(ziel, block((id(self), "w"), w, f, z, lh, [self.farbe], 410), sanft(t / .3))

    z_beispiel = z_erklaerung

    def z_autor(self, ziel, ctx, t):
        w = self.d["name"].split()
        f, z, lh = passend(w, "serif", 112, 50, X1 - X0, 330, 1.12)
        lege(ziel, block((id(self), "n"), w, f, z, lh, [WEISS] * len(w), 390), min(1, t / .15), .8 + .2 * federn(t / .35))
        y = 390 + len(z) * lh + 26
        if self.d["leben"]:
            lege(ziel, block((id(self), "l"), [self.d["leben"]], schrift("fett", 46), [[0]], 60, [self.farbe], y), sanft((t - .35) / .3))
        n = len(w)
        self.untertitel(ziel, t, von=n)

    # -- das ganze Zitat, das gesprochene Wort leuchtet
    def z_zitat(self, ziel, ctx, t):
        voll = self.woerter
        da = lambda s, l: 1 if self.erster else sanft((t - s) / l)
        w = ["„" + voll[0]] + voll[1:] if len(voll) > 1 else ["„" + voll[0]]
        w[-1] += "“"
        f, z, lh = passend(w, "serif", 92, 38, X1 - X0, 740, 1.3)
        a = self.aktiv(t)
        farben = [self.farbe if i == a and t < self.zeiten[a] + 1 else WEISS if self.erster or i <= a else (150, 150, 160) for i in range(len(w))]
        lege(ziel, block((id(self), a if self.farbe in farben else -1), w, f, z, lh, farben, 410), da(0, .25))
        y = 410 + len(z) * lh + 34
        if self.d.get("autor"):
            q = f"— {self.d['autor']}".split()
            g, zz, l2 = passend(q, "fett", 48, 34, X1 - X0, 130, 1.2)
            lege(ziel, block((id(self), "a"), q, g, zz, l2, [self.farbe] * len(q), y), da(self.dauer * .55, .4))
            y += len(zz) * l2 + 6
            if self.d.get("quelle"):
                q = self.d["quelle"].split()
                g, zz, l2 = passend(q, "kursiv", 38, 28, X1 - X0, 100, 1.2)
                lege(ziel, block((id(self), "q"), q, g, zz, l2, [(214, 210, 204)] * len(q), y), da(self.dauer * .55, .4))

    def z_wort(self, ziel, ctx, t):
        w = [self.d["wort"]]
        f, z, lh = passend(w, "serif", 150, 44, X1 - X0, 240, 1.2)
        lege(ziel, block((id(self), "w"), w, f, z, lh, [self.farbe], 410), 1 if self.erster else min(1, t / .12), 1 if self.erster else .75 + .25 * federn(t / .4))
        y = 410 + lh + 16
        for i, (q, art, gr, c) in enumerate(((self.d.get("laut"), "sans", 44, WEISS), (self.d.get("wortart"), "kursiv", 42, (220, 214, 206)))):
            if q:
                lege(ziel, block((id(self), "x", i), [q], schrift(art, gr), [[0]], 60, [c], y + 64 * i), 1 if self.erster else sanft((t - .3 - .15 * i) / .3))
        if len(self.woerter) > 1:
            self.untertitel(ziel, t, von=len(self.d["wort"].split()))

    def zaehler(self, ziel, ctx, t, y):
        """Ring, der während der Denkpause abläuft"""
        p = self.ende - self.dauer
        u = (t - self.dauer) / max(.1, p - .15)
        if p < 1.2 or not 0 <= u < 1:
            return
        sz.col(ctx, (10, 10, 18), .6)
        sz.kreis(ctx, MITTE, y, 66)
        sz.col(ctx, self.farbe)
        ctx.set_line_width(11)
        ctx.arc(MITTE, y, 54, -math.pi / 2, -math.pi / 2 + sz.TAU * (1 - u))
        ctx.stroke()
        ctx.get_target().flush()
        n = str(max(1, math.ceil((1 - u) * p)))
        lege(ziel, block(("zahl", n, y), [n], schrift("fett", 60), [[0]], 74, [WEISS], y - 42), 1, 1 + .18 * (1 - ((1 - u) * p) % 1) ** 4)

    def z_wahl(self, ziel, ctx, t):
        """Drei Antworten, dann Denkpause mit Countdown, dann leuchtet die richtige auf"""
        wahl, pos, geloest = self.d["wahl"], 0 if self.d.get("stumm") else len(self.d["frage"].split()), t > self.ende - 1.0
        w = self.d["frage"].split()
        f, z, lh = passend(w, "serif", 68, 40, X1 - X0, 90, 1.2)
        lege(ziel, block((id(self), "f"), w, f, z, lh, [WEISS] * len(w), 390), sanft(t / .2))
        start = []
        for w in wahl:
            start.append(self.zeiten[min(pos, len(self.zeiten) - 1)])
            pos += len(w.split()) + (1 if len(start) == 2 else 0)
        for i, w in enumerate(wahl):
            u = (t - start[i] + .08) / .3
            if u <= 0:
                continue
            y, r = 520 + 158 * i, i == self.d["richtig"]
            dx = (1 - sanft(u)) * -60
            f = GRUEN if geloest and r else (16, 18, 34)
            pille(ctx, X0 + dx, y, X1 - X0, 126, f, (.92 if r or not geloest else .45) * sanft(u), self.farbe if not geloest else None)
            ctx.get_target().flush()
            q = w.split()
            g, z, lh = passend(q, "fett", 54, 30, X1 - X0 - 190, 108, 1.1)
            c = (12, 30, 18) if geloest and r else WEISS
            a = (1 if r or not geloest else .4) * sanft(u)
            text = block((id(self), i, geloest), q, g, z, lh, [c] * len(q), y + 58, MITTE + 40, "mitte") if not (geloest and r) else self.klar(i, q, g, z, lh, c, y + 58)
            lege(ziel, text, a)
            b = "✓" if False else "ABC"[i]
            sz.col(ctx, self.farbe if not (geloest and r) else (12, 60, 30), a)
            sz.kreis(ctx, X0 + 64 + dx, y + 63, 38)
            ctx.get_target().flush()
            lege(ziel, self.klar((i, "abc", geloest and r), [b], schrift("fett", 44), [[0]], 54, (14, 14, 24) if not (geloest and r) else WEISS, y + 60, X0 + 64), a)
        if not geloest:
            self.zaehler(ziel, ctx, t, 520 + 158 * 3 + 80)

    def klar(self, k, w, f, z, lh, c, y, mitte=MITTE + 40):
        """Text ohne Schatten (auf hellen Flächen)"""
        s = (id(self), "klar", k)
        if s not in _bild:
            b, h = int(max(f.getlength(" ".join(w[i] for i in q)) for q in z)) + 8, int(len(z) * lh) + 24
            im = Image.new("RGBA", (b, h), c + (0,))
            d = ImageDraw.Draw(im)
            for i, q in enumerate(z):
                d.text((b / 2, i * lh + lh / 2 + 4), " ".join(w[j] for j in q), font=f, fill=c + (255,), anchor="mm")
            _bild[s] = (premult(im), int(mitte - b / 2), int(y - len(z) * lh / 2))
        return _bild[s]


# ---------------------------------------------------------------- Ton

def rauschen(n, tief, hoch, rng):
    f = np.fft.rfftfreq(n, 1 / SR)
    k = (f > tief) * 1.0 / (1 + (f / hoch) ** 4)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * k, n)
    return x / (np.abs(x).max() + 1e-9)


def umgebung(art, n, rng):
    t = np.arange(n) / SR
    if art == "wind":
        return rauschen(n, 90, 480, rng) * (.55 + .45 * np.sin(t * .9 + rng.uniform(0, 6))) * .5
    if art == "wellen":
        return rauschen(n, 120, 1300, rng) * (.25 + .75 * np.sin(t * .75 + rng.uniform(0, 6)) ** 2) * .5
    if art == "feuer":
        x = rauschen(n, 60, 380, rng) * .3
        for p in rng.integers(0, max(1, n - 900), max(1, int(n / SR * 9))):
            x[p:p + 700] += rng.uniform(.1, .7) * rng.standard_normal(len(x[p:p + 700])) * np.exp(-np.arange(len(x[p:p + 700])) / 90)
        return x * .6
    if art == "grillen":
        return np.sin(math.tau * 4300 * t) * (np.sin(math.tau * 21 * t) > .1) * (np.sin(math.tau * .8 * t) > .2) * .035 + rauschen(n, 90, 300, rng) * .16
    return np.zeros(n)


def geraeusche(pfad, abschnitte, total, rng):
    n = int(total * SR) + SR
    x = np.zeros(n)

    def rein(y, s, g=1.0):
        i = max(0, int(s * SR))
        y = y[:n - i]
        x[i:i + len(y)] += y * g
    for a, b in zip(abschnitte, abschnitte[1:] + [None]):
        e = b.start if b else total
        m = int((e - a.start + .5) * SR)
        r = np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1]) / (.4 * SR))
        rein(umgebung(KLANG[a.szenenname], m, rng) * r, a.start, .5)
        if a.start > 0:                                # weiches Rauschen auf dem Schnitt
            q = np.arange(int(.55 * SR)) / SR
            rein(rauschen(len(q), 300, 2600, rng) * np.sin(math.pi * q / .55) ** 3, a.start - .32, .3)
        t = np.arange(int(1.6 * SR)) / SR
        if a.d["art"] in ("autor", "wort", "haken") or a is abschnitte[0]:      # tiefer Schlag
            rein(np.sin(math.tau * (52 * t + 9 * (1 - np.exp(-t * 14)))) * np.exp(-t * 4.5), a.start, .55)
        pause = a.ende - a.dauer
        if pause > 1.2:
            q = np.arange(int(.06 * SR)) / SR
            for k in range(int(pause * 2)):
                rein(np.sin(math.tau * (1500 if k % 2 else 1150) * q) * np.exp(-q * 90), a.start + a.dauer + k * .5, .22)
        if a.d["art"] == "wahl":                       # Auflösung
            for k, f in enumerate((659.3, 880, 1318.5)):
                rein(np.sin(math.tau * f * t) * np.exp(-t * 4), a.start + a.ende - 1.0 + .07 * k, .16)
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 30000).astype("<i2").tobytes())


# ---------------------------------------------------------------- Ablauf

def szenen_waehlen(teile, rng, stichwort):
    """Zu jedem Abschnitt ein Schauplatz, passend zu den Wörtern und im selben Film nie doppelt"""
    benutzt, namen = set(), []
    for d in teile:
        text = d["text"].lower() + " " + (stichwort if d["art"] in ("zitat", "wort") else "")
        punkte = {n: sum(2 for w in ws.replace("\u00ad", "").split() if any(x.startswith(w) or (len(w) > 4 and w in x) for x in tx.re.findall(r"[a-zäöüß]+", text))) for n, ws in STICHWORTE}
        if d["art"] == "autor":
            punkte["stube"] += 2
            punkte["buehne"] += 3 if tx.re.search(r"dramat|schausp|komiker", d.get("beruf", "").lower()) else 0
        frei = [n for n in sz.SZENEN if n not in benutzt]
        n = max(frei, key=lambda n: (min(punkte.get(n, 0), 4) + rng.random() * 1.8))
        benutzt.add(n)
        namen.append(n)
    return namen


def drehe(teile, day, name, ziel, sprich, make_music, titel=""):
    """teile: Abschnitte aus texte.py; sprich(clips) -> {name: (Pfad, Dauer, Wortgrenzen)}; make_music(Pfad, Sekunden, rng)"""
    import make_video as mv
    rng = random.Random(f"kurzfilm-{name}-{day}")
    aus = Path(ziel).parent
    aus.mkdir(exist_ok=True)
    clips = {f"k{i}": d.get("sprech") or d["text"] for i, d in enumerate(teile)}
    clips = {k: tx.re.sub(r"(\d)\s*[–-]\s*(\d)", r"\1 bis \2", v) for k, v in clips.items()}
    ton = sprich(clips)
    farbe = rng.choice([(255, 206, 92), (120, 220, 232), (255, 160, 128), (190, 226, 120), (255, 178, 214)])
    namen = szenen_waehlen(teile, rng, titel)
    abschnitte, t = [], .12
    for i, d in enumerate(teile):
        pfad, dauer, grenzen = ton[f"k{i}"]
        gesprochen = clips[f"k{i}"].split()
        w = d["text"].split()
        z = mv.word_times(w if len(gesprochen) != len(w) else gesprochen, grenzen, dauer)
        a = Abschnitt(d, t, dauer, dauer + d.get("pause", .32), z, None, farbe)
        if d["art"] == "wahl":
            a.ende += 1.0
        a.szenenname, a.pfad = namen[i], pfad
        abschnitte.append(a)
        t += a.ende
    total = t + .7
    print(f"Kurzfilm {name}: {total:.1f} s, Szenen {namen}", flush=True)

    musik, ger, audio = aus / f"{name}-musik.wav", aus / f"{name}-ger.wav", aus / f"{name}-ton.m4a"
    make_music(musik, total * 1.1 + 1, rng)
    geraeusche(ger, abschnitte, total, np.random.default_rng(rng.randrange(1 << 30)))
    ein, fil = [], []
    for i, a in enumerate(abschnitte):
        ein += ["-i", str(a.pfad)]
        fil.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(a.start * 1000)}:all=1[v{i}]")
    n = len(abschnitte)
    tempo = rng.choice([.92, .96, 1.0, 1.04, 1.09])            # Musik jeden Tag etwas anders gestimmt
    ein += ["-i", str(musik), "-i", str(ger)]
    fil += [f"{''.join(f'[v{i}]' for i in range(n))}amix=inputs={n}:normalize=0,apad,asplit=2[voice][key]",
            f"[{n}:a]asetrate={int(44100 * tempo)},aresample=44100,aformat=channel_layouts=stereo,volume=0.3[mus]",
            "[mus][key]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=400[duck]",
            f"[{n + 1}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.55[ger]",
            "[voice][duck][ger]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[aout]"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ein, "-filter_complex", ";".join(fil), "-map", "[aout]", "-t", f"{total:.2f}",
                    "-c:a", "aac", "-b:a", "192k", str(audio)], check=True)

    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio),
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "3600k", "-bufsize", "7200k", "-profile:v", "high",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(ziel)], stdin=subprocess.PIPE)
    puffer = [np.zeros((H, W, 4), np.uint8) for _ in range(2)]
    flaechen = [cairo.ImageSurface.create_for_data(memoryview(p.reshape(-1)), cairo.FORMAT_RGB24, W, H, W * 4) for p in puffer]
    ctxe = [cairo.Context(f) for f in flaechen]
    korn = [cv2.merge([np.random.default_rng(k).integers(0, 3, (H, W), np.uint8)] * 4) for k in range(3)]
    schnitt = rng.choice(["blende", "wisch", "zoom"])
    alt = None

    def male(k, a, t, dauer):
        lang = a.d["art"] in ("zitat", "wahl")
        szene_malen(puffer[k], ctxe[k], a.szene, t, dauer)
        nachbelichten(puffer[k], (.34 if lang else .1) * (sanft(t / .4) if a is not abschnitte[0] else 1))
        flaechen[k].mark_dirty()
        a.zeichne(puffer[k], ctxe[k], t)
        flaechen[k].flush()
        return puffer[k]
    B = .3                                                     # Dauer des Übergangs
    j = 0
    for fi in range(int(total * FPS)):
        tt = fi / FPS
        while j + 1 < n and tt >= abschnitte[j + 1].start:
            j += 1
            alt = abschnitte[j - 1]
        a = abschnitte[j]
        for q in abschnitte[j:j + 1]:
            if q.szene is None:
                q.szene = sz.baue(q.szenenname, random.Random(rng.random()))
        lauf = lambda q: (q.ende if q is not abschnitte[-1] else total - q.start) + B
        t = tt - a.start + (0 if j else .0)
        bild = male(0, a, max(0, t), lauf(a))
        if alt is not None and t < B:
            v, u = male(1, alt, tt - alt.start, lauf(alt)), sanft(t / B)
            if schnitt == "blende":
                bild = cv2.addWeighted(bild, u, v, 1 - u, 0)
            elif schnitt == "wisch":
                x = int(W * u)
                bild = np.concatenate([v[:, x:], bild[:, :x]], 1)
            else:
                g = 1 + .35 * u
                v = cv2.warpAffine(v, np.float32([[g, 0, 540 - 540 * g], [0, g, 960 - 960 * g]]), (W, H))
                bild = cv2.addWeighted(bild, u, v, 1 - u, 0)
        elif alt is not None:
            alt.szene, alt = None, None
        bild = np.ascontiguousarray(bild)
        schriftzug(bild, "Zitat des Tages" if name == "zitat" else "Wort des Tages", farbe)
        enc.stdin.write(cv2.add(bild, korn[fi % 3]).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError("ffmpeg ist fehlgeschlagen")
    for p in (musik, ger, audio):
        p.unlink(missing_ok=True)
    return Path(ziel), abschnitte


def schriftzug(ziel, text, farbe):
    """„Zitat des Tages“ / „Wort des Tages“ steht das ganze Video über da, ohne Logo (Wunsch des Nutzers vom 25.12.2026).
    Lage: unter der Suchleiste von TikTok (endet bei y 280), links von den Knöpfen, über allem anderen Text."""
    lege(ziel, block(("schriftzug", text), [text], schrift("serif", 46), [[0]], 62, [WEISS], 294))
    cv2.rectangle(ziel, (MITTE - 42, 362), (MITTE + 42, 366), (farbe[2], farbe[1], farbe[0], 255), -1)


def uebersicht(video, ziel, n=12):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(video)]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf", f"fps={n / d:.5f}:start_time=0,scale=360:-1,tile=6x{n // 6}", "-frames:v", "1", "-q:v", "3", str(ziel)], check=True)


def autoren_laden():
    import requests
    import make_video as mv
    r = requests.get(f"{mv.sb_url()}/rest/v1/authors", params={"select": "name,life,bio,facts,profession"}, headers=mv.sb_headers(), timeout=30)
    r.raise_for_status()
    return r.json()


def zitat(quote, day, art=None):
    import make_video as mv
    art, teile = tx.zitat(quote, autoren_laden(), day, art)
    v, a = drehe(teile, day, "zitat", mv.OUT / f"{day}-tiktok.mp4", lambda c: mv.speak(c, day), mv.make_music, quote["text"].lower())
    global VORSCHAU_MS
    VORSCHAU_MS = int((a[0].start + a[0].dauer) * 1000)
    return v, tx.beschreibung_zitat(quote, art, day)


def wort(w, weitere, day, art=None):
    import make_video as mv
    import musik      # eigene Musik statt der ElevenLabs-Datei
    art, teile = tx.wort(w, weitere, day, art)
    v, a = drehe(teile, day, "wort", mv.OUT / f"{day}-wort-tiktok.mp4", lambda c: mv.speak(c, day), musik.make_music, (w["wort"] + " " + w["definition"]).lower())
    global VORSCHAU_MS
    VORSCHAU_MS = int((a[0].start + a[0].dauer) * 1000)
    return v, tx.beschreibung_wort(w, art, day)


def probe():
    """Probelauf: je ein Zitat- und Wort-Film mit echter Stimme, nichts wird veröffentlicht"""
    import make_video as mv
    from wort_posten import wort_laden
    heute = dt.datetime.now(mv.BERLIN).date()
    tage = [dt.date.fromisoformat(x) for x in os.environ.get("TAGE", "").split()] or [heute, heute - dt.timedelta(days=1)]      # künftige Wörter sind öffentlich noch nicht lesbar
    for day in tage:
        q = mv.fetch_quote(day)
        for name, f in (("zitat", lambda: zitat(q, day)), ("wort", lambda: wort(*wort_laden(day), day))):
            v, text = f()
            uebersicht(v, mv.OUT / f"{day}-{name}.jpg")
            print(f"{v.name}: {v.stat().st_size / 1e6:.1f} MB\n{text}\n", flush=True)


if __name__ == "__main__":
    probe()
