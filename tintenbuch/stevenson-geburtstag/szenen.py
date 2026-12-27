"""Stevenson verschenkt seinen Geburtstag: Südseeblau, Hibiskusrot und Papayagelb. Eigene Figuren: Stevenson, Henry Ide, Annie (Mädchen, junge Frau, alt), Seeräuber, Jekyll und Hyde, Präsident Harrison, Sargträger; Geschenk, Kalenderblatt, Torte, Urkunde, Palmen, Vailima, Weihnachtsbaum, Schildkröte."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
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
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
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


# ── Einstellungen ──
def s01():
    L = [suedsee(1.05)]; b = E(.3); meer(b, 800); L.append(b); L.append(licht(540, 420, 760)); p = E(.6, mitte=(980, 1000), weg=wipp(.01, 1.3)); palme(p, 1010, 1150, 1.35, -.18); L.append(p)
    e = E(1.0, mitte=(430, 1000), weg=wipp(.014, 2)); stevenson(e, form(420, 430, 1.12), 1, "offen", "froh", 8); L.append(e)
    g = E(1.2, mitte=(640, 1000), weg=lambda t: (0, 10 * math.sin(t * 2.4), 1.12 - .12 * weich(t / .5), .02 * math.sin(t * 2.4), 1)); geschenk(g, form(650, 1090, 1.0), 220, 260); k = form(650, 975, .46, dreh=-.05); kalender(g, k); arm(g, [(60, 1300), (240, 1200), (400, 1090)], 110, SAMT); g.f(kreis(424, 1066, 56), HS["h"]); [finger(g, [(420, 1030 + i * 32), (486, 1022 + i * 32)], 32, HS["h"]) for i in range(4)]; L.append(g); return L
def s02():
    L = [papaya(1.0)]; L.append(licht(540, 560, 760)); b = E(.5, mitte=(540, 700), weg=wipp(.01, 1.1)); blaetter(b, 1); blaetter(b, -1); L.append(b); e = E(1.0, mitte=(540, 900), weg=wipp()); stevenson(e, form(540, 690, 1.2), 1, "offen", "ernst", 10); L.append(e); return L
def s03():
    V = seit("mit Urkunde", "Siegel", 0); L = [hibis(.85)]; L.append(licht(540, 480, 760, k=.5)); e = E(1.0, mitte=(540, 600)); f = form(540, 590, 1.0, dreh=-.03); urkunde(e, f, sieg=False, zeilen=5); L.append(e)
    q = E(1.1, mitte=(700, 850), weg=lambda t: (0, 0, 1 + 1.6 * (1 - weich((t - V + .1) / .16)), 0, 1 if t > V - .1 else 0)); siegel(q, form(700, 810, 1.3)); L.append(q); return L
def s04():
    L = [tuerk(1.0)]; L.append(licht(540, 420, 720))
    for i, (x, c, h, C, s_) in enumerate(((290, (226, 214, 190), (84, 54, 40), HR, 1), (790, (96, 122, 82), (196, 146, 80), HI, 1))):
        e = E(1.0 + .05 * i, mitte=(x, 1100), weg=wipp(.014, 2.4, i)); mann(e, form(x, 560, .98), 1, "offen", "ernst", 0, c, h, C, "kurz"); L.append(e); g = E(1.2, mitte=(x, 1100), weg=lambda t, i=i: (0, 260 * (1 - weich((t - .15 - i * .2) / .3)), 1, 0, 1)); X_ = x + (-190 if i == 0 else 190)
        arm(g, [(X_ + (30 if i == 0 else -30), 1240), (X_, 1020), (X_, 830)], 100, c); f = form(X_, 760, .8, i == 1); g.f(f([(-62, 80), (-70, 0), (-50, -40), (50, -40), (66, 10), (56, 80)]), C["h"]); [finger(g, f([(a, -10), (a * 1.15, -130 + abs(a) * .5)]), 27, C["h"]) for a in (-44, -14, 16, 46)]; finger(g, f([(56, 40), (104, -30)]), 28, C["h"]); L.append(g)
    return L
def s05():
    L = [tuerk(.9, 15)]; m = E(.4); mond(m, 800, 260, 120); meer(m, 760, mal(SEE, .7)); L.append(m); L.append(E(.1, True).schein(800, 260, 620, (255, 230, 170), .4)); s = E(.6, mitte=(300, 800), weg=lambda t: (14 * t, 6 * math.sin(t * 2), 1, .02 * math.sin(t * 1.6), 1)); s.f([(90, 760), (470, 760), (420, 850), (130, 850)], BRETT2, False); [s.s([(x, 760), (x, 360)], 12, BRETT2, False, False) for x in (200, 350)]; [s.f([(x - 80, y), (x + 80, y), (x + 100, y + 110), (x - 60, y + 110)], CREME, False) for x in (200, 350) for y in (400, 540)]; s.f([(200, 330), (290, 340), (200, 385)], TINTE, False); L.append(s)
    e = E(1.0, mitte=(640, 1000), weg=wipp(.02, 2.2)); f = form(650, 600, 1.12); mann(e, f, 1, "eng", "lach", -8, (150, 44, 52), (50, 36, 40), HR, "kurz"); e.f(f([(-134, -76), (-120, -170), (0, -218), (120, -170), (134, -76), (0, -112)]), HIB); e.f(f([(128, -90), (200, -40), (176, 20), (130, -50)]), HIB2); [e.f(f(kreis(x, -146 + abs(x) * .3, 10)), CREME) for x in (-76, -26, 28, 80)]; e.f(f([(-88, -44), (-18, -44), (-22, 14), (-52, 28), (-84, 10)]), SCHWARZ); e.s(f([(-130, -70), (-50, -44), (120, -90)]), 11, SCHWARZ, False, False); e.s(f(kreis(-126, 66, 22) + [(-104, 66)]), 9, OCKER, True, False); L.append(e)
    v = E(1.1, mitte=(330, 860), weg=lambda t: (0, 0, 1, .06 * math.sin(t * 5), 1)); g = form(330, 700, .82); v.f(g([(-40, 150), (-90, 400), (-20, 420), (40, 200)]), SEE, False); p = v.f(g([(-70, -30), (-80, 100), (-20, 210), (50, 190), (86, 70), (60, -40)]), (62, 168, 84)); v.in_(p, g([(20, -80), (30, 240), (140, 240), (140, -80)]), (30, 96, 66)); v.f(g([(-80, 20), (-110, 160), (-50, 230), (-10, 100)]), HIB); v.f(g(kreis(0, -80, 78)), (62, 168, 84)); v.f(g([(50, -128), (118, -108), (114, -30), (90, -56), (52, -50)]), PAP); v.f(g(kreis(24, -92, 25)), CREME); v.f(g(kreis(28, -92, 12)), SCHWARZ); L.append(v); return L
def s06():
    L = [papaya(.75, 17)]; L.append(licht(540, 480, 760)); e = E(1.0, mitte=(540, 600), weg=wipp(.008, 2)); f = form(540, 590, 1.0, dreh=.03); e.f(f([(-420, -470), (-200, -490), (100, -465), (420, -480), (400, -100), (425, 200), (410, 480), (100, 465), (-200, 490), (-420, 470), (-400, 150), (-430, -160)]), (236, 204, 144), False); p = e.f(f([(-300, -90), (-220, -290), (-20, -350), (200, -300), (310, -120), (270, 90), (300, 260), (90, 370), (-120, 320), (-190, 130)]), (150, 172, 96)); e.s(f([(-300, -90), (-220, -290), (-20, -350), (200, -300), (310, -120), (270, 90), (300, 260), (90, 370), (-120, 320), (-190, 130), (-300, -90)]), 11, TINTE, True, False)
    for x, y in ((60, -190), (150, -150), (100, -120)): e.f(f([(x - 70, y + 40), (x, y - 70), (x + 70, y + 40)]), BRETT, False); e.f(f([(x, y - 70), (x + 70, y + 40), (x + 10, y + 40)]), BRETT2, False)
    f2 = form(*f([(-330, 370)])[0], .7); e.s(f2(kreis(0, 0, 70) + [(70, 0)]), 6, TINTE, True, False); [e.f(f2([(12 * math.cos(a + 1.57), 12 * math.sin(a + 1.57)), (100 * math.cos(a), 100 * math.sin(a)), (-12 * math.cos(a + 1.57), -12 * math.sin(a + 1.57))]), HIB if k == 3 else TINTE, False) for k, a in enumerate((0, 1.57, 3.14, 4.71))]; ft(e, f, 40, -420, "Die Schatzinsel", 78, TINTE, fo=FK); L.append(e)
    q = [(-170, -160), (-90, -60), (-130, 60), (-20, 130), (70, 90), (130, 190)]
    for i, (a, b_) in enumerate(zip(q, q[1:])): z = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - i * .16) / .1))); a, b_ = np.array(a), np.array(b_); [z.s(f([a + (b_ - a) * u, a + (b_ - a) * (u + .2)]), 12, HIB2, False, False) for u in (.05, .38, .71)]; L.append(z)
    x = E(1.1, mitte=tuple(f([(150, 220)])[0]), weg=auf(.8, .2, 2.0)); [x.s(f([(150 - 60 * v, 160), (150 + 60 * v, 280)]), 34, HIB, False, False) for v in (-1, 1)]; L.append(x); return L
def s07():
    L = [nachtb(1.0)]; L.append(licht(330, 440, 520, (255, 214, 150), .5)); L.append(licht(800, 440, 520, (110, 230, 120), .4)); e = E(1.0, mitte=(300, 1000), weg=wipp(.012, 2)); f = form(290, 560, 1.08); mann(e, f, 1, "offen", "ernst", 8, (60, 62, 84), (110, 74, 52), HR, "kurz"); brille(e, f, 50, -14, 42, OCKER); L.append(e)
    G = dict(h=(166, 190, 118), s=(104, 128, 78), t=(34, 50, 40), l=(120, 46, 62), b=(26, 28, 26)); g = E(1.1, mitte=(800, 1000), weg=lambda t: (4 * math.sin(t * 17), 0, 1 + .04 * weich(t / 1.2), .03 * math.sin(t * 3), 1)); f = form(800, 570, 1.18); mann(g, f, 1, "gross", "lach", -10, (44, 40, 56), (30, 30, 34), G, "kurz", br=1.05); [g.f(f([(x - 24, -170), (x + 26, -170), (x * 1.25, -290 + abs(x) * .6)]), (30, 30, 34), False) for x in (-100, -60, -20, 20, 60, 100)]; [g.f(f([(x - 9, 104), (x + 9, 104), (x, 132)]), CREME, False) for x in (-34, 34)]; L.append(g)
    z = E(1.2); z.s([(556, -40), (520, 200), (570, 420), (524, 660), (566, 900), (530, 1300)], 16, CREME, False, False); L.append(z); return L
def s08():
    L = [suedsee(1.0, 19)]; L.append(licht(300, 260, 640, k=.5)); b = E(.3); sonne(b, 220, 250, 84); berg(b, 900, 640, 620, 760, (58, 124, 104)); L.append(b); e = E(.7); wiese(e, 930, (110, 164, 88)); haus(e, 600, 980, .86); L.append(e); p = E(1.0, mitte=(60, 1100), weg=wipp(.012, 1.4)); palme(p, 60, 1180, 1.15, .16); L.append(p); g = E(1.1, mitte=(300, 1100), weg=lambda t: (30 * t, 5 * abs(math.sin(t * 5)), 1, 0, 1)); figur(g, 290, 1160, .5, SAMT, (74, 46, 38), schritt=.6); L.append(g); return L
def s09():
    L = [nachtb(1.1, 21)]; r = np.random.default_rng(4); s = E(.1, weg=lambda t: (0, 0, 1, 0, .7 + .3 * math.sin(t * 3))); [s.f(kreis(x, y, q, n=6), CREME) for x, y, q in zip(r.uniform(0, W, 60), r.uniform(0, 1100, 60), r.uniform(2, 6, 60))]; L.append(s); L.append(E(.1, True).schein(540, 580, 760, (90, 190, 220), .5))
    e = E(.8, mitte=(540, 580), weg=lambda t: (0, 0, 1 + .02 * t, .03 * math.sin(t * .7), 1)); g = e.f(kreis(540, 580, 400, n=50), SEE); C = (124, 158, 88)
    e.in_(g, [(560, 130), (700, 150), (1000, 330), (1000, 520), (900, 560), (800, 470), (770, 390), (690, 340), (590, 250)], C); e.in_(g, [(900, 600), (1000, 560), (1000, 900), (880, 870), (860, 740)], C); e.in_(g, [(120, 260), (300, 200), (330, 300), (240, 420), (120, 470)], C); e.in_(g, [(120, 660), (240, 640), (350, 700), (350, 800), (260, 870), (120, 850)], (206, 156, 92)); e.in_(g, [(360, 900), (420, 860), (430, 930), (380, 960)], C)
    for k in (-240, -120, 0, 120, 240): e.s([(540 - math.sqrt(400 ** 2 - k ** 2), 580 + k), (540, 580 + k + 24), (540 + math.sqrt(400 ** 2 - k ** 2), 580 + k)], 4, mal(SEE, 1.35), True, False)
    [e.f(kreis(540 + a, 600 + c, d, d * .7), (150, 196, 96)) for a, c, d in ((-40, -6, 17), (10, 10, 22), (56, 2, 12))]; e.text((610, 790), "PAZIFIK", FB(74), CREME); L.append(e)
    p = E(1.2, mitte=(550, 604), weg=lambda t: (0, -260 * (1 - weich((t - .4) / .3)), 1, 0, 1 if t > .4 else 0)); p.f([(550, 604), (500, 480), (500, 420), (550, 380), (600, 420), (600, 480)], HIB); p.f(kreis(550, 446, 24), CREME); p.f([(630, 400), (890, 400), (890, 500), (630, 500), (604, 450)], CREME, False); p.text((752, 446), "Samoa", FB(76), HIB2); L.append(p); return L
def s10():
    L = [grund((110, 122, 146), (60, 58, 82), 23, .42)]; w = E(.3); kasten(w, 640, 150, 960, 560, BRETT2); kasten(w, 664, 174, 936, 536, (86, 104, 132)); [w.s([(x, 180 + (i * 53) % 260), (x - 16, 240 + (i * 53) % 260)], 5, (170, 188, 206), False) for i, x in enumerate(range(690, 930, 24))]; w.s([(800, 174), (800, 536)], 14, BRETT2, False, False); w.s([(664, 355), (936, 355)], 14, BRETT2, False, False); L.append(w)
    b = E(.8); p = b.f([(40, 1300), (40, 560), (160, 480), (560, 480), (680, 560), (680, 1300)], BRETT); p = b.f([(110, 740), (200, 620), (560, 620), (640, 740), (640, 980), (110, 980)], CREME); b.in_(p, [(440, 600), (700, 600), (700, 1000), (470, 1000)], mal(CREME, .66)); L.append(b)
    e = E(1.0, mitte=(380, 1000), weg=lambda t: (5 * math.sin(t * 22) * (math.sin(t * 2.2) > .2), 6 * math.sin(t * 2), 1, 0, 1)); f = form(380, 640, 1.0, dreh=-.05); stevenson(e, f, 1, "zu", "auf", 0, True, hemd=True); L.append(e); h = E(1.15, mitte=(540, 1100), weg=lambda t: (5 * math.sin(t * 22) * (math.sin(t * 2.2) > .2), 0, 1, 0, 1)); arm(h, [(760, 1240), (700, 1000), (540, 850)], 104, CREME); h.f([(430, 760), (520, 730), (590, 800), (560, 890), (470, 900), (410, 840)], CREME); h.f(kreis(548, 846, 52), HS["h"]); [finger(h, [(540, 814 + i * 30), (478, 804 + i * 32)], 30, HS["h"]) for i in range(4)]; L.append(h)
    d = E(1.2); p = d.f([(-60, 1040), (300, 990), (640, 1010), (1140, 1060), (1140, 2000), (-60, 2000)], (120, 60, 70)); [d.in_(p, [(-60, y), (1140, y + 30), (1140, y + 70), (-60, y + 40)], (190, 150, 120), False) for y in range(1090, 1900, 130)]; [d.f([(x, 940), (x + 60, 940), (x + 60, 1040), (x, 1040)], c, False) for x, c in ((800, (90, 60, 40)), (890, (60, 96, 80)))]; [d.f([(x + 18, 890), (x + 42, 890), (x + 42, 940), (x + 18, 940)], c, False) for x, c in ((800, (120, 90, 70)), (890, (96, 130, 110)))]; kasten(d, 760, 1036, 1140, 1062, BRETT2); L.append(d); return L
def s11():
    L = [suedsee(1.1, 25)]; L.append(licht(760, 300, 760, k=.6)); b = E(.3); sonne(b, 800, 270, 130); meer(b, 760); L.append(b); d = E(.5); d.f([(-60, 900), (400, 870), (1140, 910), (1140, 2000), (-60, 2000)], SAND); L.append(d); p = E(.8, mitte=(540, 1100), weg=wipp(.006, 1.4)); palme(p, 60, 1240, 1.45, .02); palme(p, 1040, 1240, 1.45, -.02); L.append(p)
    e = E(1.0, mitte=(540, 480), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 1.7), 1)); f = form(360, 700, .86, dreh=-.35); 
    e.s([(80, 540), (250, 740), (540, 900), (830, 800), (1010, 560)], 60, mal(HIB, .7), True, False); q = e.f([(170, 640), (330, 700), (560, 780), (790, 740), (900, 660), (850, 900), (700, 1010), (480, 1020), (290, 940)], CREME); stevenson(e, f, 1, "zu", "froh", 0, False); e.f([(290, 850), (420, 800), (640, 800), (850, 700), (900, 740), (700, 900), (460, 960)], SAMT); e.s([(700, 800), (860, 700)], 66, (206, 190, 160), True, False); e.s([(740, 850), (900, 730)], 66, (226, 210, 180), True, False); [e.f(kreis(x, y, 34, 44), BRETT2) for x, y in ((880, 672), (924, 712))]
    p = e.f([(150, 640), (300, 800), (540, 880), (800, 810), (930, 640), (890, 890), (720, 1030), (480, 1050), (260, 960)], HIB); [e.in_(p, [(x, 600), (x + 50, 600), (x + 50, 1100), (x, 1100)], PAP, False) for x in range(180, 960, 130)]; e.in_(p, [(100, 960), (540, 1010), (960, 900), (960, 1100), (100, 1100)], HIB2); L.append(e); return L
def kokos(e, x, y, s=1.0): f = form(x, y, s); p = e.f(f([(-80, -30), (-70, 50), (0, 90), (70, 50), (80, -30)]), (108, 66, 46)); e.rillen(p, .3, 18 * s, 5 * s, (60, 36, 34), 0, .8, 2); e.f(f(kreis(0, -30, 80, 22)), CREME); e.s(f([(20, -30), (60, -140)]), 10 * s, HIB, False, False); bluete(e, *f([(-50, -40)])[0], 36 * s, HIB)
def s12():
    L = [papaya(1.05, 27)]; b = E(.3); berg(b, 900, 200, 420, 500, (96, 140, 96)); meer(b, 860); L.append(b); L.append(licht(540, 400, 760)); p = E(.5, mitte=(540, 1100), weg=wipp(.01, 1.3)); palme(p, 540, 1200, 1.4, .05); L.append(p)
    e = E(1.0, mitte=(260, 1000), weg=wipp(.016, 2.1)); stevenson(e, form(280, 560, 1.0), 1, "offen", "froh", 12); L.append(e); g = E(1.05, mitte=(800, 1000), weg=wipp(.016, 2.1, 2)); ide(g, form(810, 580, 1.0), 1, "offen", "froh", -12, hut_=True); L.append(g)
    for v, x in ((-1, 440), (1, 640)): h = E(1.2, mitte=(540, 930), weg=lambda t, v=v: (v * 60 * (1 - weich((t - .5) / .35)), 0, 1, 0, 1)); arm(h, [(540 + v * 420, 1280), (540 + v * 260, 1120), (540 + v * 120, 1010)], 96, SAMT if v < 0 else (236, 226, 204)); kokos(h, x, 930, .95); [finger(h, [(x + v * 70, 930 + i * 28), (x + v * 6, 934 + i * 28)], 28, HS["h"] if v < 0 else HI["h"]) for i in range(3)]; L.append(h)
    return L
def rahmen(e, f, w=230, h=290): e.f(f([(-w - 34, -h - 34), (w + 34, -h - 34), (w + 34, h + 34), (-w - 34, h + 34)]), OCKER, False); e.s(f([(-w - 16, -h - 16), (w + 16, -h - 16), (w + 16, h + 16), (-w - 16, h + 16), (-w - 16, -h - 16)]), 6 * f.s, mal(OCKER, .55), False, False); return e.f(f([(-w, -h), (w, -h), (w, h), (-w, h)]), (190, 222, 214), False)
def s13():
    L = [tuerk(.95, 29)]; L.append(licht(400, 420, 720)); e = E(1.0, mitte=(330, 1000), weg=wipp(.014, 2)); ide(e, form(300, 500, 1.02), 1, "offen", "ernst", 12); L.append(e)
    g = E(1.2, mitte=(760, 1000), weg=lambda t: (0, 90 * (1 - weich(t / .4)), 1, .015 * math.sin(t * 2), 1)); f = form(740, 700, .98, dreh=.05); rahmen(g, f); a = form(*f([(0, -26)])[0], .55, False, .05); annie(g, a, 1, "offen", "froh", 0, lang=575); [finger(g, [f([(-262, 150 + i * 40)])[0], f([(-206, 154 + i * 40)])[0]], 36, HI["h"]) for i in range(3)]; arm(g, [(380, 1300), (420, 1100), (460, 960)], 100, (236, 226, 204)); g.f(kreis(466, 910, 48), HI["h"]); L.append(g); return L
def s14():
    L = [grund((112, 136, 168), (72, 70, 104), 31, .36)]; L.append(licht(540, 440, 680, k=.4)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 5 * math.sin(t * 1.8), 1, .025 * math.sin(t * 1.3), 1)); f = form(540, 530, 1.28); annie(e, f, 1, "offen", "ernst", -6); L.append(e)
    t_ = E(1.1, mitte=(480, 560), weg=lambda t: (0, 210 * ((t * .55) % 1), 1, 0, min(1, 3 * (1 - (t * .55) % 1)))); t_.f([(476, 540), (456, 590), (476, 616), (498, 590)], (190, 230, 246)); L.append(t_); return L
def s15():
    L = [hibis(.8, 33)]; b = E(.3); kasten(b, 700, 130, 980, 520, BRETT2); kasten(b, 724, 154, 956, 496, (50, 74, 120)); b.s([(840, 154), (840, 496)], 12, BRETT2, False, False); r = np.random.default_rng(3); [b.f(kreis(x, y, 6), CREME) for x, y in zip(r.uniform(734, 946, 26), r.uniform(164, 486, 26))]; kasten(b, -60, 960, 1140, 2000, (92, 52, 48)); L.append(b); L.append(licht(330, 400, 700, k=.55)); e = E(.8); tanne(e, form(320, 1010, .98)); L.append(e)
    fl = E(.85, True, flacker=.3); [fl.schein(x, y, 90, GLUT, .9) for x, y in ((180, 820), (440, 760), (260, 640), (400, 560), (300, 420))]; L.append(fl)
    g = E(1.1, mitte=(740, 1090), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 2.2), 1)); p = g.f([(520, 800), (960, 800), (920, 1010), (560, 1010)], BRETT, False); g.rillen(p, 0, 50, 8, BRETT2, 0, 1, 2); g.s([(520, 1040), (740, 1090), (960, 1040)], 30, BRETT2, True, False); g.f([(880, 800), (920, 640), (980, 620), (1010, 800)], mal(BRETT, .8)); g.f([(540, 800), (640, 730), (860, 740), (940, 800)], CREME); f = form(705, 740, .62); kindkopf(g, f, HA, (190, 130, 80), "auf", "zu"); g.f(f([(-160, 10), (-164, -110), (-80, -200), (0, -214), (80, -200), (164, -110), (160, 10), (120, -80), (0, -116), (-120, -80)]), CREME); g.f([(540, 800), (640, 838), (860, 836), (946, 800), (930, 950), (556, 950)], (236, 150, 150)); L.append(g); return L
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
def s16():
    L = [papaya(1.1, 35)]; L.append(licht(540, 480, 720)); w = E(.4); [w.s([(x, 60 + 90 * math.sin(math.pi * (x + 60) / 600) ** 2), (x + 100, 60 + 90 * math.sin(math.pi * (x + 160) / 600) ** 2)], 7, TINTE, False, False) for x in range(-60, 1100, 100)]; [w.f([(x - 40, 70 + 90 * math.sin(math.pi * (x + 60) / 600) ** 2), (x + 40, 70 + 90 * math.sin(math.pi * (x + 60) / 600) ** 2), (x, 170 + 90 * math.sin(math.pi * (x + 60) / 600) ** 2)], [HIB, SEE, PAP2, PALM][i % 4], False) for i, x in enumerate(range(0, 1100, 100))]; L.append(w)
    for i, (x, c, h, C) in enumerate(((210, SEE, (60, 42, 36), HR), (540, HIB, (214, 160, 84), HA), (870, PALM, (120, 70, 44), HI))): e = E(.9 + .05 * i, mitte=(x, 1000), weg=lambda t, i=i: (0, -26 * abs(math.sin(t * 5 + i)), 1, .02 * math.sin(t * 5 + i), 1)); kind(e, x, 530, .82, C, h, c); L.append(e)
    k = E(1.2, True); t_ = E(1.15); torte(t_, form(540, 1110, .8), 7, 2, licht_=k); L.append(t_); L.append(k); konfetti(L, 5); return L
def s17():
    L = [nachtb(1.15, 37)]; b = E(.3); kasten(b, -60, 980, 1140, 2000, (62, 46, 70)); L.append(b); L.append(licht(300, 460, 640, (255, 214, 150), .45)); e = E(.7); tanne(e, form(270, 1020, .92)); L.append(e); a = E(1.0, mitte=(720, 1000), weg=lambda t: (0, 4 * math.sin(t * 1.6), 1, .02 * math.sin(t * 1.2), 1)); annie(a, form(710, 560, .98), 1, "offen", "ernst", 0); L.append(a); g = E(1.15); geschenk(g, form(700, 1090, .62), 170, 170, PAP, HIB); [finger(g, [(700 + v * 150, 1000 + i * 28), (700 + v * 98, 1002 + i * 28)], 28, HA["h"]) for v in (-1, 1) for i in range(3)]; L.append(g)
    z = E(1.3, mitte=(870, 280), weg=auf(.5, .25, .3)); z.f(kreis(890, 250, 112), HIB); z.text((890, 246), "1×", FB(130), CREME); L.append(z); return L
def s18():
    L = [hibis(1.0, 39)]; L.append(licht(540, 420, 700, (255, 200, 130), .5)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (3 * math.sin(t * 19), 0, 1 + .03 * weich(t / .5), 0, 1)); stevenson(e, form(540, 520, 1.25), 1, "eng", "ernst", 0); L.append(e); V = .55
    for v in (-1, 1): g = E(1.2, mitte=(540, 1100), weg=lambda t, v=v: (0, -120 * (1 - weich((t - V) / .1)) if t > V - .4 else -120 * weich((t) / .15), 1, 0, 1)); faust(g, form(540 + v * 330, 980, 1.0, v > 0), HS, SAMT); L.append(g)
    return L
def s19():
    L = [papaya(.8, 41)]; w = E(.3)
    for j, y in enumerate((330, 640, 950)): [w.f([(x, y - h), (x + 58, y - h), (x + 58, y), (x, y)], mal([HIB2, SEE2, (120, 74, 44), PALM2][(i + j) % 4], 1.1), False) for i, (x, h) in enumerate(zip(range(-20, 1100, 64), np.random.default_rng(j + 3).uniform(190, 250, 20)))]; [w.f([(x + 8, y - 150), (x + 50, y - 150), (x + 50, y - 138), (x + 8, y - 138)], OCKER, False) for x in range(-20, 1100, 64)]; kasten(w, -60, y, 1140, y + 26, BRETT2)
    L.append(w); L.append(licht(540, 440, 760, k=.5)); e = E(1.0, mitte=(540, 1000), weg=wipp(.012, 2)); f = form(540, 560, 1.22); stevenson(e, f, 1, "offen", "ernst", 0, True, (38, 36, 52)); P = (226, 222, 212)
    for v in (-1, 1):
        for i in range(5): y = -110 + i * 62; e.f(f(kreis(v * (134 + 4 * i), y, 40, 34)), P if v < 0 else mal(P, .62)); e.s(f([(v * 106, y + 4), (v * 136, y - 14), (v * 166, y + 6)]), 6 * f.s, mal(P, .45))
    p = e.f(f([(-134, -90), (-126, -190), (0, -246), (126, -190), (134, -90), (70, -140), (0, -156), (-70, -140)]), P); e.in_(p, f([(50, -300), (50, 0), (200, 0), (200, -300)]), mal(P, .62)); [e.s(f([(x, -160 + abs(x) * .3), (x * .8, -226 + abs(x) * .2)]), 6 * f.s, mal(P, .5)) for x in (-90, -55, -20, 20, 55, 90)]; [e.f(f([(v * 6, 250), (v * 60, 420), (v * 14, 430)]), CREME, False) for v in (-1, 1)]; L.append(e); return L
def s20():
    L = [tuerk(1.0, 43)]; L.append(licht(540, 400, 720)); s = E(1.0); s.f([(400, 1080), (680, 1080), (640, 1010), (440, 1010)], OCKER, False); s.s([(540, 1020), (540, 250)], 34, OCKER, False, False); s.f(kreis(540, 230, 40), OCKER); s.s([(556, 1010), (556, 270)], 10, mal(OCKER, .5), False, False); L.append(s); k = lambda t: .16 * math.exp(-t * .8) * math.cos(t * 3.4) + .02
    b = E(1.05, mitte=(540, 300), weg=lambda t: (0, 0, 1, k(t), 1)); b.s([(200, 300), (540, 282), (880, 300)], 28, OCKER, True, False); [b.f(kreis(x, 300, 20), mal(OCKER, .7)) for x in (200, 880)]; L.append(b)
    for v in (-1, 1):
        x = 540 + v * 340; g = E(1.1, mitte=(x, 300), weg=lambda t, v=v: (0, v * 340 * math.sin(k(t)), 1, 0, 1)); [g.s([(x, 304), (x + d, 640)], 7, mal(OCKER, .7), False, False) for d in (-150, 150)]; p = g.f([(x - 170, 640), (x + 170, 640), (x + 100, 720), (x, 740), (x - 100, 720)], OCKER); g.in_(p, [(x + 40, 600), (x + 200, 600), (x + 200, 760), (x + 20, 760)], mal(OCKER, .55))
        (tanne(g, form(x, 646, .3), 3, False) if v < 0 else torte(g, form(x, 640, .42), 5, 2)); L.append(g)
    return L
def s21():
    L = [papaya(.7, 45)]; b = E(.3); kasten(b, 90, 140, 450, 600, BRETT2); kasten(b, 114, 164, 426, 576, (120, 204, 210)); L.append(b); p = E(.4, mitte=(200, 600)); palme(p, 170, 660, .7, .2); kasten(p, 60, 576, 480, 700, BRETT2); L.append(p); L.append(licht(640, 420, 720, k=.5)); e = E(1.0, mitte=(600, 1000), weg=lambda t: (0, 0, 1, .05 + .012 * math.sin(t * 2), 1)); stevenson(e, form(620, 560, 1.12), 1, "eng", "froh", -10); L.append(e)
    d = E(1.2); kasten(d, -60, 1010, 1140, 2000, (96, 56, 44)); kasten(d, -60, 1010, 1140, 1036, (150, 94, 62)); 
    for i, (x, w_, c) in enumerate(((60, 330, HIB2), (90, 290, SEE2), (70, 310, PALM2), (110, 250, PAP2))): kasten(d, x, 940 - i * 72, x + w_, 1010 - i * 72, c); kasten(d, x + w_ - 40, 948 - i * 72, x + w_, 1002 - i * 72, CREME); d.text((x + w_ * .42, 974 - i * 72), ("RECHT", "GESETZ", "VERTRAG", "ERBE")[i], FB(40), CREME)
    L.append(d); h = E(1.3, mitte=(700, 1000), weg=lambda t: (16 * math.sin(t * 6), 6 * math.sin(t * 11), 1, 0, 1)); d.f([(500, 1010), (860, 1010), (920, 1090), (460, 1090)], CREME, False); schreibhand(h, 650, 1030, SAMT, HS); L.append(h); return L
def s22():
    L = [tuerk(.8, 47)]; L.append(licht(500, 420, 760, k=.5)); e = E(1.0); f = form(500, 610, 1.0, dreh=-.04); urkunde(e, f, None, 0, False); L.append(e); V = seit("Er setzt", "Schenkungsurkunde")
    for i, (a, b_) in enumerate((("Schenkungs-", -330), ("urkunde", -210))): z = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - V + .35 - i * .35) / .3))); ft(z, f, 0, b_, a, 124, HIB2); L.append(z)
    h = E(1.2, mitte=(640, 700), weg=lambda t: (22 * math.sin(t * 6) + 200 * weich(t / 2.4) - 120, 10 * math.sin(t * 12) + 90 * weich((t - V) / .5), 1, 0, 1)); schreibhand(h, 600, 480, SAMT, HS); L.append(h); return L
def s23():
    L = [suedsee(.95, 49)]; L.append(licht(540, 420, 720)); e = E(1.0, mitte=(330, 1000), weg=wipp(.014, 2)); stevenson(e, form(310, 560, 1.02), 1, "offen", "ernst", 14); L.append(e); k = E(1.1, mitte=(760, 300), weg=wipp(.02, 1.8)); kalender(k, form(760, 560, .9)); L.append(k)
    h = E(1.2, mitte=(700, 900), weg=lambda t: (10 * math.sin(t * 2), 0, 1, 0, 1)); arm(h, [(330, 1330), (440, 1130), (590, 950)], 104, SAMT); h.f(kreis(600, 930, 54), HS["h"]); finger(h, [(620, 900), (690, 840), (720, 800)], 36, HS["h"]); [finger(h, [(620, 926 + i * 30), (570, 930 + i * 28)], 32, HS["h"]) for i in range(3)]; L.append(h); return L
# Erstes Zitat
def s24():
    L = [hibis(1.0, 51)]; L.append(licht(540, 340, 640, k=.5)); e = E(1.0, mitte=(540, 900), weg=wipp(.014, 2)); stevenson(e, form(540, 400, 1.12), 1, "offen", "ernst", 0); L.append(e); return L
def s25():
    L = [hibis(.8, 53)]; L.append(licht(540, 360, 640, k=.5)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 0, 1.0 + .02 * t, .02 * math.sin(t * 2), 1)); stevenson(e, form(540, 410, 1.42), 1, "eng", "ernst", -12); L.append(e)
    h = E(1.2, mitte=(560, 900), weg=lambda t: (0, 200 * (1 - weich(t / .3)), 1, 0, 1)); arm(h, [(1000, 1300), (820, 1040), (660, 830)], 130, SAMT); h.s([(700, 880), (650, 815)], 134, CREME, False, False); h.f([(560, 720), (640, 690), (720, 750), (700, 840), (610, 860), (550, 800)], HS["h"]); finger(h, [(610, 750), (556, 660), (540, 540)], 46, HS["h"]); [finger(h, [(660, 740 + i * 36), (580, 742 + i * 34), (620, 780 + i * 26)], 40, HS["h"]) for i in range(2)]; L.append(h); return L
def s26():
    L = [tuerk(.95, 55)]; L.append(licht(540, 380, 680)); e = E(1.0); p = e.f([(330, 420), (750, 420), (700, 900), (380, 900)], (196, 142, 84), False); [e.in_(p, [(300, y), (780, y), (780, y + 24), (300, y + 24)], mal((196, 142, 84), .6), False) for y in range(470, 900, 58)]; [e.in_(p, [(x, 400), (x + 16, 400), (x + 16, 920), (x, 920)], mal((196, 142, 84), .7), False) for x in range(350, 760, 58)]
    b = E(.9); b.f(kreis(540, 420, 214, 46), (84, 52, 44)); L.append(b); g = E(.95, mitte=(540, 500), weg=lambda t: (0, -340 * (1 - weich(t / .45)), 1, .1 * (1 - weich(t / .45)), 1)); partyhut(g, form(430, 440, 1.05, dreh=-.35)); kalender(g, form(620, 330, .46, dreh=.2)); [g.s([(x, 430), (x - 10, 300), (x + 24, 250)], 9, c) for x, c in ((480, PAP), (540, CREME), (740, PAP))]; L.append(g); e.f([(326, 420), (754, 420), (750, 462), (330, 462)], mal((196, 142, 84), 1.15), False); L.append(e); return L
def s27():
    L = [papaya(.75, 57)]; li = E(1.05, True, flacker=.25); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, 1, .006 * math.sin(t * 3), 1)); torte(e, form(540, 1050, 1.15), 40, 2, licht_=li); L.append(e); L.append(li); z = E(1.2, mitte=(540, 890), weg=auf(.5, .25, .4)); z.f([(400, 800), (680, 800), (680, 990), (400, 990)], CREME, False); z.s([(400, 800), (680, 800), (680, 990), (400, 990), (400, 800)], 10, HIB, False, False); z.text((540, 890), "40", FB(180), HIB2); L.append(z); return L
def s28():
    L = [suedsee(1.1, 59)]; L.append(licht(540, 400, 760, k=.5)); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -22 * abs(math.sin(t * 4.5)), 1, .015 * math.sin(t * 4.5), 1)); annie(e, form(540, 440, 1.05), 1, "offen", "lach", 0); L.append(e); k = E(1.15, mitte=(540, 1100), weg=lambda t: (0, -22 * abs(math.sin(t * 4.5)), 1, .015 * math.sin(t * 4.5), 1)); kalender(k, form(540, 920, .82)); [finger(k, [(540 + v * 236, 860 + i * 36), (540 + v * 160, 864 + i * 36)], 34, HA["h"]) for v in (-1, 1) for i in range(4)]; L.append(k); konfetti(L, 7); return L
def s29():
    L = [hibis(.95, 61)]; L.append(licht(540, 400, 700, k=.55)); t_ = E(.7); p = t_.f([(170, 1300), (190, 260), (300, 150), (540, 90), (780, 150), (890, 260), (910, 1300)], OCKER); t_.in_(p, [(230, 1300), (246, 300), (340, 210), (540, 150), (740, 210), (834, 300), (850, 1300)], HIB2); L.append(t_); e = E(1.0, mitte=(540, 1000), weg=wipp(.01, 2)); f = form(540, 560, 1.12); annie(e, f, 1, "eng", "froh", 0, SEE); L.append(e)
    k = E(1.1, mitte=(540, 340), weg=lambda t: (0, -200 * (1 - weich((t - .2) / .3)), 1, 0, 1 if t > .15 else 0)); q = k.f(f([(-130, -160), (-160, -330), (-74, -240), (0, -370), (74, -240), (160, -330), (130, -160), (0, -130)]), (255, 206, 90), False); k.in_(q, f([(50, -400), (40, -100), (240, -100), (240, -400)]), OCKER, False); [k.f(f(kreis(x, y, 17)), c) for x, y, c in ((-160, -336, HIB), (0, -376, SEE), (160, -336, HIB), (-60, -186, SEE), (0, -178, HIB), (60, -186, SEE))]; L.append(k); return L
def s30():
    L = [papaya(.85, 63)]; e = E(1.0); f = form(540, 600, 1.02, dreh=.03); blatt(e, f, 400, 520); ft(e, f, 0, -400, "Gebrauchsanweisung", 78, HIB2); ft(e, f, 0, -310, "für einen Geburtstag", 60, TINTE, fo=FK)
    for i in range(3):
        y = -170 + i * 190; e.f(f(kreis(-290, y, 58)), SEE); ft(e, f, -290, y - 2, str(i + 1), 76, CREME); 
        g = form(*f([(-130, y + 60)])[0], .3, False, .03)
        if i == 0: e.f(g([(-60, -330), (60, -330), (90, -200), (190, 20), (-190, 20), (-90, -200)]), HIB, False); e.f(g([(-90, -220), (90, -220), (96, -180), (-96, -180)]), PAP, False)
        elif i == 1: torte(e, form(*f([(-130, y + 60)])[0], .27), 3, 2)
        else: geschenk(e, form(*f([(-130, y + 60)])[0], .42), 180, 180, SEE, PAP)
        a = f([(10, y - 24)])[0]; boegen(e, a[0], a[1], 330, 50, 2, seed=i + 3, w=8)
    L.append(e); L.append(E(.1, True).schein(540, 420, 700, (255, 220, 150), .25)); return L
# Zweites Zitat
def s31():
    L = [tuerk(1.05, 65)]; L.append(licht(540, 300, 640)); e = E(1.0, mitte=(540, 800), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 2.6), 1)); f = form(540, 460, .98); annie(e, f, 1, "zu", "froh", 0, (240, 160, 60)); p = e.f(f([(-230, -130), (-60, -196), (120, -210), (240, -150), (150, -110), (0, -130), (-130, -96)]), HIB); e.f(f([(-110, -160), (-90, -270), (20, -310), (120, -270), (126, -176), (0, -166)]), HIB); e.f(f([(-108, -190), (124, -206), (126, -170), (-112, -154)]), PAP, False); bluete(e, *f([(-90, -200)])[0], 62, CREME); q = [(100, -230), (170, -350), (280, -390), (300, -330), (220, -260), (130, -190)]; e.f(f(q), SEE); e.s(f([(110, -210), (190, -310), (280, -370)]), 7, CREME)
    [e.f(f(kreis(x, 246 + 40 * math.cos(x / 60), 15)), CREME) for x in range(-90, 91, 30)]; L.append(e); k = E(1.2); [stern(k, x, y, r) for x, y, r in ((180, 300, 46), (900, 420, 38), (220, 620, 30))]; L.append(k); return L
def s32():
    L = [papaya(.95, 67)]; L.append(licht(540, 360, 700)); t_ = E(.9); kasten(t_, -60, 700, 1140, 2000, CREME); [t_.f([(x, 700), (x + 90, 700), (x + 45, 770)], HIB, False) for x in range(-40, 1100, 90)]; L.append(t_); e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, .6 + .4 * weich(t / .3), 0, 1))
    e.f(kreis(400, 690, 260, 40), (206, 208, 220)); p = e.f([(190, 660), (200, 520), (300, 430), (430, 420), (560, 480), (610, 600), (590, 680), (400, 700)], (196, 112, 54)); e.in_(p, [(420, 380), (660, 380), (660, 720), (460, 720)], (124, 62, 42)); e.rillen(p, .6, 34, 9, (240, 170, 90), 0, .4, 3); e.f([(520, 560), (640, 440), (700, 400), (720, 430), (600, 600), (540, 640)], (170, 92, 48)); [e.f(kreis(x, y, 20), CREME) for x, y in ((712, 396), (730, 424))]
    torte(e, form(840, 700, .52), 5, 2); e.f([(60, 690), (90, 520), (110, 430), (150, 430), (170, 520), (200, 690)], HIB); e.f([(70, 640), (190, 640), (200, 694), (60, 694)], mal(HIB, .6)); [e.f(kreis(a, b, 34), c) for a, b, c in ((560, 690, PAP), (620, 700, (120, 160, 70)), (590, 650, HIB))]; L.append(e); d = E(1.1, weg=lambda t: (0, -30 * ((t * .8) % 1), 1, 0, math.sin(math.pi * ((t * .8) % 1)) * .7)); [d.s([(x, 390), (x + 26, 330), (x - 14, 270), (x + 16, 200)], 15, CREME) for x in (310, 390, 470)]; L.append(d); return L
def s33():
    L = [hibis(.9, 69)]; L.append(licht(540, 380, 680, k=.5))
    for i, (x, y, b, h, c, d) in enumerate(((270, 760, 200, 210, SEE, PAP), (790, 760, 210, 230, PAP, HIB2), (540, 780, 150, 170, PALM, CREME), (400, 500, 150, 150, CREME, HIB), (690, 480, 130, 130, SEE2, PAP), (545, 330, 90, 90, PAP, SEE))): e = E(1.0 + .03 * i, mitte=(x, y), weg=lambda t, i=i: (0, -500 * (1 - weich((t - i * .11) / .22)), 1, .02 * math.sin(t * 4 + i), 1 if t >= i * .11 else 0)); geschenk(e, form(x, y, 1.0), b, h, c, d, i in (3, 4, 5, 2)); L.append(e)
    return L
def s34():
    L = [suedsee(1.0, 71)]; L.append(licht(540, 340, 680)); e = E(1.0, mitte=(300, 900), weg=wipp(.02, 2.6)); mann(e, form(280, 470, .92), 1, "zu", "froh", 0, (96, 60, 110), (92, 60, 40), HR, "kurz"); L.append(e); a = E(1.0, mitte=(820, 900), weg=wipp(.014, 2, 1)); annie(a, form(810, 480, .92), 1, "offen", "froh", -14); L.append(a)
    b = E(1.2, mitte=(540, 180), weg=auf(.1)); blase(b, 440, 170, "Entzückend!", 74, PAPIER, (-60, 130)); L.append(b); g = E(1.15, mitte=(500, 760), weg=lambda t: (0, 60 * (1 - weich((t - .9) / .3)), 1, 0, weich((t - .9) / .2))); f = form(545, 570, .52, dreh=.05); g.f(f([(-210, -200), (210, -200), (210, 220), (-210, 220)]), PAPIER, False); [g.f(f(kreis(0, y, 236, 34)), PAPIER2) for y in (-205, 225)]; ft(g, f, 0, -110, "Gedicht", 110, HIB2, fo=FK); x, y = f([(-150, -30)])[0]; boegen(g, x, y, 170, 26, 4, seed=4, w=5); L.append(g); return L
# Bedingungen
def s35():
    L = [nachtb(1.25, 73)]; L.append(licht(540, 460, 700, (255, 214, 150), .4)); e = E(1.0, mitte=(540, 600), weg=wipp(.008, 2)); f = form(540, 610, 1.0, dreh=-.02); blatt(e, f, 400, 520); ft(e, f, 0, -400, "Bedingungen", 104, HIB2); e.s(f([(-260, -326), (260, -326)]), 7, TINTE, False, False); L.append(e)
    for i in range(3): z = E(1.05, mitte=tuple(f([(-270, -190 + i * 190)])[0]), weg=auf(.25 + i * .25, .2, 1.6)); ft(z, f, -270, -190 + i * 190, "§", 170, HIB); x, y = f([(-170, -220 + i * 190)])[0]; boegen(z, x, y, 460, 60, 2, seed=i + 6, w=8); L.append(z)
    return L
def s36():
    L = [papaya(1.0, 75)]; L.append(licht(540, 400, 720)); e = E(1.0, mitte=(540, 1000), weg=wipp(.012, 2)); annie(e, form(540, 420, 1.05), 1, "offen", "froh", 0, SEE, HIB); L.append(e); V = seit("Annie soll", "Louisa"); g = E(1.15); g.f([(170, 820), (910, 820), (910, 1090), (170, 1090)], BRETT2, False); g.f([(186, 836), (894, 836), (894, 1074), (186, 1074)], CREME, False); g.text((540, 900), "Annie", FB(116), TINTE); L.append(g); q = E(1.2, mitte=(540, 1010), weg=auf(V, .25, 1.8)); q.text((540, 1010), "Louisa", FB(124), HIB); L.append(q); return L
def s37():
    L = [tuerk(.95, 77)]; L.append(licht(540, 420, 700)); e = E(1.0, mitte=(540, 560), weg=wipp(.02, 2)); f = form(540, 520, 1.25, dreh=-.05); kalender(e, f, alt=True); [e.s(f(q), 7, (120, 84, 60)) for q in ([(-216, 60), (-150, 90), (-170, 140), (-90, 170)], [(216, -60), (160, -20), (180, 40)], [(-60, 268), (-30, 200), (-60, 160)])]
    for x, y, a in ((-150, 110, .5), (130, -90, -.6)): g = form(*f([(x, y)])[0], 1.0, False, a); e.f(g([(-92, -30), (92, -30), (104, 0), (92, 30), (-92, 30), (-104, 0)]), (238, 178, 136), False); e.f(g([(-30, -30), (30, -30), (30, 30), (-30, 30)]), (250, 214, 180), False); [e.f(g(kreis(k, j, 4)), (190, 120, 90)) for k in (-14, 0, 14) for j in (-12, 12)]
    L.append(e); return L
def s38():
    L = [suedsee(1.05, 79)]; L.append(licht(540, 400, 720)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 4 * math.sin(t * 2), 1, -.03 + .02 * math.sin(t * 1.6), 1)); annie(e, form(540, 440, 1.08), 1, "zu", "froh", 0); L.append(e); g = E(1.15, mitte=(540, 1000), weg=lambda t: (0, 4 * math.sin(t * 2), 1, .02 * math.sin(t * 1.6), 1)); kalender(g, form(540, 960, .62, dreh=-.06), alt=True)
    for v in (-1, 1): arm(g, [(540 + v * 420, 1330), (540 + v * 340, 1120), (540 + v * 190, 1010)], 92, HIB); g.f(kreis(540 + v * 180, 990, 46), HA["h"]); [finger(g, [(540 + v * 180, 950 + i * 30), (540 + v * 100, 946 + i * 32)], 30, HA["h"]) for i in range(4)]
    L.append(g); z = E(1.3, mitte=(840, 260), weg=lambda t: (0, -30 * weich(t / 2), 1 + .06 * math.sin(t * 6), 0, weich(t / .3))); f = form(850, 270, 1.0); z.f(f([(0, 70), (-86, -10), (-76, -70), (-34, -84), (0, -46), (34, -84), (76, -70), (86, -10)]), HIB); L.append(z); return L
def s39():
    L = [hibis(.7, 81)]; L.append(licht(540, 400, 640, (255, 170, 120), .5)); e = E(1.0, mitte=(400, 1000), weg=lambda t: (0, 0, 1 + .02 * t, 0, 1)); stevenson(e, form(420, 530, 1.2), 1, "eng", "ernst", 8); L.append(e); h = E(1.2, mitte=(820, 1100), weg=lambda t: (0, 0, 1, .09 * math.sin(t * 7), 1)); arm(h, [(900, 1400), (860, 1160), (830, 900)], 120, SAMT); h.s([(836, 930), (830, 880)], 126, CREME, False, False); h.f([(770, 860), (764, 760), (800, 720), (880, 730), (894, 800), (884, 870)], HS["h"]); finger(h, [(800, 760), (796, 640), (800, 540)], 46, HS["h"]); [finger(h, [(850, 740 + i * 40), (786, 750 + i * 38)], 42, HS["h"]) for i in range(3)]; L.append(h); return L
def s40():
    L = [nachtb(1.1, 83)]; L.append(E(.1, True).schein(540, 480, 720, (255, 226, 160), .6)); b = E(.5); b.f(kreis(540, 560, 380, n=40), (250, 222, 160)); L.append(b); e = E(.8); K = (24, 24, 40); mann(e, form(540, 600, 1.15), 1, "zu", "ernst", 0, K, K, dict(h=K, s=K, t=K, l=K, b=K)); f = form(540, 600, 1.15); e.f(f(sp([(0, 80), (112, 20), (126, 150), (70, 290), (0, 310)])), K); L.append(e)
    q = E(1.0, mitte=(540, 560), weg=lambda t: (0, 0, 1 + .05 * math.sin(t * 5), 0, 1)); q.text((540, 580), "?", FB(400), PAP); L.append(q)
    for v in (-1, 1): c = E(1.2, mitte=(540, 700), weg=lambda t, v=v: (v * 90 * weich(t / 1.6), 0, 1, 0, 1)); x = 540 + v * 260; p = c.f([(x, -60), (540 + v * 760, -60), (540 + v * 760, 2000), (x + v * 40, 2000), (x + v * 90, 900)], HIB, False); [c.in_(p, [(x + v * (60 + i * 110), -60), (x + v * (100 + i * 110), -60), (x + v * (120 + i * 110), 2000), (x + v * (80 + i * 110), 2000)], HIB2, False) for i in range(5)]; L.append(c)
    return L
# Drittes Zitat
def s41():
    L = [tuerk(1.0, 85)]; L.append(licht(540, 340, 660)); e = E(.9); f = form(540, 440, 1.0); urkunde(e, form(300, 420, .74, dreh=-.08), "Schenkung", 4, False); L.append(e); d = E(1.0, mitte=(300, 420), weg=auf(.5, .18, 1.6)); [d.s([(70, 420 - v * 260), (530, 420 + v * 260)], 34, HIB, False, False) for v in (-1, 1)]; L.append(d)
    g = E(1.2, mitte=(760, 700), weg=lambda t: (-420 * (1 - weich((t - .9) / .7)), 0, 1, 0, 1)); geschenk(g, form(770, 720, .95), 190, 220); L.append(g); return L
def s42():
    L = [hibis(.95, 87)]; f_ = E(.4, mitte=(540, 200), weg=wipp(.01, 1.4)); [kasten(f_, -60, 60 + i * 92, 1140, 60 + i * 92 + 46, CREME) for i in range(9)]; kasten(f_, -60, 60, 430, 420, SEE2); [stern(f_, x, y, 34, CREME) for x in (40, 140, 240, 340) for y in (120, 220, 320)]; L.append(f_); L.append(E(.1, True).schein(560, 380, 640, (255, 220, 160), .3)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 2), 1)); praesident(e, form(540, 450, 1.0), 1, "gross", "froh"); L.append(e); konfetti(L, 9, 18); return L
def s43():
    L = [grund((112, 136, 168), (66, 62, 96), 89, .36)]; L.append(licht(540, 420, 660, k=.4)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 10 * weich(t / 1.0), 1, -.03, 1)); f = form(540, 580, 1.2); praesident(e, f, 1, "offen", "ernst"); L.append(e); g = E(1.2, mitte=(540, 1000), weg=lambda t: (900 * weich((t - .3) / .6), -60 * weich((t - .3) / .6), 1, .2 * weich((t - .3) / .6), 1)); geschenk(g, form(540, 1110, .72), 180, 190); L.append(g); return L
def s44():
    L = [papaya(1.0, 91)]; L.append(licht(540, 420, 720)); e = E(1.0); f = form(540, 600, 1.0, dreh=-.03); blatt(e, f, 420, 480); ft(e, f, 0, -330, "Name", 80, HIB2); e.s(f([(-330, 60), (330, 60)]), 7, TINTE, False, False); L.append(e)
    for i, (t_, x) in enumerate((("Annie", -270), ("Louisa", -10), ("Ide", 240))): z = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .1 - i * .3) / .25))); ft(z, f, x, 6, t_, 108, HIB if i == 1 else TINTE, fo=FK); L.append(z)
    h = E(1.2, mitte=(700, 800), weg=lambda t: (-190 + 400 * weich(t / 1.5), 10 * math.sin(t * 12), 1, 0, 1)); schreibhand(h, 560, 640, HIB, HA); L.append(h); return L
def s45():
    L = [hibis(.75, 93)]; L.append(licht(540, 420, 720, k=.5)); X_ = ((190, 500, .72, "kind", "froh", HIB, .0), (540, 520, .76, "frau", "froh", SEE, .3), (890, 500, .72, "alt", "froh", (110, 84, 130), .6))
    for i, (x, y, s, a, m, c, d) in enumerate(X_): e = E(.9 + .1 * (i == 1), mitte=(x, 900), weg=lambda t, d=d: (0, 50 * (1 - weich((t - d) / .3)), 1, 0, weich((t - d) / .2))); annie(e, form(x, y, s), 1, "offen", m, 0, c, art=a); L.append(e)
    for x, y, s, a, m, c, d in X_: e = E(1.2, mitte=(x, 930), weg=lambda t, d=d: (0, 50 * (1 - weich((t - d) / .3)), 1, 0, weich((t - d) / .2))); f = form(x, 930, 1.0); e.f(f([(-135, -56), (135, -56), (135, 56), (-135, 56)]), OCKER, False); e.f(f([(-124, -45), (124, -45), (124, 45), (-124, 45)]), CREME, False); ft(e, f, 0, 0, "Louisa", 76, HIB2); L.append(e)
    return L
def s46():
    L = [suedsee(.95, 95)]; b = E(.3); sonne(b, 830, 230, 90); meer(b, 620); L.append(b); L.append(licht(830, 230, 640, k=.5)); s = E(.7, mitte=(300, 640), weg=lambda t: (50 * t, 6 * math.sin(t * 2), 1, .02 * math.sin(t * 1.7), 1)); s.f([(60, 600), (560, 580), (500, 690), (110, 690)], (44, 46, 66), False); kasten(s, 180, 530, 430, 596, CREME); s.f([(280, 540), (340, 540), (334, 380), (286, 380)], HIB, False); [s.s([(x, 600), (x, 330)], 9, (44, 46, 66), False, False) for x in (150, 470)]; [s.f(kreis(290 - i * 46, 340 - i * 30, 34 + i * 12), mal((226, 222, 216), 1 - i * .1)) for i in range(4)]; L.append(s)
    e = E(1.2, mitte=(560, 880), weg=lambda t: (0, 6 * math.sin(t * 2), 1, .025 * math.sin(t * 1.6), 1)); f = form(560, 880, 1.0, dreh=.05); e.f(f([(-340, -190), (356, -190), (356, 216), (-340, 216)]), (60, 34, 44), False); p = e.f(f([(-350, -200), (350, -200), (350, 200), (-350, 200)]), PAPIER, False); ft(e, f, 40, 20, "An Annie", 120, TINTE, fo=FK); e.s(f([(-150, 90), (230, 90)]), 6, PAPIER2, False, False); siegel(e, form(*f([(-250, -60)])[0], .62)); e.f(f([(230, -170), (326, -170), (326, -60), (230, -60)]), SEE, False); L.append(e); return L
def s47():
    L = [papaya(.85, 97)]; w = E(.4); [w.f([(x, 0), (x + 90, 0), (x + 90, 1300), (x, 1300)], mal(CREME, .8), False) for x in (60, 930)]; L.append(w); p = E(.5, mitte=(540, 1100), weg=wipp(.01, 1.2)); palme(p, 220, 1240, 1.4, -.06); palme(p, 880, 1240, 1.3, .06); L.append(p); L.append(licht(540, 400, 720, k=.5)); e = E(1.0, mitte=(540, 1000), weg=wipp(.01, 2)); ide(e, form(540, 500, 1.18), 1, "offen", "ernst", 0, robe=True); L.append(e)
    d = E(1.15); kasten(d, 60, 960, 1020, 2000, BRETT); kasten(d, 30, 930, 1050, 976, mal(BRETT, 1.3)); d.text((540, 1050), "OBERSTER RICHTER", FB(64), PAP); L.append(d); h = E(1.25, mitte=(980, 960), weg=lambda t: (0, 0, 1, .38 * abs(math.cos(t * 3.0)) ** 3 * (t < 2.2), 1)); h.s([(940, 900), (700, 880)], 30, BRETT2, False, False); h.f([(630, 780), (750, 770), (756, 950), (636, 954)], mal(BRETT, .8), False); [kasten(h, 630, y, 756, y + 18, OCKER) for y in (790, 920)]; arm(h, [(1140, 1130), (1060, 1000), (980, 910)], 104, (34, 34, 48)); h.f(kreis(950, 896, 54), HI["h"]); [finger(h, [(960, 870 + i * 28), (900, 872 + i * 28)], 28, HI["h"]) for i in range(3)]; L.append(h); return L
# Abschied
def s48():
    L = [abend(1.0)]; L.append(licht(300, 640, 760, (255, 190, 110), .6)); b = E(.3); sonne(b, 300, 690, 130, (255, 206, 120)); meer(b, 740, (120, 80, 120)); [b.s([(300 - w_, 770 + i * 40), (300 + w_, 770 + i * 40)], 13, (255, 200, 120)) for i, w_ in enumerate((120, 90, 110, 70))]; L.append(b); K = (52, 32, 50); v = E(.8); kasten(v, -60, 980, 1140, 2000, K); [kasten(v, x, -20, x + 40, 1000, K) for x in (60, 980)]; kasten(v, -60, -20, 1140, 60, K); kasten(v, 60, 860, 340, 880, K); [kasten(v, x, 870, x + 12, 990, K) for x in range(80, 340, 50)]; L.append(v)
    e = E(1.0, mitte=(640, 1080), weg=lambda t: (0, 0, 1, .035 * math.exp(-t * .5) * math.sin(t * 2.4), 1)); C = (120, 70, 54); [e.s(q, 30, C, True, False) for q in ([(500, 1060), (520, 850), (470, 560)], [(790, 1060), (780, 850), (740, 560)], [(500, 850), (800, 850)], [(470, 570), (740, 570)], [(480, 660), (750, 660)], [(490, 750), (760, 750)])]; e.s([(430, 1050), (640, 1100), (880, 1050)], 26, C, True, False); p = e.f([(520, 560), (640, 530), (770, 560), (790, 700), (740, 850), (640, 870), (540, 840), (510, 700)], SAMT); e.in_(p, [(660, 500), (820, 500), (820, 880), (680, 880)], mal(SAMT, .6)); e.s([(560, 570), (600, 700), (570, 840)], 12, mal(SAMT, 1.5)); L.append(e); return L
def s49():
    L = [abend(.8, 101)]; L.append(licht(760, 420, 700, (255, 200, 120), .45)); b = E(.3); b.f([(-60, 1000), (400, 860), (1140, 560), (1140, 2000), (-60, 2000)], (92, 66, 104), False); L.append(b); K = (34, 24, 42); h = E(.8); h.f([(-60, 1090), (540, 1000), (1140, 900), (1140, 2000), (-60, 2000)], K, False); L.append(h)
    g = E(1.0, mitte=(540, 900), weg=lambda t: (-40 + 26 * t, 12 - 4 * t + 5 * abs(math.sin(t * 3)), 1, 0, 1)); 
    f = form(520, 632, 1.0, dreh=-.147); p = g.f(f([(-370, -80), (370, -80), (400, 6), (-400, 6)]), (150, 90, 62), False); g.in_(p, f([(-420, -26), (420, -26), (420, 20), (-420, 20)]), (104, 58, 48), False); [bluete(g, *f([(x, -96 - 14 * (i % 2))])[0], 48, (HIB, CREME, PAP)[i % 3], i) for i, x in enumerate(range(-320, 330, 80))]
    for i, x in enumerate((230, 420, 610, 800)): traeger(g, x, 1050 - i * 28, .62, (92, 58, 50), (HIB, PAP2, SEE, HIB)[i], .8 if i % 2 else .55)
    L.append(g); return L
def s50():
    L = [abend(1.1, 103)]; b = E(.3); sonne(b, 300, 560, 110, (255, 216, 130)); meer(b, 620, (90, 96, 150)); [b.f(kreis(x, 640, w_, 14), (60, 60, 96)) for x, w_ in ((880, 120), (700, 60))]; L.append(b); L.append(licht(300, 560, 700, (255, 200, 120), .5)); e = E(1.0); p = e.f([(-60, 1010), (200, 960), (460, 840), (800, 800), (1140, 850), (1140, 2000), (-60, 2000)], PALM2); e.rillen(p, 1.2, 60, 10, mal(PALM2, .5), 0, .5, 3); G_ = (232, 222, 208); q = e.f([(500, 900), (560, 700), (860, 700), (920, 900)], G_, False); e.in_(q, [(730, 660), (960, 660), (960, 920), (770, 920)], mal(G_, .62), False); q = e.f([(450, 960), (450, 890), (970, 890), (970, 960)], mal(G_, .9), False); e.in_(q, [(760, 860), (1000, 860), (1000, 980), (760, 980)], mal(G_, .55), False); e.text((650, 800), "R. L. S.", FB(58), TINTE); [bluete(e, x, y, 44, c, x) for x, y, c in ((480, 980, HIB), (570, 1000, PAP), (820, 990, CREME), (910, 970, HIB))]; L.append(e); p = E(1.1, mitte=(1080, 100), weg=wipp(.02, 1.3)); blaetter(p, -1); L.append(p); return L
def s51():
    L = [papaya(1.1, 105)]; L.append(licht(540, 520, 760, k=.6)); s = E(.4, mitte=(540, 560), weg=lambda t: (0, 0, 1, .16 * t, 1)); [s.f([(540, 560), (540 + 1300 * math.cos(a), 560 + 1300 * math.sin(a)), (540 + 1300 * math.cos(a + .2), 560 + 1300 * math.sin(a + .2))], (255, 224, 150), False) for a in np.arange(0, 6.28, .4488)]; L.append(s); e = E(1.0, mitte=(540, 580), weg=lambda t: (0, 0, .9 + .1 * weich(t / .3) + .015 * math.sin(t * 4), .03 * math.sin(t * 2), 1)); kalender(e, form(540, 590, 1.4)); L.append(e); return L
def paar(L, a, b, ca, cb, sa=.96, sb=.9, ya=500, yb=560, kb=None):
    e = E(1.0, mitte=(280, 1000), weg=wipp(.014, 2)); annie(e, form(270, ya, sa), 1, "offen", "froh", 14, ca, art=a); L.append(e); g = E(1.02, mitte=(810, 1000), weg=wipp(.014, 2.2, 1)); (kb or (lambda g: annie(g, form(820, yb, sb), 1, "offen", "froh", -14, cb, SEE, art=b)))(g); L.append(g); h = E(1.2, mitte=(540, 1080), weg=lambda t: (-90 + 180 * weich((t - .5) / .8), 6 * math.sin(t * 3), 1, 0, 1)); geschenk(h, form(540, 1100, .74), 170, 180); L.append(h)
def s52():
    L = [suedsee(1.0, 107)]; L.append(licht(540, 400, 720)); paar(L, "alt", "frau", (110, 84, 130), PALM); return L
def s53():
    def enkelin(g): f = form(820, 660, .84); kind(g, 820, 660, .84, HA, (92, 56, 40), PAP, False, True, "lach", -8); g.f(f([(-60, -210), (-10, -190), (-60, -150)]), HIB, False); g.f(f([(40, -210), (-10, -190), (40, -150)]), HIB, False)
    L = [hibis(.95, 109)]; L.append(licht(540, 420, 720, k=.55)); paar(L, "alt", "", PALM, None, kb=enkelin); return L
def s54():
    L = [nachtb(1.2, 111)]; b = E(.3); kasten(b, -60, 960, 1140, 2000, (84, 50, 52)); L.append(b); L.append(licht(760, 420, 700, (255, 214, 150), .5)); t_ = E(.6); tanne(t_, form(850, 1010, 1.0)); L.append(t_); e = E(1.0, mitte=(400, 1000), weg=wipp(.016, 2)); f = form(400, 540, 1.1); kind(e, 400, 540, 1.1, HA, (150, 92, 50), (96, 150, 110), False, False, "traurig"); p = e.f(f([(-156, -90), (-110, -210), (0, -290), (110, -270), (230, -160), (242, -60), (190, -120), (156, -90), (0, -130)]), HIB); e.in_(p, f([(60, -320), (50, 0), (300, 0), (300, -320)]), HIB2); e.s(f([(-160, -92), (0, -136), (160, -92)]), 56 * f.s, CREME, True, False); e.f(f(kreis(228, -40, 40)), CREME); L.append(e)
    li = E(1.2, True, flacker=.3); g = E(1.15); torte(g, form(420, 1110, .62), 1, 1, licht_=li); L.append(g); L.append(li); return L
def s55():
    L = [tuerk(1.1, 113)]; L.append(licht(540, 480, 720)); h = E(1.0, mitte=(540, 1200), weg=wipp(.01, 2)); h.f([(300, 700), (240, 900), (260, 2000), (860, 2000), (850, 900), (780, 760)], HA["s"]); f = form(540, 580, 1.0); h.f(f([(-250, -440), (-220, -480), (220, -480), (250, -440), (250, 440), (220, 480), (-220, 480), (-250, 440)]), TINTE, False); h.f(f([(-226, -420), (226, -420), (226, 420), (-226, 420)]), (222, 240, 236), False); h.f(f(kreis(0, -450, 9)), (90, 90, 110)); [finger(h, [(840, 700 + i * 90), (776, 706 + i * 90)], 62, HA["h"]) for i in range(4)]; h.s([(250, 1000), (262, 820), (300, 700)], 76, HA["h"], True, False); L.append(h)
    g = E(1.1, mitte=(540, 600), weg=lambda t: (0, 480 * (1 - weich((t - .3) / .35)) - 900 * weich((t - 1.0) / .5) * (t > 9), 1, 0, 1 if t > .3 else 0)); g.f([(350, 300), (730, 300), (750, 330), (750, 800), (690, 800), (720, 860), (640, 800), (350, 800), (330, 770), (330, 330)], PAP, False); geschenk(g, form(540, 740, .82), 150, 170); g.text((540, 372), "Für dich!", FB(74), TINTE); L.append(g); return L
def s56():
    L = [suedsee(1.05, 115)]; b = E(.3); meer(b, 900); L.append(b); L.append(licht(540, 620, 760, k=.5)); p = E(.7, mitte=(60, 1200), weg=wipp(.012, 1.3)); palme(p, 40, 1240, 1.3, .06); palme(p, 1050, 1240, 1.25, -.06); L.append(p); e = E(1.0, mitte=(540, 420), weg=lambda t: (0, 0, 1, .035 * math.sin(t * 1.8), 1)); f = form(540, 740, 1.0); kalender(e, f, "HEUTE", "?", SEE); e.s(f([(-226, 226), (226, 226)]), 40, HIB, False, False); [e.f(f([(0, 226), (v * 60, 156), (v * 130, 164), (v * 124, 262), (v * 50, 278)]), HIB if v < 0 else mal(HIB, .75)) for v in (-1, 1)]; e.f(f(kreis(0, 224, 28)), mal(HIB, 1.15)); L.append(e); konfetti(L, 11, 18, 120); return L


PLAN = [("s01", None, "staub", ""), ("s02", "Der Schriftsteller Robert", "gold", "tinte"), ("s03", "mit Urkunde", "", "hart"), ("s04", "und zwei Zeugen", "", "hart"), ("s05", "Du kennst ihn", "", "hart"), ("s06", "denn er hat die Schatzinsel", "staub", "hart"), ("s07", "und auch Doktor", "nebel", "schlag"),
        ("s08", "Im Jahr", "staub", "tinte"), ("s09", "einer Inselgruppe", "", "hart"), ("s10", "Er hat seit", "nebel", "blende"), ("s11", "und die Wärme", "gold", "hart"), ("s12", "Dort freundet", "staub", "hart"), ("s13", "Der erzählt", "", "hart"), ("s14", "Sie ist vierzehn", "", "blende"), ("s15", "denn sie wurde", "gold", "hart"), ("s16", "Andere Kinder", "", "hart"), ("s17", "Annie nur", "schnee", "blende"),
        ("s18", "Stevenson findet", "glut", "schlag"), ("s19", "Zum Glück", "staub", "hart"), ("s20", "und ist zugelassener", "", "hart"), ("s21", "Deshalb löst", "staub", "tinte"), ("s22", "Er setzt", "", "hart"), ("s23", "Darin erklärt", "", "hart"), ("s24", "Ich habe ein Alter", "staub", "hart"), ("s25", "das wir lieber", "", "hart"), ("s26", "und habe für", "", "hart"), ("s27", "Da ist er", "funken", "hart"),
        ("s28", "Annie bekommt", "", "tinte"), ("s29", "mit allen Rechten", "gold", "hart"), ("s30", "steht in der", "", "hart"), ("s31", "Durch das Tragen", "gold", "hart"), ("s32", "das Essen", "", "hart"), ("s33", "und den Empfang", "", "hart"), ("s34", "Komplimenten und", "", "hart"),
        ("s35", "Es gibt aber", "", "blende"), ("s36", "Annie soll", "staub", "hart"), ("s37", "Außerdem soll", "", "hart"), ("s38", "maßvoll und", "gold", "hart"), ("s39", "Und falls", "glut", "hart"), ("s40", "weiß Stevenson", "staub", "hart"), ("s41", "Dann übertrage", "", "hart"), ("s42", "auf den jeweiligen", "", "schlag"),
        ("s43", "So weit kommt", "", "hart"), ("s44", "Annie nimmt", "", "hart"), ("s45", "behält ihn", "gold", "hart"), ("s46", "Stevenson schreibt", "staub", "hart"), ("s47", "Der muss", "", "hart"), ("s48", "Drei Jahre nach", "gold", "blende"), ("s49", "Die Samoaner", "gold", "blende"), ("s50", "auf einen Berg", "staub", "blende"),
        ("s51", "Sein Geburtstag aber", "", "tinte"), ("s52", "Annie gibt", "gold", "hart"), ("s53", "und die vererbt", "gold", "hart"), ("s54", "Kennst du", "schnee", "tinte"), ("s55", "Dann schick", "", "hart"), ("s56", "du ja noch", "", "hart")]
ZITATE = [("Ich habe ein Alter", "mehr", "Robert Louis Stevenson", "Schenkungsurkunde, Samoa 1891"), ("Durch das Tragen", "Gedichten", "Robert Louis Stevenson", "Schenkungsurkunde, Samoa 1891"), ("Dann übertrage", "Staaten", "Robert Louis Stevenson", "Schenkungsurkunde, Samoa 1891")]
TITEL = ("s02", [("R. L. STEVENSON", 206, "GARABD.TTF", 100, 6, False), ("SAMOA 1891", 304, "GARABD.TTF", 50, 9, False)]); SCHLUSS = [("Ein Tag", 196, "GARAIT.TTF", 88, 0, False), ("zu verschenken", 292, "GARAIT.TTF", 88, 0, False)]
ZEITEN = {}; STOESSE = [("mit Urkunde", 1, 0)]; ERSETZEN = {"achtzehnhunderteinundneunzig": "1891"}; STICH = (1.03, 1.0, .96)
