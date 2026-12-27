"""Figuren und Requisiten im Tintenbuch-Stil, übernommen aus tintenbuch/stevenson-geburtstag/szenen.py (dort gezeichnet und abgenommen).
Eigene Kopie, damit Änderungen an der Tintenbuch-Reihe die täglichen Wort-Filme nicht berühren."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tintenbuch"))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
HE = dict(h=(244, 206, 176), s=(190, 126, 106), t=(62, 36, 48), l=(188, 80, 80), b=(48, 30, 30))      # Byron, blass
HR = dict(h=(240, 192, 152), s=(180, 114, 88), t=(62, 36, 42), l=(188, 88, 78), b=(92, 56, 38))      # andere
HG = dict(h=(232, 184, 156), s=(170, 108, 94), t=(60, 32, 40), l=(168, 80, 76), b=(206, 202, 194))      # Gelehrte
FL, FL2 = (28, 84, 66), (12, 38, 36)      # Flaschengrün
ROSE, ROSE2 = (206, 112, 116), (104, 40, 58)
HONIG, HONIG2 = (232, 178, 96), (134, 80, 46)
STEINH, STEINH2 = (216, 190, 146), (138, 108, 86)
MARM, MARM2 = (234, 230, 218), (150, 152, 160)
BAER, BAER2, BAERM = (138, 82, 46), (66, 36, 26), (206, 156, 104)
FELL, FELLW = (38, 34, 42), (240, 234, 220)
ROT, TINTE, PAPIER, PAPIER2 = (190, 44, 48), (34, 28, 36), (244, 232, 204), (188, 164, 130)
BRETT, BRETT2 = (146, 92, 56), (80, 46, 34)
KUTTE = (34, 78, 64)
OCKER, BLAUG = (222, 164, 78), (54, 104, 132)
FB = lambda g: schrift("GARABD.TTF", g)
FK = lambda g: schrift("GARAIT.TTF", g)
gruen = lambda h=1.0, s=3: grund(mal((52, 122, 96), h), mal((26, 48, 54), h), s, .42)
rose = lambda h=1.0, s=5: grund(mal((214, 128, 122), h), mal((92, 42, 62), h), s, .42)
honig = lambda h=1.0, s=7: grund(mal((236, 190, 118), h), mal((142, 84, 62), h), s, .36)
nacht = lambda h=1.0, s=9: grund(mal((46, 66, 100), h), mal((38, 36, 58), h), s, .45)
himmel = lambda h=1.0, s=11: grund(mal((150, 190, 188), h), mal((244, 206, 160), h), s, .28)
licht = lambda x, y, r, c=(255, 224, 160), k=.45: E(.1, True).schein(x, y, r, c, k)
def ft(e, f, x, y, t, g, col=TINTE, extra=0, fo=FB): a = f([(0, 0), (1, 0)]); w = math.degrees(math.atan2(a[1][1] - a[0][1], a[1][0] - a[0][0])); X, Y = f([(x, y)])[0]; e.text((X, Y), t, fo(int(g * f.s)), col, dreh=-w + extra)
def kopf(e, f, C=HE, seite=1, augen="offen", mund="ernst", blickx=0, br=1.0, alt=False, adern=False):
    """Gesicht von vorn, Mitte (0, 0)"""
    s = f.s; b = lambda q: [(x * br, y) for x, y in q]
    for v in (-1, 1): e.f(f([(v * 108 * br, -30), (v * 134 * br, -36), (v * 138 * br, 10), (v * 122 * br, 50), (v * 104 * br, 40)]), C["h"] if v != seite else C["t"])
    p = e.f(f(b(sp([(0, -165), (78, -152), (112, -90), (118, -10), (106, 74), (76, 148), (34, 194), (0, 202)]))), C["h"])
    e.in_(p, f(b([(seite * 40, -220), (seite * 46, -60), (seite * 28, 24), (seite * 48, 90), (seite * 20, 240), (seite * 280, 240), (seite * 280, -220)])), C["s"])
    e.in_(p, f(b([(seite * 92, -220), (seite * 98, -20), (seite * 80, 80), (seite * 52, 240), (seite * 280, 240), (seite * 280, -220)])), C["t"])
    e.rillen(p, .15, 16 * s, 4 * s, C["t"], 1.0 if seite > 0 else 0, .72, 8)
    for v in (-1, 1):
        a = v * 50 * br
        if augen == "zu": e.s(f([(a - 32, -16), (a, 2), (a + 32, -16)]), 10 * s, SCHWARZ); e.s(f([(a - 32, -64), (a, -80), (a + 34, -62)]), 10 * s, C["b"]); continue
        g = {"offen": 1.0, "eng": .52, "gross": 1.5}[augen]; w = 1.18 if augen == "gross" else 1
        el = lambda r1, r2: f([(a + r1 * w * math.cos(q), -14 + r2 * g * math.sin(q)) for q in np.linspace(0, 6.28, 19)[:-1]])
        e.f(el(36, 25), SCHWARZ); e.f(el(30, 19), (246, 240, 228))
        if augen == "gross": [e.s(f([(a + math.cos(q) * 34, -14 + math.sin(q) * 26), (a + math.cos(q + .2) * 24, -14 + math.sin(q + .2) * 18), (a + math.cos(q) * 16, -14 + math.sin(q) * 12)]), 3.5 * s, (200, 40, 36)) for q in (.3, 1.2, 2.2, 3.0, 4.1, 5.3)]
        e.f(f(kreis(a + blickx, -14, 12, 13 * min(1, g * 1.25))), SCHWARZ); e.f(f(kreis(a + blickx - 4, -18, 3.4)), (255, 255, 250))
        h = 14 if augen == "eng" else (-16 if augen == "gross" else 0); e.s(f([(v * 16 * br, -56 + h), (a, -76 + h * .5), (v * 100 * br, -56 - h * .2)]), 13 * s, C["b"]); e.s(f([(a - 26, 24), (a, 30), (a + 26, 22)]), 5 * s, C["s"])
    e.s(f([(seite * 4, -20), (seite * 12, 26), (seite * 20, 50)]), 9 * s, C["t"]); e.f(f([(-30, 58), (-14, 46), (0, 52), (14, 46), (30, 58), (16, 70), (0, 66), (-16, 70)]), C["t"])
    if mund == "lach":
        q = e.f(f(b([(-58, 96), (-30, 104), (0, 106), (30, 104), (58, 96), (44, 134), (0, 152), (-44, 134)])), (40, 10, 16)); e.in_(q, f(b([(-56, 90), (56, 90), (48, 118), (0, 126), (-48, 118)])), (246, 240, 226)); e.s(f(b([(-64, 92), (-30, 100), (0, 102), (30, 100), (64, 92)])), 10 * s, C["l"]); e.s(f(b([(-46, 138), (0, 160), (46, 138)])), 12 * s, C["l"])
        for v in (-1, 1): e.s(f(b([(v * 42, 58), (v * 74, 82), (v * 74, 118)])), 7 * s, C["s"] if v != seite else C["t"])
    elif mund == "auf": e.f(f(b(kreis(0, 126, 34, 28))), C["l"]); e.f(f(b(kreis(0, 126, 22, 18))), (36, 8, 14))
    elif mund == "froh": e.s(f(b([(-52, 104), (-26, 122), (0, 127), (26, 122), (52, 104)])), 15 * s, C["l"]); e.s(f(b([(-58, 101), (-26, 120), (0, 124), (26, 120), (58, 101)])), 6 * s, SCHWARZ)
    elif mund == "schmerz": e.f(f(b([(-46, 128), (0, 104), (46, 128), (40, 142), (0, 134), (-40, 142)])), (246, 240, 226)); e.s(f(b([(-50, 134), (0, 102), (50, 134)])), 9 * s, C["l"]); e.s(f(b([(-46, 144), (0, 138), (46, 144)])), 9 * s, C["l"]); [e.s(f([(x, 110), (x, 138)]), 3 * s, SCHWARZ, False, False) for x in (-24, -8, 8, 24)]
    else: e.f(f(b([(-42, 122), (-14, 108), (0, 113), (14, 108), (42, 122), (16, 142), (-16, 142)])), C["l"]); e.s(f(b([(-46, 123), (0, 123), (46, 123)])), 6 * s, SCHWARZ)
    if alt: [e.s(f([(-46, y), (0, y - 6), (46, y)]), 5 * s, C["s"]) for y in (-112, -96)]
    if adern:
        for v in (-1, 1): e.s(f([(v * 74, -150), (v * 92, -118), (v * 80, -96), (v * 104, -70)]), 10 * s, C["t"]); e.s(f([(v * 90, -118), (v * 108, -122)]), 7 * s, C["t"])
        e.s(f([(8, -150), (-6, -126), (8, -104), (0, -82)]), 9 * s, C["t"])
def arm(e, pts, w, col, seite=1): e.s(pts, w + 10, SCHWARZ, True, False); e.s(pts, w, col, True, False); e.s([(x, y + w * .28) for x, y in pts], w * .34, mal(col, .45), True, False)
def finger(e, pts, w, h): e.s(pts, w + 9, SCHWARZ, True, False); e.s(pts, w, h, True, False); p = pts[-1]; e.f(kreis(p[0], p[1], w * .5), h)
def faust(e, f, C=HE, aermel=KUTTE, v=1, lang=700):
    """Geballte Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-66, 90), (66, 90), (120, lang), (-120, lang)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (170, lang + 20), (20, lang + 20)]), mal(aermel, .5), False); e.s(m([(-70, 104), (70, 104)]), 26 * s, (236, 228, 210), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), C["h"]); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), C["s"])
    for y in (-46, -10, 26, 58): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), C["h"]); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, C["t"])
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, C["t"]); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, C["h"])
def blase(e, x, y, t, g, col=PAPIER, spitze=(0, 150), b=None):
    f = FB(g); b = b or f.getlength(t) / 2 + 54; h = g * .95; e.f([(x - 34, y + h * .6), (x + spitze[0], y + spitze[1]), (x + 34, y + h * .6)], SCHWARZ, False); e.f(kreis(x, y, b + 7, h + 7, 30), SCHWARZ); e.f(kreis(x, y, b, h, 30), col); e.f([(x - 25, y + h * .6), (x + spitze[0] * .94, y + spitze[1] * .92), (x + 25, y + h * .6)], col, False); e.text((x, y - 4), t, f, TINTE)
def gewand(e, f, farbe=KUTTE, seite=1, kragen=PAPIER, lang=1400):
    s = f.s; p = e.f(f([(-64, 176), (-150, 222), (-290, 286), (-366, 450), (-396, lang), (396, lang), (366, 450), (290, 286), (150, 222), (64, 176)]), farbe)
    e.in_(p, f([(seite * 90, 100), (seite * 124, 420), (seite * 80, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .56)); e.in_(p, f([(seite * 244, 100), (seite * 248, 480), (seite * 214, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .24)); e.rillen(p, .2, 30 * s, 9 * s, mal(farbe, .3), 1 if seite > 0 else 0, .5)
    for x in (-210, -90, 60): e.s(f([(x, 420), (x + 12, 700), (x - 8, 1000)]), 14 * s, mal(farbe, .5))
    e.f(f([(-88, 190), (0, 262), (88, 190), (112, 236), (0, 330), (-112, 236)]), kragen); e.s(f([(0, 330), (0, 470)]), 9 * s, mal(farbe, .3)); [e.s(f([(-20, y), (20, y + 16)]), 7 * s, kragen, False) for y in (350, 392, 434)]
def hals(e, f, C): e.f(f([(-58, 110), (58, 110), (72, 250), (-72, 250)]), C["s"], False)
def locken(e, f, col, seed=1, r=36, seite=1, lang=0):
    """Lockiges Haar um den Kopf; lang: Zahl der Locken unterhalb des Ohrs"""
    q = np.random.default_rng(seed)
    P = [(132 * math.cos(a), -52 + 146 * math.sin(a)) for a in np.linspace(math.pi * 1.0, math.pi * 2.0, 13)] + [(v * (134 - i * 2), 4 + i * 44) for v in (-1, 1) for i in range(lang)] + [(x, -164 + abs(x) * .16) for x in (-80, -40, 0, 40, 80)]
    for x, y in P: e.f(f(kreis(x, y, r * q.uniform(.9, 1.2))), mal(col, .55) if x * seite > 60 else col)
    for x, y in P: e.s(f([(x - r * .5, y + r * .1), (x, y - r * .45), (x + r * .5, y + r * .1)]), 6 * f.s, mal(col, 1.7) if x * seite <= 60 else mal(col, .95))
def boegen(e, x0, y0, b, h, n=9, col=TINTE, seed=1, w=6):
    """Schreibzeilen"""
    r = np.random.default_rng(seed); [e.s([(x0 + i * 22, y0 + k * h + r.uniform(-6, 6) * (i % 2)) for i in range(int(b * r.uniform(.75, 1) / 22))], w, col, True, False) for k in range(n)]
def wolke(e, x, y, s, col): [e.f(kreis(x + a * s, y + b * s, r * s), mal(col, k)) for a, b, r, k in ((-120, 20, 90, .9), (-30, -30, 120, 1), (90, -10, 104, .95), (170, 30, 70, .85), (30, 50, 100, .82))]


# ── Menschen ──
def rock(e, f, farbe=KUTTE, seite=1, lang=1400):
    """Gehrock mit breitem Revers und offenem weißem Hemdkragen"""
    gewand(e, f, farbe, seite, FELLW, lang); s = f.s; e.f(f([(-70, 200), (70, 200), (40, 520), (0, 620), (-40, 520)]), FELLW, False); e.f(f([(-52, 150), (52, 150), (34, 330), (0, 380), (-34, 330)]), HE["s"], False)
    for v in (-1, 1):
        e.f(f([(v * 58, 160), (v * 150, 196), (v * 120, 330), (v * 22, 392)]), FELLW if v != seite else mal(FELLW, .74), False); e.s(f([(v * 150, 200), (v * 120, 330), (v * 22, 392)]), 6 * s, mal(farbe, .3), False)
        e.f(f([(v * 150, 210), (v * 236, 300), (v * 170, 420), (v * 196, 452), (v * 40, 700), (v * 24, 560), (v * 110, 380)]), mal(farbe, 1.35 if v != seite else .7), False)
def mann(e, f, seite=1, augen="offen", mund="ernst", blickx=0, farbe=ROSE2, haar=(110, 70, 44), C=HR, art="kurz", koerper=True, br=1.0):
    s = f.s
    if art == "frau": p = e.f(f([(-110, -100), (-164, 30), (-186, 230), (-150, 360), (150, 360), (186, 230), (164, 30), (110, -100)]), haar); e.rillen(p, 1.5, 24 * s, 7 * s, mal(haar, .5), 0, .8, 3)
    if koerper: hals(e, f, C); (rock if art in ("shelley", "hobhouse") else gewand)(e, f, farbe, seite)
    if art == "shelley": locken(e, f, haar, 7, 44, seite, 2)
    kopf(e, f, C, seite, augen, mund, blickx, br, alt=art == "alt")
    if art == "alt":
        for v in (-1, 1): e.f(f([(v * 116, -110), (v * 104, -50), (v * 104, 60), (v * 134, 110), (v * 170, 90), (v * 176, 0), (v * 156, -90)]), haar); [e.s(f([(v * 112, y), (v * 142, y + 12), (v * 166, y)]), 7 * s, mal(haar, .6)) for y in (-50, -10, 30, 70)]
        p = e.f(f([(-120, -70), (-124, -140), (-60, -196), (0, -204), (60, -196), (124, -140), (120, -70), (60, -120), (-60, -120)]), haar)
    else:
        p = e.f(f([(-118, -20), (-144, -110), (-96, -194), (0, -216), (96, -194), (144, -110), (118, -20), (98, -96), (36, -132), (-10, -112), (-60, -130), (-98, -90)]), haar); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), mal(haar, .55), False); e.rillen(p, 1.2, 24 * s, 6 * s, mal(haar, 1.6), 0, .5, 5)
def brille(e, f, dx=50, y=-14, r=42, col=TINTE):
    for v in (-1, 1): e.s(f(kreis(v * dx, y, r) + [(v * dx + r, y)]), 9 * f.s, col, True, False)
    e.s(f([(-dx + r, y - 6), (0, y - 14), (dx - r, y - 6)]), 8 * f.s, col)
def figur(e, x, y, s=1.0, farbe=KUTTE, haar=(62, 40, 36), flip=False, zyl=False, schritt=1.0):
    """Ganze Figur von der Seite, Füße (0, 0), Höhe etwa 900"""
    f = form(x, y, s, flip); d = mal(farbe, .5)
    for a, c in (([(-10, -420), (60 * schritt, -210), (90 * schritt, -10)], .7), ([(-20, -420), (-20, -210), (-90 * schritt, -14)], 1.0)): e.s(f(a), 84 * s, mal((196, 176, 140), c), True, False); q = f(a[-1:])[0]; e.f(form(q[0], q[1], s, flip)([(-40, -90), (36, -90), (44, -20), (100, 0), (100, 18), (-44, 18)]), mal((52, 36, 36), c + .1))
    p = e.f(f([(-70, -720), (-110, -560), (-90, -420), (-170, -160), (-90, -140), (0, -380), (90, -390), (100, -560), (70, -700), (0, -760)]), farbe); e.in_(p, f([(-10, -800), (10, -560), (20, -100), (200, -100), (200, -800)]), d); e.s(f([(0, -690), (60, -560), (170, -500)]), 58 * s, mal(farbe, 1.25), True, False); e.f(f(kreis(182, -498, 32)), HE["h"])
    e.f(f([(-30, -740), (40, -740), (36, -800), (-26, -800)]), HE["s"], False); e.f(f([(-60, -870), (0, -910), (60, -890), (76, -850), (92, -826), (74, -816), (64, -776), (10, -764), (-50, -790)]), HE["h"]); [e.f(f(kreis(a, b, 36)), haar) for a, b in ((-56, -820), (-66, -868), (-34, -910), (14, -922), (50, -900))]
    if zyl: e.f(f([(-70, -900), (80, -910), (76, -1050), (-66, -1040)]), TINTE, False); e.f(f([(-110, -896), (120, -906), (120, -886), (-110, -876)]), TINTE, False)

def bogen(x, y, b, h): return [(x - b, y), (x - b, y - h * .5), (x - b * .72, y - h * .8), (x, y - h), (x + b * .72, y - h * .8), (x + b, y - h * .5), (x + b, y)]
def baum(e, x, y, s, col=TINTE, kahl=True, laub=FL):
    e.s([(x, y), (x + 8 * s, y - 220 * s), (x - 10 * s, y - 420 * s)], 58 * s, col, True, False); r = np.random.default_rng(int(x) + 5)
    if kahl:
        for a, h in ((-1.1, 220), (-.5, 320), (.0, 420), (.55, 340), (1.1, 260), (-.8, 390), (.9, 400)):
            p = np.array([x, y - h * s]); q = [p]
            for i in range(5): a += r.uniform(-.25, .25); p = p + 66 * s * np.array([math.sin(a), -math.cos(a)]); q.append(p); e.s([p, p + 60 * s * np.array([math.sin(a + .7), -math.cos(a + .7)])], 9 * s, col, False)
            e.s(q, 24 * s, col)
    else: [e.f(kreis(x + a * s, y + b * s, c * s), mal(laub, k)) for a, b, c, k in ((60, -420, 170, .55), (-110, -440, 160, .85), (0, -560, 190, 1.0), (120, -540, 140, .7), (-60, -640, 130, 1.25), (-150, -520, 90, 1.15))]
def wiese(e, y=940, col=(74, 112, 70), seed=1):
    p = e.f([(-80, y), (300, y - 26), (700, y + 8), (1160, y - 20), (1160, 2000), (-80, 2000)], col); r = np.random.default_rng(seed); [e.s([(x, yy), (x + r.uniform(-8, 8), yy - 26)], 7, mal(col, r.uniform(.6, 1.4)), False) for x, yy in zip(r.uniform(0, W, 90), r.uniform(y + 10, y + 330, 90))]
def blatt(e, f, b=360, h=500, zeilen=0, seed=3): e.f(f([(-b + 16, -h + 20), (b + 16, -h + 20), (b + 16, h + 20), (-b + 16, h + 20)]), (56, 32, 36), False); p = e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.in_(p, f([(b * .7, -h), (b, -h), (b, h), (b * .5, h)]), mal(PAPIER, .9), False)
def schreibhand(e, x, y, aermel=KUTTE, C=HE):
    """Hand mit Feder, Federspitze bei (x, y)"""
    f = form(x, y, 1.0); p = e.f(f([(30, -70), (110, -240), (250, -410), (350, -450), (320, -310), (190, -150), (60, -20)]), (246, 242, 230)); e.in_(p, f([(50, -20), (190, -210), (350, -450), (370, -290), (190, -70)]), (192, 188, 194)); e.s(f([(0, 0), (150, -210), (340, -440)]), 9, (150, 140, 130)); arm(e, f([(560, 420), (330, 190), (170, 30)]), 130, aermel); e.s(f([(210, 74), (150, 10)]), 134, FELLW, False, False); e.f(f([(30, -10), (110, -70), (210, -20), (220, 80), (110, 100)]), C["h"]); [finger(e, f([(130, -10 + i * 34), (30, -20 + i * 30)]), 32, C["h"]) for i in range(3)]
def stern(e, x, y, r, col=(255, 240, 196)): e.f([(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r), (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], col, False)
def mond(e, x, y, r, col=(248, 236, 200)): p = e.f(kreis(x, y, r, n=40), col); [e.in_(p, kreis(x + a * r, y + b * r, c * r), mal(col, .88)) for a, b, c in ((-.3, -.2, .24), (.3, .3, .3), (.2, -.45, .15), (-.35, .45, .16))]

wipp = lambda a=.012, w=2.2, p=0: (lambda t: (0, 0, 1, a * math.sin(t * w + p), 1))
atmen = lambda t: (0, 4 * math.sin(t * 2.2), 1 + .008 * math.sin(t * 2.2), 0, 1)
auf = lambda t0=0, d=.3, von=.2: (lambda t: (0, 0, von + (1 - von) * weich((t - t0) / d), 0, 1 if t >= t0 else 0))


# ── Südsee: Farben und Gründe ──
PAP, PAP2 = (250, 190, 84), (206, 104, 56)      # Papaya
HIB, HIB2 = (218, 56, 66), (112, 24, 46)      # Hibiskus
SEE, SEE2 = (34, 142, 158), (18, 70, 96)      # Lagune
PALM, PALM2 = (60, 136, 84), (24, 72, 62)
SAND = (240, 210, 156)
CREME = (250, 240, 216)
SAMT = (52, 66, 128)      # Stevensons Samtjacke
HS = dict(h=(236, 190, 152), s=(178, 114, 88), t=(66, 38, 44), l=(180, 80, 74), b=(64, 40, 34))
HI = dict(h=(238, 184, 150), s=(182, 112, 90), t=(72, 40, 44), l=(184, 84, 78), b=(150, 146, 142))
HA = dict(h=(250, 206, 172), s=(208, 136, 112), t=(110, 60, 62), l=(206, 84, 84), b=(120, 72, 46))
HO = dict(h=(236, 198, 172), s=(182, 130, 114), t=(92, 56, 60), l=(180, 84, 86), b=(206, 202, 198))
suedsee = lambda h=1.0, s=3: grund(mal((92, 190, 204), h), mal((252, 212, 146), h), s, .24)
tuerk = lambda h=1.0, s=5: grund(mal((44, 154, 166), h), mal((20, 66, 92), h), s, .38)
papaya = lambda h=1.0, s=7: grund(mal((252, 200, 104), h), mal((206, 104, 66), h), s, .34)
hibis = lambda h=1.0, s=9: grund(mal((220, 84, 84), h), mal((96, 26, 54), h), s, .4)
nachtb = lambda h=1.0, s=11: grund(mal((38, 60, 112), h), mal((24, 30, 62), h), s, .45)
abend = lambda h=1.0, s=13: grund(mal((92, 70, 130), h), mal((252, 150, 88), h), s, .3)
FH = lambda t0=.0, d=.35, w=60: (lambda t: (0, w * (1 - weich((t - t0) / d)), 1, 0, weich((t - t0) / (d * .7))))
kasten = lambda e, x0, y0, x1, y1, c: e.f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, False)


# ── Menschen dieser Folge ──
def stevenson(e, f, seite=1, augen="offen", mund="ernst", blickx=0, koerper=True, farbe=SAMT, hemd=False):
    """Schmales Gesicht, Mittelscheitel, langes dunkles Haar, hängender Schnurrbart, Samtjacke"""
    s = f.s; H_ = (74, 46, 38)
    p = e.f(f(sp([(0, -206), (84, -194), (138, -120), (146, -20), (140, 80), (150, 170), (120, 214), (60, 214)])), mal(H_, .62)); e.rillen(p, 1.5, 22 * s, 6 * s, mal(H_, .3), 0, .8, 3)
    if koerper: hals(e, f, HS); rock(e, f, CREME if hemd else farbe, seite)
    kopf(e, f, HS, seite, augen, mund, blickx, .88)
    for v in (-1, 1): e.f(f([(v * 62, 66), (v * 88, 40), (v * 84, 108), (v * 60, 150), (v * 66, 104)]), mal(HS["s"], .95 if v != seite else .6))
    for v in (-1, 1):
        c = H_ if v != seite else mal(H_, .6); q = e.f(f([(v * 0, -200), (v * 64, -204), (v * 128, -150), (v * 146, -40), (v * 138, 60), (v * 146, 150), (v * 118, 190), (v * 104, 110), (v * 108, 20), (v * 98, -56), (v * 62, -116), (v * 4, -150)]), c)
        [e.s(f([(v * (12 + i * 18), -190 + i * 6), (v * (70 + i * 12), -120 + i * 22), (v * (112 + i * 6), 0 + i * 16), (v * (114 + i * 7), 120 + i * 6)]), 5 * s, mal(H_, 1.7) if v != seite else H_) for i in range(4)]
        e.f(f([(0, 74), (v * 26, 68), (v * 60, 84), (v * 84, 128), (v * 82, 158), (v * 62, 134), (v * 32, 108), (0, 104)]), H_ if v != seite else mal(H_, .66)); e.s(f([(v * 6, 88), (v * 40, 90), (v * 76, 136)]), 5 * s, mal(H_, 1.7) if v != seite else H_)
    e.f(f([(-13, 150), (13, 150), (8, 178), (-8, 178)]), H_)
def ide(e, f, seite=1, augen="offen", mund="ernst", blickx=0, farbe=(236, 226, 204), hut_=False, robe=False):
    """Henry Ide: kräftig, graues Haar, dichter Schnurrbart, heller Leinenanzug"""
    s = f.s; H_ = (170, 164, 158); mann(e, f, seite, augen, mund, blickx, (34, 34, 48) if robe else farbe, H_, HI, "kurz", True, 1.06)
    p = e.f(f([(-78, 104), (-50, 78), (0, 70), (50, 78), (78, 104), (54, 120), (0, 106), (-54, 120)]), H_); e.in_(p, f([(seite * 20, 40), (seite * 120, 40), (seite * 120, 150), (seite * 20, 150)]), mal(H_, .62)); e.rillen(p, 1.4, 14 * s, 4 * s, mal(H_, .5), 0, .8, 4)
    if not robe: [e.f(f([(0, 268), (v * 70, 236), (v * 74, 304)]), HIB if v != seite else HIB2, False) for v in (-1, 1)]; e.f(f(kreis(0, 270, 15)), mal(HIB, .8))
    if hut_: e.f(f([(-120, -120), (-104, -250), (0, -268), (104, -250), (120, -120)]), (232, 204, 146)); e.f(f([(-120, -150), (120, -150), (122, -112), (-122, -112)]), SEE2, False); e.f(f([(-214, -110), (0, -140), (214, -110), (190, -76), (0, -96), (-190, -76)]), (244, 220, 166))
def annie(e, f, seite=1, augen="offen", mund="froh", blickx=0, kleid=HIB, schleife=PAP, art="kind", lang=1400, koerper=True):
    """Annie: als Kind zwei Zöpfe mit Schleifen, als junge Frau hochgesteckt, alt mit weißem Dutt"""
    s = f.s; H_ = (166, 98, 52) if art != "alt" else (222, 218, 212); C = HA if art != "alt" else HO
    if art == "kind":
        for v in (-1, 1):
            for i in range(6): e.f(f(kreis(v * (142 + 9 * math.sin(i * 1.2)), 60 + i * 50, 37 - i * 2, 33)), H_ if v != seite else mal(H_, .62)); e.s(f([(v * 116, 50 + i * 50), (v * 142, 74 + i * 50), (v * 168, 50 + i * 50)]), 6 * s, mal(H_, .45))
    else: e.f(f(kreis(0, -238, 74, 58)), H_); e.s(f([(-50, -246), (0, -276), (50, -246)]), 7 * s, mal(H_, .6)); e.s(f([(-40, -226), (0, -250), (44, -226)]), 6 * s, mal(H_, .6))
    if koerper: hals(e, f, C); gewand(e, f, kleid, seite, CREME, lang)
    if art == "kind":
        for v in (-1, 1): e.f(f([(v * 142, 350), (v * 196, 312), (v * 206, 392)]), schleife, False); e.f(f([(v * 142, 350), (v * 88, 312), (v * 78, 392)]), mal(schleife, .74), False); e.f(f(kreis(v * 142, 350, 15)), mal(schleife, .6)); e.f(f([(v * 120, 366), (v * 164, 366), (v * 150, 430), (v * 132, 430)]), H_ if v != seite else mal(H_, .62))
    kopf(e, f, C, seite, augen, mund, blickx, .98 if art == "kind" else .94, alt=art == "alt")
    p = e.f(f([(-122, 10), (-146, -90), (-108, -188), (0, -218), (108, -188), (146, -90), (122, 10), (108, -70), (60, -124), (0, -140), (-60, -124), (-108, -70)]), H_); e.in_(p, f([(seite * 46, -300), (seite * 46, 60), (seite * 220, 60), (seite * 220, -300)]), mal(H_, .6), False); e.rillen(p, 1.3, 22 * s, 6 * s, mal(H_, .5), 0, .6, 5)
    if art == "kind": [e.f(f(kreis(v * 74, 44, 5)), mal(C["s"], .9)) for v in (-1, 1)]; [e.f(f(kreis(v * x, y, 4)), mal(C["s"], .85)) for v in (-1, 1) for x, y in ((60, 36), (84, 30), (46, 46))]
    if art == "alt": brille(e, f, 47, -14, 42, OCKER)
def praesident(e, f, seite=1, augen="offen", mund="ernst", party=True):
    """Präsident Harrison: weißer Vollbart, schwarzer Rock"""
    s = f.s; H_ = (232, 228, 220); mann(e, f, seite, augen, mund, 0, (42, 44, 62), H_, HG, "kurz", True, 1.05)
    p = e.f(f([(-124, 10), (-104, 60), (-66, 78), (0, 72), (66, 78), (104, 60), (124, 10), (128, 130), (90, 230), (30, 300), (-30, 300), (-90, 230), (-128, 130)]), H_); e.in_(p, f([(seite * 40, -20), (seite * 60, 330), (seite * 200, 330), (seite * 200, -20)]), mal(H_, .62)); e.rillen(p, 1.5, 22 * s, 6 * s, mal(H_, .55), .1, .8, 4)
    if mund == "froh": e.s(f([(-44, 112), (0, 132), (44, 112)]), 13 * s, HG["l"])
    else: e.s(f([(-40, 128), (0, 114), (40, 128)]), 13 * s, HG["l"])
    if party: partyhut(e, form(*f([(20, -186)])[0], s, False, .14))
def partyhut(e, f, c=HIB, d=PAP):
    p = e.f(f([(-84, 12), (0, -210), (84, 12), (0, 34)]), c, False); [e.in_(p, f([(-100, y), (100, y - 40), (100, y - 12), (-100, y + 28)]), d, False) for y in (-10, -70, -130)]; e.f(f(kreis(0, -212, 26)), CREME); e.f(f([(20, -240), (110, 40), (10, 40)]), mal(c, .6) + (110,), False)
def traeger(e, x, y, s, col, licht_=None, schritt=1.0):
    """Sargträger im Hüfttuch, Schattenriss von der Seite, Füße (0, 0), Schulter bei y -600"""
    f = form(x, y, s)
    for a in ([(0, -330), (70 * schritt, -170), (96 * schritt, 0)], [(-10, -330), (-30, -170), (-90 * schritt, -4)]): e.s(f(a), 66 * s, col, True, False); q = f(a[-1:])[0]; e.f(form(q[0], q[1], s)([(-34, -26), (30, -20), (76, 0), (76, 12), (-34, 12)]), col)
    e.f(f([(-80, -420), (80, -420), (104, -150), (-100, -150)]), licht_ or col, False); e.f(f([(-76, -400), (-96, -560), (-60, -620), (60, -620), (92, -560), (72, -400)]), col); e.f(f(kreis(20, -690, 56, 64)), col); e.f(f(kreis(10, -716, 60, 48)), mal(col, .7)); e.s(f([(60, -580), (120, -660), (70, -760)]), 46 * s, col, True, False)


# ── Dinge ──
def geschenk(e, f, b=200, h=240, c=HIB, d=PAP, schleife=True):
    """Päckchen, Boden (0, 0)"""
    s = f.s; p = e.f(f([(-b, -h), (b, -h), (b * .96, 0), (-b * .96, 0)]), c, False); e.in_(p, f([(b * .4, -h - 9), (b * 2, -h - 9), (b * 2, 9), (b * .34, 9)]), mal(c, .6), False); e.f(f([(-b * .17, -h), (b * .17, -h), (b * .17, 0), (-b * .17, 0)]), d, False); e.f(f([(b * .05, -h), (b * .17, -h), (b * .17, 0), (b * .05, 0)]), mal(d, .7), False)
    k = h * .22; e.f(f([(-b * 1.1, -h - k), (b * 1.1, -h - k), (b * 1.1, -h + k * .3), (-b * 1.1, -h + k * .3)]), mal(c, 1.12), False); e.f(f([(b * .4, -h - k), (b * 1.1, -h - k), (b * 1.1, -h + k * .3), (b * .4, -h + k * .3)]), mal(c, .7), False); e.f(f([(-b * .19, -h - k), (b * .19, -h - k), (b * .19, -h + k * .3), (-b * .19, -h + k * .3)]), mal(d, 1.05), False); e.s(f([(-b * 1.1, -h + k * .3), (b * 1.1, -h + k * .3)]), 7 * s, mal(c, .4), False, False)
    if schleife:
        y = -h - k
        for v in (-1, 1): q = e.f(f([(0, y), (v * b * .28, y - b * .46), (v * b * .72, y - b * .5), (v * b * .74, y - b * .14), (v * b * .3, y - 2)]), d if v < 0 else mal(d, .8)); e.in_(q, f([(v * b * .2, y - b * .12), (v * b * .4, y - b * .36), (v * b * .62, y - b * .36), (v * b * .6, y - b * .16)]), mal(d, .55))
        e.f(f(kreis(0, y - b * .08, b * .15, b * .13)), mal(d, 1.1))
def kalender(e, f, oben="NOVEMBER", zahl="13", c=HIB, alt=False):
    """Abreißblatt, Mitte (0, 0), 440 breit, 540 hoch"""
    s = f.s; e.f(f([(-206, -256), (234, -256), (234, 286), (-206, 286)]), (46, 26, 36), False); p = e.f(f([(-220, -270), (220, -270), (220, 270), (-220, 270)]), CREME if not alt else (226, 204, 160), False); e.in_(p, f([(150, -270), (220, -270), (220, 270), (110, 270)]), mal(CREME, .86) if not alt else (196, 168, 122), False)
    e.f(f([(-220, -270), (220, -270), (220, -140), (-220, -140)]), c, False); [e.f(f(kreis(x, -262, 17)), (46, 26, 36)) for x in (-130, 0, 130)]; [e.s(f([(x, -300), (x, -256)]), 13 * s, (190, 180, 170), False, False) for x in (-130, 0, 130)]; ft(e, f, 0, -196, oben, 64, CREME); ft(e, f, 0, 62, zahl, 330, TINTE)
    if alt: e.f(f([(220, 150), (220, 272), (110, 272)]), (150, 118, 84), False)
def torte(e, f, n=5, stock=2, c=(250, 214, 200), an=True, licht_=None):
    """Geburtstagstorte, Boden (0, 0), rund 620 breit"""
    s = f.s; e.f(f(kreis(0, 0, 350, 40)), (210, 206, 214)); y = 0
    for i in range(stock):
        b, h = 300 - i * 80, 170; p = e.f(f([(-b, y - h), (b, y - h), (b, y - 6), (b * .6, y + 14), (0, y + 22), (-b * .6, y + 14), (-b, y - 6)]), (206, 132, 84)); e.in_(p, f([(b * .4, y - h - 20), (b * 2, y - h - 20), (b * 2, y + 40), (b * .3, y + 40)]), (136, 74, 56), False); e.in_(p, f([(-b * 2, y - h * .5), (b * 2, y - h * .5), (b * 2, y - h * .36), (-b * 2, y - h * .36)]), HIB, False)
        e.f(f(kreis(0, y - h, b, 34)), c); [e.f(f([(x - 26, y - h), (x + 26, y - h), (x + 22, y - h + 50 + 26 * (k % 2)), (x, y - h + 72 + 26 * (k % 2)), (x - 22, y - h + 50 + 26 * (k % 2))]), c if x < b * .4 else mal(c, .74)) for k, x in enumerate(np.linspace(-b + 26, b - 26, int(b / 26)))]; y -= h
    b = (300 - (stock - 1) * 80) * .82; P = [(x, y - (10 if k % 2 else -8)) for k, x in enumerate(np.linspace(-b, b, n))] if n <= 9 else [(x + (r_ % 2) * 14, y - 24 + r_ * 16) for r_ in range(4) for x in np.linspace(-b, b, n // 4)]
    for k, (x, yy) in enumerate(P):
        e.f(f([(x - 8, yy - 96), (x + 8, yy - 96), (x + 8, yy), (x - 8, yy)]), (SEE, PAP, HIB, CREME)[k % 4], False)
        if an: e.f(f([(x - 10, yy - 106), (x - 6, yy - 132), (x, yy - 152), (x + 8, yy - 128), (x + 9, yy - 106), (x, yy - 98)]), (255, 178, 70)); e.f(f(kreis(x, yy - 112, 5, 10)), (255, 246, 210))
    if licht_ is not None: q = f([(0, y - 110)])[0]; licht_.schein(q[0], q[1], 420 * s, GLUT, .5)
def palme(e, x, y, s=1.0, neig=.25, col=(112, 78, 60), laub=PALM):
    P = [(x + neig * 520 * s * (i / 8) ** 1.7, y - 560 * s * i / 8) for i in range(9)]; e.s(P, 50 * s, col, True, False); [e.s([(p[0] - 24 * s, p[1]), (p[0] + 22 * s, p[1] - 8 * s)], 8 * s, mal(col, .5), False) for p in P[1:-1]]; X_, Y_ = P[-1]
    for i, a in enumerate((-2.9, -2.45, -1.95, -1.45, -.95, -.5, -.1, -3.3)):
        L_ = 330 * s; q = np.array([(X_ + math.cos(a) * L_ * u, Y_ + math.sin(a) * L_ * u + 230 * s * u ** 2) for u in np.linspace(0, 1, 9)]); k = (.7, 1, 1.2, 1.05, .8, .6, .5, .5)[i]
        for v in (-1, 1): e.f([q[0], *[q[j] + np.array([math.sin(a) * -v, math.cos(a) * v]) * 46 * s * math.sin(math.pi * (j / 8) ** .7) for j in range(1, 8)], q[8]], mal(laub, k * (1 if v < 0 else .7)), False)
        for j in range(2, 8): e.s([q[j], q[j] + np.array([6 * s, 66 * s])], 13 * s, mal(laub, k * .8), False)
        e.s(q, 7 * s, mal(laub, k * 1.5))
    [e.f(kreis(X_ + a * s, Y_ + b * s, 27 * s), (92, 58, 44)) for a, b in ((-22, 26), (24, 30), (0, 48))]
def meer(e, y=700, col=SEE, bis=2000):
    kasten(e, -60, y, 1140, bis, col); r = np.random.default_rng(int(y))
    for i in range(34): x, yy = r.uniform(-40, 1040), y + 8 + (r.uniform(0, 1) ** 1.4) * 330; e.s([(x, yy), (x + 40, yy - 6), (x + 90, yy)], 4 + (yy - y) * .02, mal(col, 1.45 if i % 2 else .7))
def bluete(e, x, y, r, c=HIB, dreh=0.0):
    for i in range(5): f = form(x, y, r / 100, False, dreh + i * 1.257); e.f(f([(0, 0), (-46, -50), (-40, -100), (0, -88), (40, -100), (46, -50)]), mal(c, 1.1 if i % 2 else .85)); e.s(f([(0, -10), (0, -74)]), 6 * f.s, mal(c, .5))
    f = form(x, y, r / 100, False, dreh); e.s(f([(0, 0), (30, -46), (44, -80)]), 11 * f.s, PAP, True, False); e.f(f(kreis(46, -84, 12)), (255, 226, 130))
def blaetter(e, seite=1, col=PALM2, s=1.0):
    """große Blätter vom Bildrand, Rahmen im Vordergrund"""
    x0 = -40 if seite > 0 else 1120
    for i, (y, a, l) in enumerate(((60, .55, 420), (220, .15, 360), (-10, 1.05, 380))):
        f = form(x0, y, s, seite < 0, a); p = e.f(f([(0, -20), (l * .3, -80), (l * .7, -66), (l, 0), (l * .7, 60), (l * .3, 74), (0, 20)]), mal(col, (1, .75, 1.25)[i])); e.s(f([(0, 0), (l * .5, -6), (l, 0)]), 8, mal(col, 1.8)); [e.s(f([(l * u, 0), (l * u + 50, v * 58)]), 5, mal(col, .55)) for u in (.2, .36, .52, .68) for v in (-1, 1)]
def tanne(e, f, stufen=4, kugeln=True):
    """Weihnachtsbaum, Fuß (0, 0), Höhe rund 900"""
    s = f.s; e.f(f([(-34, -90), (34, -90), (34, 0), (-34, 0)]), BRETT2, False)
    for i in range(stufen):
        y, b = -80 - i * 180, 330 - i * 72; p = e.f(f([(-b, y), (-b * .5, y - 150), (0, y - 300), (b * .5, y - 150), (b, y), (b * .5, y + 34), (0, y + 20), (-b * .5, y + 34)]), mal((44, 118, 84), .8 + .1 * i), False); e.in_(p, f([(b * .2, y - 320), (b * 1.2, y - 320), (b * 1.2, y + 50), (b * .1, y + 50)]), mal((44, 118, 84), .5), False); e.rillen(p, 1.3, 40 * s, 9 * s, mal((44, 118, 84), .4), 1, .5, i)
        if kugeln: e.s(f([(-b * .7, y - 60), (0, y - 10), (b * .66, y - 70)]), 9 * s, OCKER); [(e.f(f(kreis(x, yy, 21)), c), e.f(f(kreis(x - 7, yy - 7, 6)), CREME)) for x, yy, c in ((-b * .56, y - 26, HIB), (b * .1, y - 4, PAP), (b * .6, y - 40, SEE))]
    y = -80 - (stufen - 1) * 180 - 300; q = [(0 + (62 if k % 2 == 0 else 26) * math.sin(k * math.pi / 5), y - (62 if k % 2 == 0 else 26) * math.cos(k * math.pi / 5)) for k in range(10)]; e.f(f(q), (255, 214, 110), False)
def siegel(e, f, r=90):
    s = f.s; [e.f(f([(v * 14, 30), (v * 70, 20), (v * 92, 250), (v * 56, 214), (v * 20, 250)]), mal(SEE, 1 if v < 0 else .7), False) for v in (-1, 1)]; e.f(f([((r + 9 * math.sin(k * 2.1)) * math.cos(k * .42), (r + 9 * math.cos(k * 1.7)) * math.sin(k * .42)) for k in range(15)]), HIB); e.f(f(kreis(0, 0, r * .74)), mal(HIB, .72)); e.s(f(kreis(0, 0, r * .74) + [(r * .74, 0)]), 6 * s, mal(HIB, 1.3), True, False); ft(e, f, 0, 2, "RLS", 58, (255, 214, 190))
def urkunde(e, f, titel="Schenkungsurkunde", zeilen=6, sieg=True, b=400, h=520, seed=3):
    s = f.s; blatt(e, f, b, h); k = b - 36; e.s(f([(-k, -h + 36), (k, -h + 36), (k, h - 36), (-k, h - 36), (-k, -h + 36)]), 7 * s, OCKER, False, False); [e.f(f(kreis(a * k, c * (h - 36), 20)), OCKER) for a in (-1, 1) for c in (-1, 1)]
    if titel: ft(e, f, 0, -h + 130, titel, 78); e.s(f([(-220, -h + 192), (220, -h + 192)]), 6 * s, HIB, False, False)
    r = np.random.default_rng(seed)
    for i in range(zeilen): y = -h + 260 + i * 74; w = (b - 90) * (1 if i % 3 else .8); e.s(f([(-b + 90 + j * 20, y + r.uniform(-7, 7)) for j in range(int((w + b - 90) / 20))]), 7 * s, TINTE, True, False)
    if sieg: siegel(e, form(*f([(b * .55, h * .62)])[0], s))
def haus(e, x, y, s=1.0):
    """Vailima: zweistöckiges Holzhaus mit Veranden und rotem Dach"""
    f = form(x, y, s); W1 = (74, 144, 160); q = lambda a, b, c, d, k: e.f(f([(a, b), (c, b), (c, d), (a, d)]), k, False)
    q(-420, -470, 420, 0, W1); q(140, -470, 420, 0, mal(W1, .66)); e.f(f([(-480, -470), (-330, -660), (330, -660), (480, -470)]), (196, 66, 58), False); e.f(f([(150, -660), (330, -660), (480, -470), (190, -470)]), (130, 38, 48), False); [e.s(f([(-440 + i * 90, -480), (-300 + i * 60, -654)]), 6 * s, (110, 30, 40), False) for i in range(1, 10)]
    for yy in (-250, 0):
        [q(a, yy - 180, a + 84, yy - 10, (40, 34, 52)) for a in (-360, -210, -50, 110, 270)]; [q(a + 8, yy - 170, a + 36, yy - 60, PAP) for a in (-210, 110)]; q(-470, yy - 220, 470, yy - 200, CREME); [q(a, yy - 210, a + 16, yy, CREME) for a in range(-464, 460, 114)]; q(-470, yy - 74, 470, yy - 60, CREME); [q(a, yy - 66, a + 7, yy, mal(CREME, .85)) for a in range(-456, 460, 30)]; q(-480, yy - 8, 480, yy + 14, mal(CREME, .7))
def berg(e, y, gipfel, h, b=640, col=PALM2): p = e.f([(gipfel - b, y), (gipfel - b * .55, y - h * .45), (gipfel - b * .2, y - h * .9), (gipfel, y - h), (gipfel + b * .25, y - h * .82), (gipfel + b * .6, y - h * .4), (gipfel + b, y)], col); e.in_(p, [(gipfel + 20, y - h - 40), (gipfel + b, y - h), (gipfel + b, y + 40), (gipfel - 90, y + 40), (gipfel + 60, y - h * .5)], mal(col, .66)); e.rillen(p, 1.2, 52, 10, mal(col, .5), 0, .7, 4); return p
def sonne(e, x, y, r, c=(255, 226, 140)): e.f(kreis(x, y, r, n=40), c); e.f(kreis(x, y, r * .86, n=40), mal(c, 1.05))
def konfetti(L, seed=1, n=26, tempo=220):
    r = np.random.default_rng(seed)
    for g in range(3):
        k = E(1.3, weg=lambda t, g=g: (18 * math.sin(t * 2 + g), -240 + (tempo + g * 60) * t, 1, .03 * math.sin(t * 3 + g), 1))
        for _ in range(n // 3): x, y, a = r.uniform(30, 1050), r.uniform(-300, 900), r.uniform(0, 3); f = form(x, y, 1, False, a); k.f(f([(-15, -8), (15, -8), (15, 8), (-15, 8)]), [HIB, PAP, SEE, CREME][int(r.integers(4))], False)
        L.append(k)



def kindkopf(e, f, C, haar, mund="lach", augen="offen", lang=False, seite=1, blickx=0):
    """Rundes Kindergesicht mit großen Augen, Stupsnase und roten Wangen"""
    s = f.s; D = mal(haar, .6)
    if lang == "haar": q = e.f(f([(-120, -90), (-176, 30), (-180, 210), (-130, 270), (130, 270), (180, 210), (176, 30), (120, -90)]), haar); e.rillen(q, 1.5, 24 * s, 7 * s, D, 0, .8, 3); return
    for v in (-1, 1): e.f(f(kreis(v * 142, 24, 30, 36)), C["h"] if v != seite else C["s"])
    p = e.f(f(sp([(0, -150), (90, -136), (140, -60), (146, 30), (118, 110), (60, 158), (0, 168)])), C["h"]); e.in_(p, f([(seite * 74, -200), (seite * 94, 0), (seite * 60, 200), (seite * 240, 200), (seite * 240, -200)]), C["s"])
    for v in (-1, 1):
        a = v * 58; e.f(f(kreis(v * 88, 72, 27, 20)), (236, 130, 112) if v != seite else mal(C["s"], .86))
        if augen == "zu": e.s(f([(a - 32, 18), (a, 34), (a + 32, 18)]), 10 * s, SCHWARZ); continue
        e.f(f(kreis(a, 14, 38, 42)), SCHWARZ); e.f(f(kreis(a, 16, 32, 36)), (250, 246, 236)); e.f(f(kreis(a + blickx, 20, 20, 24)), (74, 48, 40)); e.f(f(kreis(a + blickx, 20, 11, 14)), SCHWARZ); e.f(f(kreis(a - 7 + blickx, 9, 8)), (255, 255, 250))
        e.s(f([(v * 26, -48 - (14 if mund == "traurig" else 0)), (a, -52), (v * 94, -36 + (12 if mund == "traurig" else 0))]), 11 * s, D)
    e.s(f([(-13, 66), (0, 74), (14, 64)]), 9 * s, C["t"])
    if mund == "lach": q = e.f(f([(-50, 92), (0, 104), (50, 92), (32, 132), (0, 144), (-32, 132)]), (70, 18, 28)); e.in_(q, f([(-60, 84), (60, 84), (40, 110), (0, 116), (-40, 110)]), CREME)
    elif mund == "traurig": e.s(f([(-28, 122), (0, 106), (28, 122)]), 11 * s, C["l"])
    elif mund == "auf": e.f(f(kreis(0, 112, 18, 15)), (110, 34, 44))
    q = e.f(f([(-142, 0), (-158, -90), (-104, -172), (0, -196), (104, -172), (158, -90), (142, 0), (118, -70), (70, -110), (16, -76), (-40, -112), (-116, -70)]), haar); e.in_(q, f([(seite * 60, -260), (seite * 60, 40), (seite * 240, 40), (seite * 240, -260)]), D, False); e.rillen(q, 1.2, 24 * s, 6 * s, D, 0, .5, 5)
def kind(e, x, y, s, C, haar, farbe, hut_=True, lang=False, mund="lach", blickx=0):
    f = form(x, y, s); (kindkopf(e, f, C, haar, lang="haar") if lang else None); hals(e, f, C); gewand(e, form(x, y - 20 * s, s), farbe, 1, CREME); kindkopf(e, f, C, haar, mund, "offen", lang, 1, blickx); (partyhut(e, form(*f([(0, -176)])[0], s * .95), HIB if farbe != HIB else SEE) if hut_ else None)
