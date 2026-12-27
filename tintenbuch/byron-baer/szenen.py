"""Lord Byron und der Bär: Flaschengrün, Bärenbraun und Rosenrot. Eigene Figuren: Byron, Bär (von vorn, laufend, schlafend, als Gelehrter), Boatswain (von vorn, im Lauf), Gelehrte, Shelley, Hobhouse, Steinmetz; Pferde, Affen, Katzen, Adler, Krähe, Falke, Pfauen, Perlhühner, Kranich; College, Abtei, Palazzo, Kirche, Grabmal."""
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
def byron(e, f, seite=1, augen="offen", mund="froh", blickx=0, koerper=True, farbe=KUTTE):
    """Lord Byron: dunkle Locken in die Stirn, blass, offener Kragen"""
    H_ = (62, 40, 36)
    if koerper: hals(e, f, HE); rock(e, f, farbe, seite)
    locken(e, f, H_, 3, 40, seite, 1); kopf(e, f, HE, seite, augen, mund, blickx, .96)
    for i, (x, y, r) in enumerate(((-88, -138, 38), (-44, -152, 40), (6, -156, 42), (54, -150, 38), (94, -126, 34), (-20, -118, 26), (30, -114, 24), (-108, -92, 28), (110, -84, 26))): e.f(f(kreis(x, y, r)), mal(H_, .55) if x * seite > 50 else H_); e.s(f([(x - r * .5, y + r * .2), (x, y - r * .4), (x + r * .5, y + r * .2)]), 6 * f.s, mal(H_, 1.75) if x * seite <= 50 else H_)
def hut_doktor(e, f, col=(36, 34, 48)):
    e.f(f([(-116, -200), (116, -200), (126, -84), (0, -104), (-126, -84)]), mal(col, .8), False); e.f(f([(-214, -212), (0, -290), (214, -212), (0, -146)]), col, False); e.s(f([(-214, -212), (0, -146), (214, -212)]), 8 * f.s, mal(col, 2.1), False, False); e.s(f([(0, -216), (150, -196), (172, -100)]), 9 * f.s, OCKER, False, False); e.f(f([(158, -110), (186, -110), (194, -40), (150, -40)]), OCKER, False)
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


# ── Bär ──
def zotteln(e, p, n, l, w, col, seed=1, mitte=None):
    """Fellspitzen am Rand einer Form"""
    r = np.random.default_rng(seed); p = np.asarray(p); c = p.mean(0) if mitte is None else np.array(mitte)
    for i in np.linspace(0, len(p) - 1, n).astype(int): d = p[i] - c; d = d / (np.hypot(*d) + 1e-6); d = d * .8 + np.array([0, .6]); a = p[i] - d * l * .6; e.f([a + (-d[1] * w, d[0] * w), p[i] + d * l * r.uniform(.5, 1), a + (d[1] * w, -d[0] * w)], col, False)
def baer(e, f, seite=1, augen="offen", mund="ernst", koerper=True, blickx=0, B=BAER, D=BAER2):
    """Bär von vorn, Kopfmitte (0, 0)"""
    s = f.s
    if koerper:
        p = e.f(f([(-150, 90), (-300, 190), (-410, 380), (-460, 700), (-470, 1500), (470, 1500), (460, 700), (410, 380), (300, 190), (150, 90)]), B); zotteln(e, p, 40, 54 * s, 20 * s, B, 2)
        e.in_(p, f([(seite * 110, 60), (seite * 190, 420), (seite * 120, 1500), (seite * 700, 1500), (seite * 700, 60)]), mal(B, .6)); e.in_(p, f([(seite * 290, 60), (seite * 320, 500), (seite * 270, 1500), (seite * 700, 1500), (seite * 700, 60)]), D)
        r = np.random.default_rng(4); [e.s(f([(x, y), (x + 6, y + 34), (x - 4, y + 66)]), 9 * s, mal(B, .55) if x * seite < 130 else mal(D, .5)) for x, y in zip(r.uniform(-400, 400, 46), r.uniform(260, 900, 46))]
    for v in (-1, 1): e.f(f(kreis(v * 146, -146, 66, 62)), B if v != seite else mal(B, .6)); e.f(f(kreis(v * 142, -136, 38, 36)), D)
    p = e.f(f(sp([(0, -196), (90, -188), (168, -122), (204, -10), (200, 90), (150, 172), (70, 216), (0, 222)])), B); zotteln(e, p, 34, 40 * s, 17 * s, B, 3)
    e.in_(p, f([(seite * 70, -260), (seite * 96, -60), (seite * 80, 80), (seite * 110, 280), (seite * 300, 280), (seite * 300, -260)]), mal(B, .6)); e.in_(p, f([(seite * 146, -260), (seite * 158, 0), (seite * 130, 280), (seite * 300, 280), (seite * 300, -260)]), D)
    for x, y in ((-120, -70), (-150, 10), (-140, 80), (-60, -140), (-24, -160), (24, -160), (60, -140), (0, -110), (-30, -90), (30, -90), (120, -80), (150, 20)): e.s(f([(x, y), (x * 1.04, y + 20), (x * 1.02, y + 44)]), 9 * s, D)
    m = e.f(f(sp([(0, -14), (56, 6), (104, 76), (100, 150), (52, 204), (0, 210)])), BAERM); e.in_(m, f([(seite * 40, -40), (seite * 56, 260), (seite * 200, 260), (seite * 200, -40)]), mal(BAERM, .66))
    if mund == "auf": q = e.f(f([(-60, 134), (0, 122), (60, 134), (46, 196), (0, 214), (-46, 196)]), (54, 14, 22)); e.in_(q, f([(-40, 176), (40, 176), (40, 230), (-40, 230)]), ROSE); [e.f(f([(v * 34, 128), (v * 48, 130), (v * 40, 158)]), FELLW, False) for v in (-1, 1)]
    else: e.s(f([(0, 90), (0, 134)]), 9 * s, SCHWARZ, False, False); e.s(f([(-66, 142 if mund != "froh" else 122), (-34, 156), (0, 134), (34, 156), (66, 142 if mund != "froh" else 122)]), 11 * s, SCHWARZ)
    [e.f(f(kreis(v * x, y, 4)), D) for v in (-1, 1) for x, y in ((54, 100), (70, 118), (46, 124))]
    e.f(f(sp([(0, 14), (40, 16), (56, 40), (30, 78), (0, 92)])), SCHWARZ); e.f(f([(-36, 26), (-8, 22), (-12, 38), (-32, 42)]), (128, 120, 126))
    for v in (-1, 1):
        a = v * 82
        if augen == "zu": e.s(f([(a - 28, -36), (a, -22), (a + 28, -36)]), 11 * s, SCHWARZ)
        else: e.f(f(kreis(a, -36, 32, 28)), D); e.f(f(kreis(a, -36, 23, 21)), (214, 144, 60)); e.f(f(kreis(a + blickx, -36, 14, 16)), SCHWARZ); e.f(f(kreis(a - 6 + blickx, -43, 5)), (255, 255, 250))
        e.s(f([(v * 36, -66), (v * 80, -82 + (10 if augen != "eng" else 22)), (v * 128, -62)]), 15 * s, D)
def baerlauf(e, x, y, s=1.0, flip=False, gang=1.0, B=BAER, D=BAER2):
    """Bär von der Seite, Pfoten (0, 0), Blick nach rechts"""
    f = form(x, y, s, flip)
    for a, k in (([(-190, -190), (-120 - 50 * gang, -90), (-130 - 40 * gang, -10)], .5), ([(190, -200), (150 - 40 * gang, -90), (150 - 40 * gang, -10)], .5), ([(-230, -190), (-250 + 40 * gang, -90), (-220 + 50 * gang, -10)], .95), ([(210, -210), (230 + 40 * gang, -90), (260 + 40 * gang, -10)], .95)): e.s(f(a), 112 * s, mal(B, k), True, False); q = f(a[-1:])[0]; e.f(form(q[0], q[1], s, flip)([(-60, -44), (50, -44), (90, 0), (84, 20), (-60, 20)]), mal(B, k * .9))
    p = e.f(f([(-330, -170), (-336, -300), (-250, -390), (-100, -410), (60, -410), (180, -460), (270, -410), (320, -300), (290, -170), (130, -130), (-120, -120), (-280, -110)]), B); zotteln(e, p, 40, 40 * s, 16 * s, B, 5); e.in_(p, f([(-400, -230), (0, -210), (340, -240), (340, -60), (-400, -60)]), mal(B, .55)); e.rillen(p, 1.2, 40 * s, 9 * s, D, 1, .6, 3)
    g = form(*f([(340, -340)])[0], s * 1.12, flip); e.f(g(kreis(-34, -96, 34)), D); q = e.f(g([(-100, -60), (-30, -112), (50, -84), (84, -32), (156, -8), (168, 34), (116, 70), (20, 84), (-90, 60)]), B); e.in_(q, g([(-110, 30), (20, 26), (180, 40), (180, 100), (-110, 100)]), mal(B, .55)); e.in_(q, g([(96, -40), (200, -20), (200, 90), (100, 80)]), BAERM); e.f(g(kreis(160, 2, 20, 17)), SCHWARZ); e.f(g(kreis(54, -36, 11)), SCHWARZ); e.f(g(kreis(51, -40, 4)), (255, 255, 250)); e.s(g([(150, 44), (110, 48), (80, 40)]), 7 * g.s, SCHWARZ); e.f(g(kreis(-46, -92, 26)), B)
def tatze(e, f, B=BAER, krallen=True):
    p = e.f(f([(-90, 60), (-100, -30), (-60, -84), (0, -96), (60, -84), (100, -30), (90, 60), (0, 90)]), B); e.in_(p, f([(20, -120), (30, 120), (140, 120), (140, -120)]), mal(B, .6)); [e.s(f([(x, -20), (x * 1.05, -70)]), 9 * f.s, BAER2) for x in (-34, 0, 34)]
    if krallen: [e.f(f([(x - 11, -72), (x + 11, -72), (x * 1.1, -118)]), PAPIER, False) for x in (-66, -24, 20, 62)]


# ── Hunde ──
BW = dict(f=FELL, w=FELLW, o=FELL)
def hund(e, f, seite=1, augen="offen", mund="zunge", koerper=True, blickx=0, C=BW, halsband=ROT):
    """Großer Hund von vorn, Kopfmitte (0, 0); Boatswain: schwarz mit weißer Blesse"""
    s = f.s; F_, W_ = C["f"], C["w"]; hell = mal(F_, 1.9) if sum(F_) < 160 else mal(F_, .6)
    if koerper:
        p = e.f(f([(-110, 110), (-230, 220), (-320, 420), (-350, 760), (-350, 1500), (350, 1500), (350, 760), (320, 420), (230, 220), (110, 110)]), F_); zotteln(e, p, 34, 50 * s, 19 * s, F_, 2); q = e.f(f([(-100, 170), (-150, 340), (-120, 620), (-60, 900), (0, 960), (60, 900), (120, 620), (150, 340), (100, 170)]), W_); zotteln(e, q, 20, 40 * s, 17 * s, W_, 5); e.in_(q, f([(seite * 30, 100), (seite * 50, 1000), (seite * 300, 1000), (seite * 300, 100)]), mal(W_, .66)); e.rillen(p, 1.35, 46 * s, 9 * s, hell, 0, .5, 6)
        if halsband: e.s(f([(-140, 196), (0, 250), (140, 196)]), 34 * s, halsband, True, False); e.f(f(kreis(0, 268, 27)), OCKER)
    p = e.f(f(sp([(0, -180), (84, -172), (142, -104), (152, -10), (132, 80), (96, 160), (46, 204), (0, 210)])), F_)
    e.rillen(p, 1.3, 26 * s, 7 * s, hell, 0, .4, 8)
    b = e.f(f(sp([(0, -176), (24, -166), (18, -70), (46, 0), (100, 52), (108, 130), (60, 196), (0, 206)])), W_); e.in_(b, f([(seite * 22, -200), (seite * 40, 0), (seite * 34, 240), (seite * 200, 240), (seite * 200, -200)]), mal(W_, .68))
    for v in (-1, 1): o = e.f(f([(v * x, y) for x, y in ((88, -150), (156, -146), (206, -40), (212, 80), (176, 142), (138, 80), (124, -20))]), C["o"]); e.s(f([(v * 98, -140), (v * 134, -20), (v * 160, 100)]), 9 * s, hell); e.rillen(o, 1.4, 22 * s, 6 * s, hell, 0, .5, 9)
    if mund == "zunge": q = e.f(f([(-62, 122), (0, 130), (62, 122), (48, 176), (0, 196), (-48, 176)]), (60, 16, 26)); z = e.f(f([(-34, 152), (34, 152), (42, 230), (22, 270), (-22, 270), (-42, 230)]), (224, 112, 118)); e.s(f([(0, 160), (0, 244)]), 6 * s, (170, 66, 80))
    e.s(f([(-88, 120), (-50, 140), (0, 116), (50, 140), (88, 120)]), 12 * s, SCHWARZ); e.s(f([(0, 80), (0, 120)]), 9 * s, SCHWARZ, False, False); [e.f(f(kreis(v * x, y, 4)), TINTE) for v in (-1, 1) for x, y in ((52, 96), (68, 108), (44, 112))]
    e.f(f(sp([(0, 24), (42, 26), (56, 52), (28, 86), (0, 96)])), SCHWARZ); e.f(f([(-36, 36), (-10, 32), (-14, 48), (-32, 52)]), (130, 124, 132))
    for v in (-1, 1):
        a = v * 72
        if augen == "zu": e.s(f([(a - 28, -30), (a, -14), (a + 28, -30)]), 11 * s, (180, 170, 170) if sum(F_) < 160 else SCHWARZ); continue
        e.f(f(kreis(a, -28, 33, 30)), (92, 78, 82) if sum(F_) < 160 else mal(F_, .4)); e.f(f(kreis(a, -28, 25, 24)), (196, 122, 52)); e.f(f(kreis(a + blickx, -26, 15, 17)), SCHWARZ); e.f(f(kreis(a - 7 + blickx, -35, 6)), (255, 255, 250))
        k = {"traurig": -20, "offen": 0}[augen]; e.s(f([(v * 38, -72 + k * 1.0), (v * 74, -80 + k * .2), (v * 110, -62 - k * .7)]), 13 * s, hell)
        if augen == "traurig": e.s(f([(a - 32, -46 - v * 6), (a, -54), (a + 32, -46 + v * 6)]), 13 * s, F_)
def hundseite(e, x, y, s=1.0, flip=False, gang=1.0, dreh=0.0, C=BW, kopfd=0.0, maul=True):
    """Hund von der Seite, Pfoten (0, 0), Blick nach rechts; gang 0 steht, 1 rennt"""
    f = form(x, y, s, flip, dreh); F_, W_ = C["f"], C["w"]; g_ = gang; hell = mal(F_, 1.9) if sum(F_) < 160 else mal(F_, .6)
    e.s(f([(-250, -290), (-350, -350), (-420, -450), (-400, -520)]), 74 * s, F_, True); e.s(f([(-390, -440), (-406, -500), (-396, -540)]), 50 * s, W_)
    for a, k in (([(-170, -210), (-150 - 120 * g_, -120), (-150 - 220 * g_, -20)], .6), ([(170, -220), (170 + 130 * g_, -130), (170 + 230 * g_, -50 * g_ - 14)], .6), ([(-210, -210), (-220 - 60 * g_, -110), (-210 - 130 * g_, -14)], 1), ([(200, -220), (210 + 60 * g_, -110), (210 + 150 * g_, -14)], 1)): e.s(f(a[:2] + [a[2]]), 76 * s, mal(F_, k if sum(F_) > 160 else 1), True, False); e.s(f([a[1], a[2]]), 60 * s, mal(W_, k), True, False); q = f(a[-1:])[0]; e.f(form(q[0], q[1], s, flip, dreh)([(-36, -30), (30, -30), (60, 4), (54, 18), (-36, 18)]), mal(W_, k))
    p = e.f(f([(-280, -200), (-290, -300), (-200, -350), (0, -346), (160, -380), (260, -330), (270, -220), (180, -150), (0, -170), (-160, -150)]), F_); zotteln(e, p, 36, 44 * s, 16 * s, F_, 5); e.in_(p, f([(-90, -400), (-30, -400), (-10, -100), (-120, -100)]), W_); e.in_(p, f([(180, -260), (300, -280), (300, -120), (150, -120)]), W_); e.rillen(p, .3, 40 * s, 8 * s, hell, 1, .5, 3)
    e.s(f([(210, -300), (270, -400)]), 130 * s, F_, True, False); g = form(*f([(310, -450)])[0], s * 1.1, flip, dreh + (-kopfd if flip else kopfd)); q = e.f(g([(-90, -30), (-60, -94), (10, -110), (62, -76), (90, -36), (164, -22), (176, 20), (140, 52), (40, 64), (-60, 60)]), F_); e.in_(q, g([(50, -50), (100, -40), (200, -40), (200, 90), (70, 80), (60, 10)]), W_)
    if maul: e.f(g([(150, 42), (80, 44), (60, 60), (90, 84), (136, 76)]), (60, 16, 26)); e.f(g([(80, 60), (130, 58), (130, 118), (104, 128)]), (224, 112, 118))
    e.f(g(kreis(168, -10, 18, 16)), SCHWARZ); e.f(g(kreis(56, -46, 12)), (196, 122, 52)); e.f(g(kreis(58, -46, 8)), SCHWARZ); e.f(g([(-70, -84), (-16, -90), (0, -20), (-14, 60), (-56, 70), (-88, 0)]), C["o"]); e.s(g([(-16, -80), (-4, -16), (-20, 56)]), 7 * g.s, hell); e.s(f([(212, -350), (262, -330), (300, -350)]), 24 * s, ROT, True, False)


# ── Der Zoo ──
def pferd(e, f, col=(126, 72, 46), maehne=(48, 30, 32), blesse=True):
    """Pferdekopf im Profil, Blick nach rechts"""
    s = f.s; p = e.f(f([(-330, 620), (-260, 260), (-170, 20), (-80, -150), (-20, -220), (40, -230), (110, -170), (170, -40), (232, 70), (240, 130), (200, 166), (150, 150), (90, 96), (30, 90), (20, 220), (90, 420), (150, 620)]), col)
    e.in_(p, f([(-340, 640), (-60, 200), (10, 60), (80, 60), (260, 150), (260, 700)]), mal(col, .58)); e.in_(p, f([(150, 60), (260, 40), (260, 200), (150, 180)]), mal(col, .62)); e.rillen(p, 1.0, 40 * s, 9 * s, mal(col, .45), 1, .6, 3)
    if blesse: e.in_(p, f([(60, -230), (130, -170), (190, -30), (240, 70), (200, 60), (130, -60)]), FELLW)
    e.f(f([(-40, -200), (-46, -310), (0, -330), (20, -220)]), col); e.f(f([(-28, -220), (-26, -286), (0, -300), (6, -226)]), mal(col, .5))
    for i, (x, y) in enumerate(((-20, -240), (-70, -190), (-120, -110), (-165, -20), (-205, 80), (-245, 190), (-280, 310), (-310, 430))): e.f(f([(x + 30, y - 10), (x - 40, y + 20), (x - 80, y + 130), (x - 20, y + 110), (x + 44, y + 60)]), maehne)
    e.f(f([(30, -200), (66, -170), (70, -90), (40, -120)]), maehne); e.f(f(kreis(74, -96, 25, 21)), SCHWARZ); e.f(f(kreis(68, -103, 7)), (255, 255, 250)); e.s(f([(44, -122), (76, -130), (104, -106)]), 9 * s, mal(col, .4)); e.f(f(kreis(212, 82, 14, 18)), SCHWARZ); e.s(f([(212, 142), (176, 130), (150, 124)]), 8 * s, SCHWARZ)
def affe(e, f, haengt=True, col=(120, 78, 50), mund="froh"):
    """Affe, hängt am rechten Arm: Griffpunkt (120, -420), Kopfmitte (0, 0)"""
    s = f.s; H_ = (232, 178, 138)
    e.s(f([(-30, 420), (-130, 500), (-190, 430), (-150, 370), (-110, 410)]), 26 * s, mal(col, .8), True, False)
    for v in (-1, 1): e.s(f([(v * 50, 380), (v * 120, 470), (v * 60, 560)]), 54 * s, mal(col, .8 if v > 0 else 1), True, False); e.f(f(kreis(v * 56, 572, 36, 24)), H_)
    p = e.f(f([(-80, 110), (-116, 260), (-90, 420), (0, 460), (90, 420), (116, 260), (80, 110)]), col); e.in_(p, f([(-60, 180), (-66, 380), (0, 430), (66, 380), (60, 180)]), mal(H_, .95)); e.in_(p, f([(60, 90), (60, 480), (180, 480), (180, 90)]), mal(col, .55))
    e.s(f([(70, 150), (160, -60), (150, -240), (120, -410)] if haengt else [(80, 150), (190, 260), (120, 360)]), 50 * s, mal(col, .8), True, False); e.f(f(kreis(120, -420, 34) if haengt else kreis(112, 366, 32)), H_); e.s(f([(-80, 150), (-190, 230), (-150, 80)]), 50 * s, col, True, False); e.f(f(kreis(-146, 66, 34)), H_)
    for v in (-1, 1): e.f(f(kreis(v * 126, 0, 46)), mal(col, .9)); e.f(f(kreis(v * 126, 2, 28)), H_)
    p = e.f(f(kreis(0, -14, 120, 118)), col); q = e.f(f([(0, -56), (44, -84), (88, -50), (86, 10), (74, 70), (40, 106), (0, 112), (-40, 106), (-74, 70), (-86, 10), (-88, -50), (-44, -84)]), H_); e.in_(q, f([(40, -100), (46, 130), (120, 130), (120, -100)]), mal(H_, .7))
    for v in (-1, 1): e.f(f(kreis(v * 40, -20, 27)), FELLW); e.f(f(kreis(v * 40 + 5, -18, 14)), SCHWARZ); e.f(f(kreis(v * 40, -24, 5)), (255, 255, 250)); e.s(f([(v * 14, -58), (v * 44, -66), (v * 72, -52)]), 10 * s, mal(col, .5)); e.f(f(kreis(v * 9, 26, 5)), TINTE)
    if mund == "froh": q = e.f(f([(-50, 52), (0, 60), (50, 52), (32, 90), (0, 100), (-32, 90)]), (60, 16, 26)); e.in_(q, f([(-50, 48), (50, 48), (44, 68), (-44, 68)]), FELLW)
    else: e.s(f([(-40, 72), (0, 64), (40, 72)]), 10 * s, TINTE)
def katze(e, f, C=(206, 124, 60), D=(112, 58, 40), auge=(200, 220, 110)):
    s = f.s; e.s(f([(130, 330), (270, 270), (260, 110), (200, 70)]), 48 * s, D, True, False); p = e.f(f([(-110, 50), (-156, 220), (-150, 380), (170, 380), (176, 220), (110, 50)]), C); e.in_(p, f([(50, 30), (50, 400), (260, 400), (260, 30)]), D); [e.f(f([(v * 66 - 40, 330), (v * 66 + 34, 330), (v * 66 + 40, 390), (v * 66 - 48, 390)]), mal(C, 1.14 if v < 0 else .72)) for v in (-1, 1)]; [e.s(f([(-150 + i * 6, 170 + i * 52), (-92, 186 + i * 50)]), 17 * s, D) for i in range(3)]
    for v in (-1, 1): e.f(f([(v * 40, -140), (v * 128, -262), (v * 146, -80)]), C if v < 0 else D, False); e.f(f([(v * 74, -146), (v * 118, -218), (v * 124, -106)]), ROSE, False)
    q = e.f(f([(-146, -56), (-116, -146), (0, -172), (116, -146), (146, -56), (106, 40), (0, 78), (-106, 40)]), C); e.in_(q, f([(60, -200), (70, 100), (200, 100), (200, -200)]), D); [e.s(f([(x, -168), (x * .9, -118)]), 15 * s, D) for x in (-40, 0, 40)]
    for v in (-1, 1): e.f(f(kreis(v * 60, -50, 37, 33)), SCHWARZ); e.f(f(kreis(v * 60, -50, 30, 26)), auge); e.f(f(kreis(v * 60, -50, 8, 23)), SCHWARZ); [e.s(f([(v * 40, 12 + i * 10), (v * 180, -2 + i * 24)]), 5 * s, PAPIER, False) for i in range(3)]
    e.f(f([(-17, -8), (17, -8), (0, 14)]), ROT, False); e.s(f([(-32, 30), (-14, 34), (0, 14), (14, 34), (32, 30)]), 8 * s, SCHWARZ)
def vogel(e, f, art="adler"):
    """Greifvogel oder Krähe auf der Stange, Krallen bei (0, 330), Kopf bei (40, -190)"""
    s = f.s; A, B_, K = dict(adler=((116, 70, 40), (62, 36, 30), (236, 180, 70)), kraehe=((40, 40, 54), (18, 18, 26), (84, 84, 96)), falke=((96, 112, 132), (46, 54, 72), (236, 190, 90)))[art]
    e.f(f([(-90, 160), (-190, 560), (-90, 590), (-10, 300)]), B_, False); [e.s(f([(-90 - i * 26, 260), (-120 - i * 26, 560)]), 8 * s, A, False) for i in range(3)]
    p = e.f(f([(-20, -190), (-110, -90), (-150, 80), (-90, 250), (20, 310), (100, 230), (130, 60), (100, -80), (70, -160)]), A if art != "falke" else (232, 214, 184)); e.in_(p, f([(-60, -220), (-20, -60), (-10, 340), (-300, 340), (-300, -220)]), A if art == "falke" else B_)
    w = e.f(f([(-40, -120), (-130, -60), (-190, 120), (-170, 330), (-70, 240), (20, 90), (20, -40)]), B_ if art != "falke" else A); e.rillen(w, 1.2, 40 * s, 13 * s, mal(A, 1.35), 0, .75, 3)
    if art == "falke": [e.s(f([(30 + (i % 2) * 30, -30 + i * 38), (56 + (i % 2) * 30, -22 + i * 38)]), 12 * s, B_) for i in range(7)]
    elif art == "adler": [e.s(f([(36 + (i % 2) * 34, -60 + i * 40), (46 + (i % 2) * 34, -20 + i * 40)]), 12 * s, mal(A, 1.5)) for i in range(7)]
    k = e.f(f([(-60, -160), (-66, -240), (0, -296), (74, -286), (112, -240), (108, -190), (60, -140)]), A if art != "adler" else (188, 126, 60)); e.rillen(k, .4, 26 * s, 7 * s, B_, 1, .5, 3)
    if art == "falke": e.in_(k, f([(40, -190), (120, -210), (120, -120), (30, -120)]), FELLW); e.s(f([(78, -220), (70, -160)]), 22 * s, B_)
    if art == "kraehe": e.f(f([(96, -266), (200, -230), (236, -204), (190, -196), (96, -196)]), K); e.s(f([(100, -224), (210, -210)]), 6 * s, SCHWARZ)
    else: e.f(f([(92, -274), (158, -272), (196, -226), (186, -166), (164, -204), (96, -196)]), K); e.f(f([(150, -272), (196, -226), (186, -166), (164, -210)]), mal(K, .45)); e.s(f([(100, -214), (156, -216)]), 6 * s, B_)
    e.f(f(kreis(66, -238, 21)), K if art != "kraehe" else (190, 190, 200)); e.f(f(kreis(69, -238, 12)), SCHWARZ); e.f(f(kreis(64, -243, 4)), (255, 255, 250)); e.s(f([(30, -262), (70, -266), (104, -246)]), 12 * s, B_)
    for v in (0, 1): [e.s(f([(-10 + v * 60, 290), (-26 + v * 60 + i * 20, 330), (-26 + v * 60 + i * 20, 362)]), 15 * s, (222, 170, 70) if art != "kraehe" else (70, 70, 80), True, False) for i in range(3)]
def pfau(e, f, offen=True, flip=1):
    s = f.s; G_, B_ = (36, 116, 92), (30, 78, 158)
    if offen:
        for R_, n, c in ((420, 17, G_), (330, 14, mal(G_, .72)), (240, 11, mal(G_, 1.25))):
            for a in np.linspace(math.pi * 1.02, math.pi * 1.98, n):
                d = np.array([math.cos(a), math.sin(a)]); q = np.array([-d[1], d[0]]); b = d * R_; e.f(f([b * .1, b * .7 + q * 40, b + q * 30, b * 1.08, b - q * 30, b * .7 - q * 40]), c); e.f(f(kreis(b[0], b[1], 25)), OCKER); e.f(f(kreis(b[0], b[1], 16)), (40, 150, 170)); e.f(f(kreis(b[0], b[1] + 2, 9)), (22, 30, 84))
    for v in (-1, 1): e.s(f([(v * 26, 170), (v * 30, 300)]), 13 * s, (170, 130, 80), False, False); e.s(f([(v * 30 - 22, 304), (v * 30, 292), (v * 30 + 26, 304)]), 10 * s, (170, 130, 80))
    p = e.f(f([(-60, 180), (-84, 80), (-46, -40), (-32, -150), (-36, -210), (0, -240), (36, -210), (32, -150), (46, -40), (84, 80), (60, 180), (0, 206)]), B_); e.in_(p, f([(14, -260), (20, 220), (120, 220), (120, -260)]), mal(B_, .55)); e.rillen(p, 1.5, 22 * s, 7 * s, (70, 160, 200), 0, .5, 3)
    [(e.s(f([(x * .3, -232), (x, -290)]), 5 * s, (70, 160, 200), False, False), e.f(f(kreis(x, -296, 9)), (70, 160, 200))) for x in (-34, -12, 12, 34)]; [(e.f(f(kreis(v * 17, -198, 11)), FELLW), e.f(f(kreis(v * 17, -198, 6)), SCHWARZ)) for v in (-1, 1)]; e.f(f([(-10, -184), (10, -184), (0, -150)]), OCKER, False)
def perlhuhn(e, f):
    s = f.s; e.s(f([(-10, 150), (-14, 290)]), 14 * s, (120, 90, 80), False, False); e.s(f([(50, 150), (54, 290)]), 14 * s, (120, 90, 80), False, False); [e.s(f([(x - 26, 296), (x, 286), (x + 34, 296)]), 11 * s, (120, 90, 80)) for x in (-14, 54)]
    p = e.f(f([(-210, 60), (-160, -40), (-40, -100), (80, -80), (130, -20), (120, 80), (40, 170), (-90, 170), (-190, 130)]), (72, 74, 92)); e.in_(p, f([(-240, 70), (0, 90), (160, 60), (160, 220), (-240, 220)]), (42, 42, 58)); r = np.random.default_rng(2)
    for i in range(-5, 4):
        for j in range(-2, 5): e.in_(p, f(kreis(i * 40 + (20 if j % 2 else 0), j * 34 + 10, 7)), FELLW)
    e.f(f([(70, -60), (96, -170), (140, -176), (140, -40)]), (72, 74, 92)); e.f(f([(88, -160), (90, -214), (130, -236), (160, -206), (156, -156)]), (214, 222, 228)); e.f(f([(110, -230), (120, -280), (140, -226)]), (180, 120, 70)); e.f(f([(154, -206), (204, -184), (154, -174)]), OCKER); e.f(f([(138, -164), (160, -166), (158, -112), (140, -120)]), ROT); e.f(f(kreis(134, -196, 9)), SCHWARZ)
def kranich(e, f):
    s = f.s; G_ = (188, 194, 204); [e.s(f(q), 15 * s, (92, 74, 80), False, False) for q in ([(-10, 100), (10, 330), (-10, 600)], [(40, 100), (60, 330), (50, 600)])]; [e.s(f([(x - 30, 606), (x, 594), (x + 50, 606)]), 12 * s, (92, 74, 80)) for x in (-10, 50)]
    e.f(f([(-120, -40), (-260, 40), (-290, 170), (-200, 150), (-140, 210), (-60, 100)]), (54, 56, 74)); p = e.f(f([(-170, 20), (-60, -90), (90, -90), (150, -20), (90, 90), (-60, 120)]), G_); e.in_(p, f([(-200, 30), (200, 30), (200, 160), (-200, 160)]), mal(G_, .62)); e.rillen(p, .2, 26 * s, 8 * s, mal(G_, .5), 0, .6, 3)
    e.s(f([(110, -40), (190, -150), (130, -280), (170, -390)]), 50 * s, G_, True, False); e.f(f(kreis(180, -404, 46, 38)), (54, 56, 74)); e.f(f([(150, -440), (180, -460), (214, -436), (190, -420)]), ROT); e.f(f([(214, -418), (360, -390), (214, -388)]), OCKER, False); e.f(f(kreis(196, -408, 10)), FELLW); e.f(f(kreis(197, -408, 6)), SCHWARZ)


# ── Orte ──
def bogen(x, y, b, h): return [(x - b, y), (x - b, y - h * .5), (x - b * .72, y - h * .8), (x, y - h), (x + b * .72, y - h * .8), (x + b, y - h * .5), (x + b, y)]
def college(e, x=540, y=1040, s=1.0, col=STEINH):
    """Torturm mit zwei Ecktürmen, Zinnen und Spitzbogen"""
    f = form(x, y, s); q = lambda a, b, c, d, k=1.0: e.f(f([(a, b), (c, b), (c, d), (a, d)]), mal(col, k), False)
    q(-1000, -430, 1000, 0, .72); [q(a, -470, a + 50, -430, .72) for a in range(-1000, 1000, 100)]; [e.f(f(bogen(a, -140, 44, 180)), (54, 40, 48), False) for a in (-780, -620, -460, 460, 620, 780)]
    p = q(-260, -800, 260, 0, .95); e.in_(np.array(f([(-260, -800), (260, -800), (260, 0), (-260, 0)])), f([(110, -900), (300, -900), (300, 0), (110, 0)]), mal(col, .62), False); [q(a, -850, a + 56, -800, .95 if a < 100 else .62) for a in range(-250, 250, 112)]
    for v in (-1, 1): q(v * 330 - 74, -960, v * 330 + 74, 0, 1.05 if v < 0 else .7); q(v * 330 + 24, -960, v * 330 + 74, 0, .62 if v < 0 else .42); [q(v * 330 - 84 + i * 62, -1010, v * 330 - 44 + i * 62, -960, 1.05 if v < 0 else .7) for i in range(3)]; q(v * 330 - 88, -970, v * 330 + 88, -946, 1.1 if v < 0 else .7); [e.f(f(bogen(v * 330 - 10, yy, 22, 110)), (54, 40, 48), False) for yy in (-740, -520, -300)]
    [e.f(f(bogen(a, -520, 46, 190)), (54, 40, 48), False) for a in (-120, 0, 120)]; e.f(f(bogen(0, 0, 160, 420)), mal(col, .5), False); e.f(f(bogen(0, 0, 128, 370)), (40, 30, 40), False); q(-260, -470, 260, -450, 1.15)
def abtei(e, x=540, y=1000, s=1.0, col=(176, 160, 150), himmel_=(232, 150, 128)):
    """Halb verfallenes Kloster: Kirchenwand mit leerem Riesenfenster, daneben das bewohnte Haus"""
    f = form(x, y, s); p = e.f(f([(-420, 0), (-420, -640), (-380, -760), (-340, -640), (-300, -660), (-140, -850), (0, -700), (60, -640), (90, -760), (130, -640), (130, 0)]), col, False); e.in_(p, f([(-40, -900), (-20, -400), (-60, 0), (200, 0), (200, -900)]), mal(col, .62), False); e.rillen(p, .0, 44 * s, 5 * s, mal(col, .55), 0, 1, 2)
    e.f(f(bogen(-145, -120, 150, 520)), himmel_, False); e.s(f([(-145, -120), (-145, -430)]), 15 * s, mal(col, .7), False, False); e.s(f([(-290, -300), (-220, -420)]), 13 * s, mal(col, .7), False); e.f(f(bogen(-145, 0, 56, 110)), (44, 34, 44), False); [e.f(f(bogen(a, -80, 34, 220)), (44, 34, 44), False) for a in (-372, 82)]
    p = e.f(f([(130, 0), (130, -420), (620, -420), (620, 0)]), mal(col, .8), False); [e.f(f([(a, -470), (a + 44, -470), (a + 44, -420), (a, -420)]), mal(col, .8), False) for a in range(130, 620, 88)]; [e.f(f([(a, b), (a + 56, b), (a + 56, b + 96), (a, b + 96)]), HONIG if (a + b) % 3 == 0 else (44, 34, 44), False) for a in (180, 290, 400, 510) for b in (-350, -180)]
    r = np.random.default_rng(3); [e.f(f(kreis(a, b, c)), mal(FL, r.uniform(.5, 1.0))) for a, b, c in zip(r.uniform(-430, -300, 26), r.uniform(-560, 0, 26), r.uniform(16, 42, 26))]
def monument(e, f, text=True, col=MARM, platz=True):
    """Boatswains Grabmal: runde Stufen, Sockel mit Inschrift, Urne. Boden (0, 0), Höhe etwa 900"""
    s = f.s; D = mal(col, .6)
    for i, (b, y) in enumerate(((430, 0), (360, -60), (290, -120))): e.f(f([(-b, y), (-b, y - 60), (b, y - 60), (b, y)]), mal(col, .86), False); e.f(f([(b * .3, y), (b * .3, y - 60), (b, y - 60), (b, y)]), D, False); e.f(f(kreis(0, y - 60, b, 26)), mal(col, 1.03)); e.s(f([(-b, y), (b, y)]), 6 * s, mal(col, .4), False, False)
    p = e.f(f([(-200, -170), (-190, -560), (190, -560), (200, -170)]), col, False); e.in_(p, f([(110, -600), (110, -100), (300, -100), (300, -600)]), D, False); [e.f(f([(-b, y), (b, y), (b, y + 34), (-b, y + 34)]), mal(col, 1.05 if y < -300 else .8), False) for b, y in ((234, -594), (220, -204))]
    q = e.f(f([(-140, -520), (100, -520), (100, -240), (-140, -240)]), mal(col, .84), False)
    if text: ft(e, f, -20, -470, "BOATSWAIN", 40, TINTE); x, y = f([(-110, -420)])[0]; boegen(e, x, y, 200 * s, 34 * s, 5, seed=5, w=5 * s)
    u = e.f(f([(-60, -594), (-34, -640), (-104, -720), (-112, -800), (-60, -836), (60, -836), (112, -800), (104, -720), (34, -640), (60, -594)]), col); e.in_(u, f([(24, -900), (30, -560), (200, -560), (200, -900)]), D); e.rillen(u, 1.5, 26 * s, 7 * s, mal(col, .5), 0, .8, 3); e.f(f([(-84, -840), (84, -840), (40, -880), (0, -930), (-40, -880)]), mal(col, .92)); [e.s(f([(v * 104, -800), (v * 150, -770), (v * 100, -710)]), 15 * s, col if v < 0 else D, True, False) for v in (-1, 1)]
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


# ── Einstellungen ──
wipp = lambda a=.012, w=2.2, p=0: (lambda t: (0, 0, 1, a * math.sin(t * w + p), 1))
atmen = lambda t: (0, 4 * math.sin(t * 2.2), 1 + .008 * math.sin(t * 2.2), 0, 1)
auf = lambda t0=0, d=.3, von=.2: (lambda t: (0, 0, von + (1 - von) * weich((t - t0) / d), 0, 1 if t >= t0 else 0))
def s01():
    L = [honig(1.05)]; b = E(.3); [b.f(bogen(x, 1300, 120, 1050), mal(STEINH2, .75)) for x in (130, 540, 950)]; [b.f(bogen(x, 1300, 92, 990), (196, 214, 196)) for x in (130, 540, 950)]; L.append(b); L.append(licht(540, 420, 760)); g = E(1.0, mitte=(700, 1100), weg=atmen); baer(g, form(735, 500, 1.28), 1, "eng", "ernst", True, -4); L.append(g)
    e = E(1.1, mitte=(300, 1000), weg=wipp(.012, 1.8)); byron(e, form(290, 570, .98), 1, "offen", "froh", 8); L.append(e); return L
def s02():
    L = [himmel(1.0)]; L.append(licht(540, 500, 700)); e = E(.6); wiese(e, 1010, (108, 132, 82)); college(e, 540, 1030, .98); e.f([(420, 1030), (660, 1030), (860, 2000), (220, 2000)], mal(STEINH, .8), False); L.append(e)
    g = E(1.05, mitte=(540, 1000), weg=lambda t: (30 * t, 6 * abs(math.sin(t * 5)), 1, 0, 1)); baerlauf(g, 300, 1120, .62); figur(g, 640, 1120, .42, zyl=True); g.s([(500, 900), (600, 960), (700, 905)], 9, BRETT2); L.append(g); return L
def s03():
    L = [gruen(1.05)]; L.append(licht(540, 560, 720)); e = E(1.0, mitte=(540, 900), weg=wipp()); byron(e, form(540, 690, 1.22), 1, "offen", "froh", 10); L.append(e); return L
def s04():
    L = [rose(1.0)]; L.append(licht(540, 420, 700, k=.55)); e = E(1.0); byron(e, form(540, 520, 1.12), 1, "eng", "froh", 0); L.append(e); k = E(1.05, mitte=(540, 380), weg=lambda t: (0, -260 * (1 - weich(t / .6)), 1, 0, weich(t / .3)))
    for v in (-1, 1): [k.f(form(540 + v * 172 * math.cos(i * .2 - .05), 455 - 172 * math.sin(i * .2 - .05), 1.0, v < 0, .30 - i * .2)([(0, 14), (19, -30), (0, -88), (-19, -30)]), mal((96, 142, 70), (1.15 if v < 0 else .75) * (1 if i % 2 else .66))) for i in range(7)]
    L.append(k); b = E(1.2); [(b.f([(x, y), (x + w, y), (x + w, y + 74), (x, y + 74)], c, False), b.f([(x + w - 40, y + 10), (x + w, y + 10), (x + w, y + 64), (x + w - 40, y + 64)], PAPIER, False), b.s([(x + 60, y), (x + 60, y + 74)], 10, OCKER, False, False)) for x, y, w, c in ((90, 1010, 420, ROT), (120, 936, 370, FL), (600, 1010, 400, BLAUG), (640, 936, 340, ROSE2), (660, 862, 300, FL))]; L.append(b); return L
def s05():
    L = [himmel(.95)]; w = E(.3); wiese(w, 860); L.append(w); L.append(licht(540, 400, 700)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 5 * math.sin(t * 9), 1, .02 * math.sin(t * 3), 1)); hund(e, form(540, 520, 1.45)); L.append(e); return L
def s06():
    L = [gruen(.85)]; t_ = E(.4); t_.f(bogen(540, 1500, 430, 1440), STEINH2); t_.f(bogen(540, 1500, 370, 1370), (44, 34, 44)); [t_.s([(x, 1500), (x, 200)], 24, (92, 88, 100), False, False) for x in range(240, 860, 100)]; t_.s([(170, 820), (910, 820)], 30, (92, 88, 100), False, False); L.append(t_)
    e = E(1.0); e.f(kreis(540, 520, 330, n=40), ROT); e.f(kreis(540, 520, 274, n=40), PAPIER); hund(e, form(540, 520, .98), 1, "traurig", "zu", False); L.append(e); q = E(1.1, mitte=(540, 520), weg=lambda t: (0, 0, 1 + .7 * (1 - weich((t - 3.6) / .16)), 0, 1 if t > 3.6 else 0)); q.s([(316, 296), (764, 744)], 62, ROT, False, False); L.append(q); s = E(1.05); s.f([(230, 900), (850, 900), (850, 1050), (230, 1050)], PAPIER, False); s.s([(230, 900), (850, 900), (850, 1050), (230, 1050), (230, 900)], 10, ROT, False, False); s.text((540, 970), "Keine Hunde!", FB(92), TINTE); L.append(s); return L
def s07():
    L = [honig(.8, 21)]; w = E(.3); r = np.random.default_rng(5)
    for y in (330, 620, 910): x = -20; w.f([(-60, y), (1140, y), (1140, y + 26), (-60, y + 26)], BRETT2, False); [w.f([(x_, y - h), (x_ + 46, y - h), (x_ + 46, y), (x_, y)], mal([ROT, FL, BLAUG, OCKER, ROSE2][i % 5], .7), False) for i, (x_, h) in enumerate(zip(range(-20, 1100, 52), r.uniform(150, 230, 22)))]
    L.append(w); L.append(licht(540, 480, 700)); e = E(1.0); byron(e, form(540, 480, 1.1), 1, "eng", "ernst", 0); L.append(e); b = E(1.15, mitte=(540, 1000), weg=wipp(.012, 2.6))
    for v in (-1, 1): b.f([(540, 830), (540 + v * 400, 770), (540 + v * 410, 1200), (540, 1270)], (96, 34, 46) if v < 0 else (62, 22, 36), False); b.f([(540, 800), (540 + v * 376, 744), (540 + v * 376, 780), (540, 850)], PAPIER if v < 0 else PAPIER2, False); [finger(b, [(540 + v * 420, 930 + i * 42), (540 + v * 330, 936 + i * 42)], 38, HE["h"]) for i in range(4)]
    b.s([(540, 830), (540, 1270)], 16, (52, 18, 30), False, False); b.text((350, 960), "Haus-", FB(64), OCKER, dreh=-6); b.text((350, 1036), "ordnung", FB(64), OCKER, dreh=-6); L.append(b); return L
def s08():
    L = [rose(.75)]; e = E(1.0); f = form(540, 600, 1.0, dreh=-.03); blatt(e, f, 410, 510); ft(e, f, 0, -420, "Hausordnung", 86); e.s(f([(-300, -360), (300, -360)]), 8, TINTE, False, False)
    ft(e, f, -190, -270, "Hunde", 74); ft(e, f, 190, -270, "verboten", 74, ROT, fo=FK); ft(e, f, -190, -150, "Bären", 74); L.append(e); q = E(1.05, mitte=(730, 460), weg=lambda t: (0, 0, .6 + .4 * weich((t - .5) / .25) + .03 * math.sin(t * 6), 0, 1 if t > .5 else 0)); ft(q, f, 190, -146, "?", 130, FL); L.append(q)
    h = E(1.2, mitte=(700, 900), weg=lambda t: (24 * math.sin(t * 2.6), 12 * math.sin(t * 5), 1, 0, 1)); baer_ = form(560, 830, 1.0); arm(h, [(1160, 1240), (900, 960), (700, 720)], 130, KUTTE); h.s([(724, 750), (690, 700)], 134, FELLW, False, False); h.f([(560, 560), (640, 540), (720, 600), (740, 690), (640, 730), (570, 660)], HE["h"]); finger(h, [(610, 590), (560, 540), (520, 510)], 40, HE["h"]); [finger(h, [(620, 640 + i * 32), (570, 640 + i * 28), (600, 680 + i * 24)], 34, HE["h"]) for i in range(2)]; L.append(h); return L
def s09():
    L = [honig(.75, 23)]; e = E(1.0); f = form(520, 600, 1.0, dreh=-.05); blatt(e, f, 380, 520); ft(e, f, 40, -430, "Cambridge, 26. Oktober 1807", 56, fo=FK); L.append(e)
    for i in range(6): z_ = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - i * .4) / .4))); q = f([(-310, -320 + i * 88)])[0]; boegen(z_, q[0], q[1], 590, 50, 1, seed=i + 2, w=8); L.append(z_)
    h = E(1.2, mitte=(700, 800), weg=lambda t: (26 * math.sin(t * 7), 10 * math.sin(t * 13) + 60 * min(1, t / 3), 1, .02 * math.sin(t * 7), 1)); schreibhand(h, 600, 740); L.append(h)
    for i, (x, y, c) in enumerate(((160, 260, ROT), (880, 160, OCKER), (240, 900, (206, 110, 50)), (420, 90, OCKER))): b = E(1.3, mitte=(x, y), weg=lambda t, i=i: (60 * math.sin(t * 1.6 + i), 130 * t, 1, .8 * math.sin(t * 2 + i), 1)); g = form(x, y, 1.0, dreh=i); b.f(g([(0, -60), (22, -34), (54, -36), (36, -6), (50, 26), (16, 24), (0, 60), (-16, 24), (-50, 26), (-36, -6), (-54, -36), (-22, -34)]), c); b.s(g([(0, -40), (0, 86)]), 7, mal(c, .5)); L.append(b)
    return L
def s10():
    L = [gruen(1.0, 25)]; L.append(licht(540, 380, 760, k=.5)); g = E(1.0, mitte=(700, 1000), weg=atmen); baer(g, form(760, 440, 1.12), 1, "offen", "froh", True, -6); L.append(g); e = E(1.1, mitte=(330, 900), weg=wipp(.02, 2.4)); byron(e, form(320, 470, .92), 1, "offen", "lach", 8); L.append(e); h = E(1.15); [finger(h, [(905 + i * 34, 690 - i * 8), (890 + i * 34, 760 - i * 6)], 32, HE["h"]) for i in range(4)]; L.append(h); return L
def s11():
    L = [rose(1.05, 27)]; L.append(licht(540, 380, 700)); g = E(1.0, mitte=(540, 900), weg=atmen); baer(g, form(540, 430, 1.55), 1, "offen", "froh"); L.append(g); k = E(1.2, mitte=(318, 190), weg=lambda t: (-170 * (1 - weich(t / .8)), -260 * (1 - weich(t / .8)) + 5 * math.sin(t * 7), 1, .08 * math.sin(t * 9), 1)); f = form(318, 196, 1.0, dreh=-.25)
    for v in (-1, 1): k.f(f([(0, 0), (v * 50, -90), (v * 116, -84), (v * 104, -20), (v * 30, 10)]), (90, 170, 196) if v < 0 else (52, 110, 150)); k.f(f([(0, 6), (v * 70, 10), (v * 84, 60), (v * 34, 70)]), OCKER if v < 0 else mal(OCKER, .7)); k.f(f(kreis(v * 78, -58, 13)), FELLW); k.s(f([(0, -20), (v * 24, -70)]), 5, TINTE)
    k.s(f([(0, -30), (0, 60)]), 16, TINTE); L.append(k); return L
def s12():
    L = [honig(.8, 29)]; L.append(licht(540, 360, 760)); 
    for i, (x, y, s, a, c, m) in enumerate(((200, 560, .82, "alt", (62, 54, 84), "auf"), (880, 570, .82, "kurz", (90, 38, 52), "ernst"), (540, 610, 1.0, "alt", (40, 40, 58), "ernst"))): e = E(.8 + .15 * i, mitte=(x, 1000), weg=lambda t, i=i: (0, 30 * (1 - weich((t - i * .12) / .3)), 1, .012 * math.sin(t * 3 + i), 1)); f = form(x, y, s); mann(e, f, 1, "gross", m, 0, c, (206, 202, 194) if a == "alt" else (90, 60, 44), HG, a); hut_doktor(e, f); L.append(e)
    b = E(1.3, mitte=(540, 200), weg=auf(.3)); blase(b, 540, 210, "Was soll der hier?", 78, PAPIER, (0, 140)); L.append(b); return L
def s13():
    L = [gruen(1.0, 31)]; L.append(licht(480, 500, 700)); e = E(1.0, mitte=(480, 900), weg=wipp(.02, 2)); byron(e, form(460, 660, 1.12), 1, "eng", "froh", 12); L.append(e); b = E(1.3, mitte=(560, 330), weg=auf(.5)); blase(b, 580, 240, "Er bewirbt sich.", 84, PAPIER, (-40, 200)); L.append(b); return L
def s14():
    L = [rose(.95, 33)]; w = E(.3); [w.f([(x, y - h), (x + 50, y - h), (x + 50, y), (x, y)], mal([FL, OCKER, BLAUG, ROSE2, ROT][(i + j) % 5], .7), False) for j, y in enumerate((330, 640, 950)) for i, (x, h) in enumerate(zip(range(-20, 1100, 56), np.random.default_rng(j).uniform(150, 230, 20)))]; [w.f([(-60, y), (1140, y), (1140, y + 26), (-60, y + 26)], BRETT2, False) for y in (330, 640, 950)]; L.append(w); L.append(licht(540, 460, 720, k=.5))
    g = E(1.0, mitte=(540, 900), weg=atmen); f = form(540, 580, 1.25); baer(g, f, 1, "offen", "ernst")
    for v in (-1, 1): p = g.f(f([(v * 110, 200), (v * 300, 210), (v * 430, 400), (v * 480, 1500), (v * 110, 1500), (v * 50, 420)]), (44, 42, 60) if v < 0 else (24, 22, 36)); g.s(f([(v * 110, 200), (v * 50, 420), (v * 110, 1000)]), 40, ROT if v < 0 else mal(ROT, .6), True, False)
    brille(g, f, 82, -36, 52, OCKER); hut_doktor(g, form(540, 580 - 12, 1.28)); L.append(g); b = E(1.2); b.f([(270, 960), (540, 1000), (810, 960), (810, 1190), (540, 1230), (270, 1190)], (96, 34, 46), False); b.f([(280, 940), (540, 980), (800, 940), (800, 966), (540, 1006), (280, 966)], PAPIER, False); b.s([(540, 1000), (540, 1230)], 12, (52, 18, 30), False, False); [tatze(b, form(540 + v * 270, 1050, .95, v > 0, -v * 1.2)) for v in (-1, 1)]; L.append(b); return L
def s15():
    L = [grund((150, 60, 62), (52, 26, 44), 35, .45)]; L.append(licht(540, 360, 700, (255, 170, 130)))
    for i, (x, y, s, c, h) in enumerate(((190, 420, .66, FL, (150, 96, 50)), (540, 390, .68, BLAUG, (50, 34, 34)), (890, 420, .66, ROSE2, (190, 130, 70)), (350, 700, .84, (92, 70, 110), (90, 50, 36)), (740, 710, .84, KUTTE, (60, 44, 44)))): e = E(.7 + .1 * i, mitte=(x, 1100), weg=wipp(.02, 4, i * 1.3)); mann(e, form(x, y, s), 1, "eng", ("schmerz", "ernst", "auf", "ernst", "schmerz")[i], (8, 0, -8, 6, -6)[i], c, h); L.append(e)
    b = E(1.2); [(b.f([(x, y), (x + 230, y - 12), (x + 236, y + 62), (x + 6, y + 74)], c, False), b.f([(x + 196, y + 2), (x + 232, y), (x + 234, y + 50), (x + 198, y + 54)], PAPIER, False)) for x, y, c in ((230, 1010, ROT), (240, 936, OCKER), (620, 1020, FL), (630, 946, BLAUG), (610, 872, ROT))]; L.append(b); return L
def s16():
    L = [nacht(1.1)]; w = E(.3); w.f(bogen(860, 560, 130, 480), STEINH2); w.f(bogen(860, 560, 104, 440), (40, 60, 104)); mond(w, 870, 300, 50); w.s([(860, 120), (860, 560)], 10, STEINH2, False, False); L.append(w); L.append(E(.1, True).schein(860, 300, 520, (150, 180, 255), .4))
    b = E(.8); p = b.f([(60, 1200), (60, 470), (200, 380), (540, 340), (880, 380), (1020, 470), (1020, 1200)], BRETT); b.rillen(p, 1.57, 50, 10, BRETT2, 0, 1, 2); p = b.f([(170, 640), (300, 540), (780, 540), (910, 640), (900, 900), (180, 900)], FELLW); b.in_(p, [(640, 500), (960, 500), (960, 920), (700, 920)], mal(FELLW, .68)); L.append(b)
    g = E(1.0, mitte=(540, 900), weg=lambda t: (0, 7 * math.sin(t * 2), 1 + .012 * math.sin(t * 2), 0, 1)); f = form(540, 700, 1.15, dreh=-.06); baer(g, f, 1, "zu", "ernst", False); p = g.f(f([(-176, -150), (-60, -196), (60, -196), (176, -150), (150, -250), (170, -350), (280, -390), (120, -440), (-60, -390), (-150, -270)]), ROT); g.in_(p, f([(30, -460), (40, -100), (320, -100), (320, -460)]), mal(ROT, .6)); g.s(f([(-180, -146), (0, -200), (180, -146)]), 52, FELLW, True, False); g.f(f(kreis(290, -384, 40)), FELLW); L.append(g)
    d = E(1.1, mitte=(540, 1400), weg=lambda t: (0, 8 * math.sin(t * 2), 1, 0, 1)); p = d.f([(-60, 1010), (200, 940), (540, 925), (880, 940), (1140, 1010), (1140, 2000), (-60, 2000)], FL); [d.in_(p, [(x, 900), (x + 70, 900), (x + 70, 2000), (x, 2000)], mal(FL, 1.5), False) for x in range(20, 1100, 180)]; d.s([(-60, 1020), (200, 950), (540, 935), (880, 950), (1140, 1020)], 60, FELLW, True, False); [tatze(d, form(x, 960, .85), krallen=False) for x in (330, 750)]; L.append(d)
    q = E(1.3, mitte=(200, 260), weg=lambda t: (0, 0, max(.05, weich((t - .6) / .3)) + .04 * math.sin(t * 5), .08 * math.sin(t * 3), 1 if t > .6 else 0)); q.text((206, 266), "?", FB(330), SCHWARZ); q.text((196, 256), "?", FB(330), OCKER); L.append(q); return L
def s17():
    L = [gruen(.95, 37)]; L.append(licht(540, 420, 640)); e = E(1.0); f = form(500, 520, 1.15); mann(e, f, 1, "eng", "ernst", 8, (60, 78, 104), (150, 146, 146), HG, "alt"); L.append(e); g = E(1.2, mitte=(660, 700), weg=lambda t: (14 * math.sin(t * 2.4), 8 * math.sin(t * 3), 1, 0, 1)); a = form(566, 502, 1.0)
    g.s([(690, 640), (820, 850)], 46, BRETT2, False, False); arm(g, [(1120, 1260), (960, 1060), (840, 900)], 120, (60, 78, 104)); g.f(kreis(834, 880, 62), HG["h"]); [finger(g, [(800 + i * 6, 850 + i * 30), (866 + i * 6, 826 + i * 30)], 32, HG["h"]) for i in range(3)]; g.f(a(kreis(0, 0, 176, n=36)), OCKER); g.f(a(kreis(0, 0, 150, n=36)), HG["h"]); g.f(a(kreis(0, 6, 116, 84)), SCHWARZ); g.f(a(kreis(0, 6, 104, 72)), FELLW); g.f(a(kreis(14, 6, 50)), (70, 120, 130)); g.f(a(kreis(14, 6, 28)), SCHWARZ); g.f(a(kreis(-4, -14, 12)), (255, 255, 255)); g.s(a([(-110, -90), (0, -126), (110, -84)]), 24, HG["b"]); g.s(a([(-120, -60), (-80, -110)]), 14, (255, 255, 255)); L.append(g); return L
def s18():
    L = [rose(.8, 39)]; e = E(1.0); f = form(530, 580, 1.0, dreh=.04); blatt(e, f, 390, 480); q = f([(-310, -390)])[0]; boegen(e, q[0], q[1], 600, 74, 3, seed=8, w=8); ft(e, f, 0, -90, "a tame bear", 130, fo=FK); q = f([(-310, 90)])[0]; boegen(e, q[0], q[1], 600, 74, 3, seed=9, w=8); ft(e, f, 190, 380, "Byron", 100, fo=FK); L.append(e)
    k = E(1.05, mitte=(530, 490), weg=lambda t: (0, 0, 1.35 - .35 * weich((t - .5) / .3), 0, 1 if t > .5 else 0)); k.s([(x, y) for x, y in f([(330 * math.cos(a) * (1 + .02 * a), -86 + 112 * math.sin(a)) for a in np.linspace(-2.4, 4.3, 30)])], 17, ROT, True, False); L.append(k); p = E(1.1, mitte=(280, 960), weg=auf(1.6, .15, 1.8)); g = form(290, 950, 1.0, dreh=-.3); p.f(g([(-80, 50), (-70, -10), (0, -34), (70, -10), (80, 50), (0, 74)]), BAER2); [p.f(g(kreis(x, y, 23, 30)), BAER2) for x, y in ((-86, -56), (-32, -90), (32, -90), (86, -56))]; L.append(p); return L
def s19():
    L = [grund((226, 140, 120), (92, 62, 92), 41, .35)]; L.append(licht(300, 420, 640, (255, 200, 140), .5)); e = E(.6); wiese(e, 980, (76, 96, 72)); abtei(e, 500, 1000, .98); L.append(e); b = E(.9); baum(b, 1010, 1180, 1.0, (30, 26, 38)); L.append(b); g = E(1.1, mitte=(300, 1140), weg=lambda t: (50 * t, 5 * abs(math.sin(t * 5)), 1, 0, 1)); figur(g, 190, 1180, .44, zyl=True); g.f([(255, 1010), (350, 1010), (350, 1080), (255, 1080)], BRETT, False); g.s([(302, 1012), (302, 985)], 14, BRETT2); L.append(g); return L
def s20():
    L = [nacht(1.2, 43)]; b = E(.3); b.f([(-80, -80), (1160, -80), (1160, 1300), (-80, 1300)], (110, 104, 112), False); b.f([(200, -80), (330, 120), (300, 300), (470, 380), (560, 250), (700, 340), (820, 160), (900, -80)], (50, 72, 112)); mond(b, 560, 110, 74); [b.f(bogen(x, 1100, 110, 560), (40, 36, 50)) for x in (120, 540, 960)]; r = np.random.default_rng(1); [b.s([(x, y), (x + 70, y)], 5, (74, 68, 78), False, False) for x, y in zip(r.uniform(0, 1080, 60), r.uniform(380, 1100, 60))]; [b.f(kreis(x, y, q), mal(FL, k)) for x, y, q, k in zip(r.uniform(-20, 220, 30), r.uniform(200, 900, 30), r.uniform(20, 46, 30), r.uniform(.6, 1.3, 30))]; L.append(b)
    L.append(E(.4, True).strahl([(480, 60), (640, 60), (860, 1300), (220, 1300)], (170, 200, 255), .5)); e = E(1.0, mitte=(540, 900), weg=wipp()); byron(e, form(540, 720, .85), 1, "offen", "ernst", 0); L.append(e); u = E(1.1, mitte=(700, 800), weg=wipp(.02, 2.2)); u.s([(790, 1040), (720, 420)], 20, BRETT2, False, False); p = u.f([(330, 520), (390, 340), (560, 230), (710, 220), (880, 290), (980, 440), (900, 420), (810, 480), (700, 430), (560, 510), (440, 460)], ROT); u.in_(p, [(720, 200), (1000, 200), (1000, 600), (700, 600)], mal(ROT, .6)); u.f(kreis(786, 1010, 52), HE["h"]); [finger(u, [(750, 985 + i * 30), (820, 975 + i * 30)], 30, HE["h"]) for i in range(3)]; L.append(u); return L
def s21():
    L = [himmel(1.05, 45)]; L.append(licht(560, 360, 700)); e = E(.4); abtei(e, 330, 900, .5, himmel_=(236, 206, 170)); wiese(e, 890, (92, 134, 76)); L.append(e); g = E(1.0); byron(g, form(800, 560, .92), 1, "zu", "lach"); L.append(g)
    h = E(1.1, mitte=(330, 900), weg=lambda t: (-260 + 190 * min(1.1, t / 1.6), -70 * abs(math.sin(t * 4.2)), 1, -.10 * math.cos(t * 4.2), 1)); hundseite(h, 340, 1120, 1.02, gang=.9, dreh=-.12, kopfd=-.15); L.append(h); return L
def s22():
    L = [grund((104, 116, 126), (52, 50, 66), 47, .45)]; b = E(.4); baum(b, 850, 900, 1.25, (34, 30, 40)); b.f([(-80, 850), (1160, 880), (1160, 2000), (-80, 2000)], (62, 58, 60)); L.append(b); e = E(1.0, mitte=(480, 900), weg=lambda t: (0, 4 * math.sin(t * 2.4), 1 + .01 * math.sin(t * 2.4), 0, 1)); p = e.f([(330, 700), (480, 560), (760, 540), (960, 640), (1040, 860), (960, 980), (400, 980)], FELL); zotteln(e, p, 40, 46, 17, FELL, 3); e.in_(p, [(600, 500), (740, 500), (760, 800), (640, 1000), (560, 800)], FELLW); e.rillen(p, .3, 40, 8, mal(FELL, 1.9), 1, .5, 3)
    [e.s([(300 + v * 130, 900), (300 + v * 150, 1000)], 116, FELLW if v < 0 else mal(FELLW, .75), True, False) for v in (-1, 1)]; hund(e, form(330, 730, 1.12, dreh=-.05), 1, "traurig", "zu", False); L.append(e); return L
def s23():
    L = [grund((150, 40, 44), (40, 16, 30), 49, .5)]; L.append(E(.1, True).schein(560, 420, 640, (255, 120, 80), .5)); m = E(.6); f = form(780, 520, 1.1); m.f(f([(-64, 100), (-250, 230), (-330, 420), (-360, 1400), (360, 1400), (330, 420), (250, 230), (64, 100), (110, 40), (120, -80), (70, -170), (0, -190), (-70, -170), (-120, -80), (-110, 40)]), (70, 18, 32)); L.append(m)
    e = E(1.0, mitte=(400, 900), weg=lambda t: (5 * math.sin(t * 17), 0, 1 + .03 * t, .01 * math.sin(t * 13), 1)); D = dict(f=(22, 16, 24), w=(58, 40, 50), o=(16, 12, 18)); hund(e, form(390, 640, 1.35), 1, "offen", "zu", True, 0, D, None); f = form(390, 640, 1.35); [(e.f(f(kreis(v * 72, -28, 27, 20)), (255, 196, 90)), e.f(f(kreis(v * 72, -28, 8, 15)), (120, 10, 20))) for v in (-1, 1)]; L.append(e); return L
def s24():
    L = [grund((112, 30, 42), (30, 14, 28), 51, .5)]; L.append(licht(560, 640, 560, (255, 170, 120), .5)); e = E(1.0, mitte=(100, 600), weg=lambda t: (30 * weich(t / 1.2), 0, 1, .03 * math.sin(t * 5), 1)); D = FELL
    e.f([(-80, 640), (200, 700), (420, 830), (560, 850), (600, 910), (520, 980), (260, 960), (-80, 1000)], mal(D, .8)); e.f([(-80, 560), (240, 620), (440, 780), (240, 860), (-80, 860)], (90, 22, 34)); e.f([(60, 760), (300, 790), (470, 860), (300, 900), (60, 860)], (206, 96, 104)); [e.f([(x, y), (x + 40, y + 10), (x + 16, y - h)], FELLW, False) for x, y, h in ((330, 830, 60), (400, 850, 70), (470, 862, 110), (530, 866, 56))]
    p = e.f([(-80, 160), (140, 170), (300, 300), (480, 380), (640, 430), (690, 500), (660, 590), (560, 630), (380, 620), (180, 640), (-80, 640)], D); e.in_(p, [(330, 300), (720, 380), (720, 680), (400, 660), (300, 480)], FELLW); e.rillen(p, .4, 40, 9, mal(D, 1.9), 0, .6, 3); e.f([(620, 420), (700, 430), (720, 490), (670, 520), (610, 480)], SCHWARZ); [e.f([(x, y), (x + 46, y - 4), (x + 22, y + h)], FELLW, False) for x, y, h in ((350, 612, 60), (420, 616, 70), (560, 616, 130), (510, 620, 60), (610, 600, 60))]; e.f(kreis(190, 330, 46, 38), (214, 144, 60)); e.f(kreis(196, 330, 20, 26), SCHWARZ); e.s([(110, 270), (190, 262), (270, 310)], 22, SCHWARZ); L.append(e)
    h = E(1.1, mitte=(1080, 760), weg=lambda t: (-60 + 90 * weich((t - .7) / .3), 6 * math.sin(t * 20), 1, 0, 1)); arm(h, [(1180, 900), (1060, 830), (980, 790)], 130, KUTTE); h.f([(1000, 700), (900, 690), (840, 740), (860, 830), (960, 860)], HE["h"]); [finger(h, [(890, 720 + i * 36), (800, 706 + i * 40), (740 + abs(i - 1) * 20, 716 + i * 42)], 34, HE["h"]) for i in range(4)]; L.append(h); return L
def s25():
    L = [grund((96, 66, 62), (34, 28, 44), 53, .45)]; w = E(.5); kerze(w, None, 900, 430, 260, 44); w.f([(800, 690), (1010, 690), (1010, 730), (800, 730)], BRETT, False); L.append(w); L.append(E(.6, True, flacker=.2).schein(900, 400, 640, (255, 190, 110), .75)); e = E(1.0, mitte=(400, 900), weg=wipp(.012, 1.6)); byron(e, form(400, 440, 1.0, dreh=.12), -1, "zu", "ernst"); L.append(e)
    h = E(1.1, mitte=(560, 900), weg=atmen); p = h.f([(560, 900), (760, 820), (1160, 860), (1160, 1500), (500, 1500)], FELL); zotteln(h, p, 30, 40, 16, FELL); hund(h, form(560, 850, .98, dreh=-.28), -1, "traurig", "zu", False); L.append(h); a = E(1.2, mitte=(400, 700), weg=lambda t: (26 * math.sin(t * 2), 8 * math.sin(t * 2), 1, 0, 1)); arm(a, [(110, 1120), (220, 900), (400, 730)], 104, KUTTE); a.f([(360, 690), (450, 640), (560, 640), (580, 690), (480, 740), (390, 760)], HE["h"]); [finger(a, [(520, 664 + i * 26), (620, 676 + i * 26)], 28, HE["h"]) for i in range(3)]; L.append(a); return L
def s26():
    L = [grund((70, 56, 58), (30, 26, 36), 55, .3)]; b = E(.2); [b.f([(-60, y), (1140, y), (1140, y + 140), (-60, y + 140)], mal(BRETT2, k), False) for y, k in zip(range(-20, 1900, 148), np.tile((1.0, .85, 1.1), 5))]; L.append(b); L.append(E(.3, True).strahl([(380, -60), (760, -60), (960, 1300), (180, 1300)], (255, 224, 170), .6)); e = E(1.0, mitte=(540, 560), weg=wipp(.01, 1.2)); f = form(540, 520, 1.0)
    e.f(f([(-330 + 14, 30), (0, 220), (344, 30), (320, 130), (0, 270), (-300, 130)]), (24, 18, 26)); q = [(330 * math.cos(a), 170 * math.sin(a)) for a in np.linspace(0, 6.28, 40)]; e.s(f([(x, y + 16) for x, y in q]), 60, mal(ROT, .45), True, False); e.s(f(q), 52, ROT, True, False); [e.f(f(kreis(330 * math.cos(a), 170 * math.sin(a), 10)), OCKER) for a in np.linspace(0, 6.28, 15)[:-1]]; e.s(f([(0, 170), (0, 250)]), 18, OCKER, False, False); e.f(f(kreis(8, 392, 206, 148)), (24, 18, 26)); e.f(f(kreis(0, 380, 204, 146)), OCKER); e.f(f(kreis(0, 380, 182, 126)), mal(OCKER, 1.14)); ft(e, f, 0, 350, "BOATSWAIN", 60); ft(e, f, 0, 424, "1803 – 1808", 48); L.append(e); return L
def s27():
    L = [rose(.8, 57)]; L.append(licht(540, 420, 640)); e = E(1.0, mitte=(540, 900), weg=wipp(.015, 3)); byron(e, form(540, 560, 1.05), 1, "gross", "schmerz", 0); L.append(e)
    for i, (x, y, d) in enumerate(((190, 300, -.3), (880, 260, .25), (160, 720, .2), (910, 690, -.2), (330, 960, -.15), (740, 980, .2))): b = E(1.2, mitte=(x, y), weg=lambda t, i=i: (14 * math.sin(t * 2 + i), -700 * (1 - weich((t - .15 * i) / .5)), 1, .08 * math.sin(t * 3 + i), 1)); f = form(x, y, .92, dreh=d); b.f(f([(-130, -120), (130, -120), (130, 120), (-130, 120)]), PAPIER if i % 2 else mal(PAPIER, .92), False); ft(b, f, 0, -66, "Rechnung", 50, ROT); q = f([(-100, -10)])[0]; boegen(b, q[0], q[1], 190, 30, 3, seed=i, w=5); ft(b, f, 60, 88, "£", 62); L.append(b)
    return L
def s28():
    L = [honig(.85, 59)]; L.append(licht(420, 420, 700)); m = E(.9); p = m.f([(560, 300), (1160, 260), (1160, 1500), (560, 1500)], MARM, False); m.f([(500, 220), (1160, 180), (1160, 280), (500, 310)], mal(MARM, 1.04), False); m.rillen(p, .6, 80, 8, MARM2, 1, .4, 3); [m.text((830, 480 + i * 130), t, FB(112), MARM2) for i, t in enumerate(("BOAT-", "SWAIN"))]; L.append(m)
    e = E(1.0); mann(e, form(270, 560, .95), -1, "eng", "ernst", 12, (120, 92, 70), (150, 146, 146), HR, "alt"); L.append(e); k = E(1.1); k.s([(480, 880), (640, 800)], 30, (110, 112, 124), False, False); k.f(kreis(500, 872, 46), HR["h"]); arm(k, [(170, 1240), (330, 1020), (470, 890)], 96, (120, 92, 70)); [finger(k, [(480 + i * 22, 846 + i * -4), (500 + i * 22, 906 - i * 8)], 26, HR["h"]) for i in range(3)]; L.append(k)
    h = E(1.2, mitte=(300, 1100), weg=lambda t: (0, 0, 1, -.42 * max(0, math.sin(t * 6)) ** 2, 1)); h.s([(300, 760), (400, 1000)], 0.1, BRETT); h.s([(330, 800), (420, 960)], 28, BRETT, False, False); h.f([(376, 900), (446, 862), (506, 990), (436, 1026)], (96, 98, 110), False); arm(h, [(60, 1180), (150, 960), (310, 780)], 96, (120, 92, 70)); h.f(kreis(326, 786, 48), HR["h"]); L.append(h)
    s = E(1.25, mitte=(640, 800), weg=lambda t: (0, 0, .6 + .6 * ((t * .955) % 1), 0, 1 - (t * .955) % 1)); r = np.random.default_rng(4); [s.f(kreis(640 + 110 * math.cos(a), 800 + 90 * math.sin(a), q, n=6), MARM) for a, q in zip(r.uniform(-2.6, 1.2, 12), r.uniform(6, 15, 12))]; L.append(s); return L
def s29():
    L = [grund((150, 176, 176), (96, 100, 112), 61, .4)]; b = E(.3); [baum(b, x, 1010, s, (74, 88, 96)) for x, s in ((130, 1.0), (960, 1.1))]; wiese(b, 960, (84, 108, 88)); L.append(b); L.append(licht(540, 420, 640, k=.5)); e = E(1.0); monument(e, form(540, 1060, .98)); L.append(e); return L
def s30():
    L = [gruen(.8, 63)]; L.append(licht(540, 380, 640)); r = E(1.0); r.f(kreis(540, 400, 372, 370, 40), OCKER); r.f(kreis(552, 410, 336, 334, 40), mal(OCKER, .5)); r.f(kreis(540, 400, 326, 324, 40), (176, 206, 196)); [r.f(kreis(540 + 350 * math.cos(a), 400 + 348 * math.sin(a), 17), mal(OCKER, 1.2)) for a in np.linspace(0, 6.28, 25)[:-1]]; hund(r, form(540, 380, 1.12), 1, "offen", "zu", False); L.append(r); s = E(1.2, weg=lambda t: (0, 0, 1, 0, .3 + .7 * abs(math.sin(t * 3)))); [stern(s, *q) for q in ((240, 180, 50), (850, 240, 40), (800, 640, 34))]; L.append(s); return L
def welle(L, y, col, tiefe, w, ph=0, h=46):
    e = E(tiefe, weg=lambda t: (50 * math.sin(t * w + ph), 20 * math.sin(t * w * 1.6 + ph), 1, 0, 1)); p = e.f([(-200, 2000)] + [(x, y + (h if i % 2 else -h)) for i, x in enumerate(range(-200, 1300, 110))] + [(1290, 2000)], col); [e.s([(x - 50, y - h + 16), (x, y - h + 2), (x + 54, y - h + 26)], 13, FELLW) for i, x in enumerate(range(-200, 1300, 110)) if i % 2 == 0]; L.append(e)
def s31():
    L = [grund((74, 116, 140), (30, 56, 84), 65, .45)]; welle(L, 420, (52, 100, 126), .5, 1.6); welle(L, 540, (42, 86, 114), .7, 1.9, 1); e = E(1.0, mitte=(540, 700), weg=lambda t: (24 * math.sin(t * 1.5), 26 * math.sin(t * 3), 1, .04 * math.sin(t * 3), 1)); hund(e, form(540, 370, 1.2), 1, "offen", "zu", True, 0, BW, None); f = form(540, 370, 1.2); e.s(f([(-290, 180), (-120, 140), (120, 146), (300, 110)]), 62, BRETT2, True, False); e.s(f([(-290, 170), (-120, 128), (120, 134), (300, 98)]), 22, BRETT, True, False); e.s(f([(190, 130), (260, 40)]), 28, BRETT2); L.append(e); welle(L, 670, (34, 74, 104), 1.1, 2.2, 2, 52); welle(L, 800, (24, 56, 84), 1.3, 2.5, 3, 56); return L
def s32():
    L = [grund((92, 84, 118), (44, 36, 60), 67, .5)]; b = E(.2); b.s([(1000, -40), (930, 160), (1010, 200), (920, 420), (980, 440), (900, 660)], 26, (255, 244, 214), False); L.append(b); L.append(E(.1, True, flacker=.6).schein(780, 260, 620, (190, 190, 255), .6)); e = E(1.0); p = e.f([(-80, 700), (200, 690), (560, 720), (700, 800), (640, 1100), (720, 2000), (-80, 2000)], (62, 56, 70)); e.rillen(p, 1.2, 60, 16, (34, 30, 42), 1, .7, 3); L.append(e); h = E(1.05, mitte=(380, 700), weg=wipp(.01, 3)); hundseite(h, 330, 705, .90, gang=0, maul=False, kopfd=-.1); L.append(h); return L
def s33():
    L = [rose(1.05, 69)]; L.append(licht(540, 460, 640, k=.6)); h = E(1.0, mitte=(200, 700), weg=lambda t: (-140 * (1 - weich(t / .7)), 0, 1, 0, 1)); arm(h, [(-80, 900), (120, 760), (260, 660)], 150, KUTTE); h.s([(230, 690), (290, 640)], 156, FELLW, False, False); h.f([(290, 540), (420, 500), (560, 540), (640, 620), (560, 700), (380, 720), (290, 680)], HE["h"]); h.s([(330, 690), (480, 700), (600, 650)], 22, HE["s"]); [finger(h, [(540, 560 + i * 36), (650, 580 + i * 34), (730, 580 + i * 34)], 38, HE["h"]) for i in range(4)]; L.append(h)
    p = E(1.1, mitte=(800, 500), weg=lambda t: (160 * (1 - weich(t / .7)), -120 * (1 - weich(t / .7)), 1, 0, 1)); q = p.f([(1160, 160), (1160, 520), (900, 560), (780, 440), (960, 240)], FELL); zotteln(p, q, 26, 44, 16, FELL); q = p.f([(900, 300), (960, 470), (800, 580), (640, 600), (520, 570), (490, 500), (560, 430), (720, 400)], FELLW); p.in_(q, [(500, 540), (960, 440), (960, 640), (480, 640)], mal(FELLW, .7)); [p.s([(560 + i * 62, 440 + (i == 0) * 16 - i * 8), (548 + i * 60, 520)], 13, mal(FELLW, .5)) for i in range(3)]; [p.f([(494 + i * 50, 556 + i * 16), (524 + i * 50, 560 + i * 14), (500 + i * 50, 596 + i * 12)], TINTE, False) for i in range(3)]; L.append(p); d = E(1.2, mitte=(400, 460), weg=lambda t: (0, 0, max(.05, weich((t - .5) / .3)), 0, 1)); finger(d, [(330, 560), (430, 490), (560, 470)], 50, HE["h"]); L.append(d); return L
def s34():
    L = [honig(.85, 71)]; L.append(licht(540, 420, 660)); e = E(1.0, mitte=(500, 900), weg=wipp(.012, 2)); mann(e, form(470, 520, 1.1), 1, "offen", "froh", 10, (92, 60, 104), (178, 112, 58), HR, "hobhouse"); L.append(e); b = E(1.15); b.f([(-60, 1000), (1140, 1000), (1140, 1300), (-60, 1300)], BRETT, False); b.f([(200, 1010), (740, 1010), (800, 1190), (140, 1190)], PAPIER, False); boegen(b, 250, 1050, 420, 40, 3, seed=2); L.append(b); h = E(1.25, mitte=(700, 1000), weg=lambda t: (24 * math.sin(t * 7), 8 * math.sin(t * 13), 1, 0, 1)); schreibhand(h, 620, 1040, (92, 60, 104), HR); L.append(h); return L
def s35():
    L = [gruen(1.0, 73)]; L.append(licht(540, 420, 680)); e = E(1.0); byron(e, form(500, 500, 1.1), 1, "offen", "froh", -10); L.append(e); a = E(1.2, mitte=(280, 950), weg=wipp(.03, 2)); f = form(290, 840, 1.0, dreh=-.1); a.f(f([(-170, -200), (170, -200), (170, 200), (-170, 200)]), PAPIER, False); q = f([(-130, -150)])[0]; boegen(a, q[0], q[1], 250, 44, 7, seed=4, w=7); a.f(f([(0, 150), (-54, 96), (-40, 60), (0, 78), (40, 60), (54, 96)]), ROT); [finger(a, [(290 + i * 40, 1060), (286 + i * 40, 990)], 34, HE["h"]) for i in range(4)]; L.append(a)
    k = E(1.3, mitte=(820, 700), weg=lambda t: (90 * t, -420 * t + 330 * t * t, 1, 3 * t, 1)); f = form(820, 720, 1.0); p = k.f(f([(-80, -30), (-50, -84), (10, -70), (60, -90), (90, -20), (76, 50), (20, 84), (-40, 66), (-90, 40)]), PAPIER); [k.s(f(q), 8, PAPIER2) for q in ([(-60, -40), (0, 0), (50, -60)], [(-70, 30), (0, 0), (20, 70)], [(0, 0), (76, 20)])]; L.append(k); return L
def s36():
    L = [grund((60, 104, 92), (26, 34, 50), 75, .45)]; L.append(licht(540, 500, 700))
    G = (lambda e: katze(e, form(210, 330, .95)), lambda e: affe(e, form(850, 300, 1.0), False), lambda e: vogel(e, form(540, 330, .85), "kraehe"), lambda e: hund(e, form(230, 830, 1.0), 1, "offen", "zunge", True, 0, dict(f=(170, 112, 62), w=FELLW, o=(120, 74, 44))), lambda e: pferd(e, form(830, 800, .9)), lambda e: katze(e, form(530, 850, .9), (120, 120, 132), (58, 58, 72)))
    for i, (g, m) in enumerate(zip(G, ((210, 480), (850, 480), (540, 480), (230, 1000), (830, 900), (530, 1000)))): e = E(.9 + .06 * i, mitte=m, weg=(lambda t, i=i: (0, 5 * math.sin(t * 5 + i), .3 + .7 * weich((t - .22 * i + .2) / .22), .02 * math.sin(t * 4 + i), 1 if t >= .22 * i - .2 else 0))); g(e); L.append(e)
    return L
def s37():
    L = [grund((120, 184, 206), (250, 214, 160), 77, .25)]; b = E(.3); b.f(kreis(850, 230, 96, n=30), (255, 236, 170)); L.append(b); L.append(licht(850, 230, 620, k=.6)); e = E(.6); C = (222, 134, 92)
    p = e.f([(170, 1010), (170, 360), (910, 360), (910, 1010)], C, False); e.in_(p, [(700, 300), (960, 300), (960, 1100), (700, 1100)], mal(C, .66), False); e.f([(130, 362), (190, 290), (890, 290), (950, 362)], (150, 66, 52), False); e.f([(150, 360), (930, 360), (930, 392), (150, 392)], FELLW, False); e.f([(170, 660), (910, 660), (910, 686), (170, 686)], FELLW, False)
    for i, x in enumerate((260, 400, 540, 680, 820)): e.f([(x - 40, 450), (x + 40, 450), (x + 40, 600), (x - 40, 600)], (58, 44, 60), False); [e.f([(x + v * 40, 446), (x + v * 66, 446), (x + v * 66, 604), (x + v * 40, 604)], FL, False) for v in (-1, 1)]; e.f(bogen(x, 1010, 54, 270), FELLW if i < 4 else mal(FELLW, .7)); e.f(bogen(x, 1010, 42, 244), (74, 44, 54))
    e.f([(-80, 1000), (1160, 1000), (1160, 2000), (-80, 2000)], (206, 168, 116), False); L.append(e); a = E(1.1, mitte=(60, 1100), weg=wipp(.008, 1.4)); [(a.s([(x, 1220), (x + 10, 800), (x - 6, 420)], 34, (92, 58, 44), True, False), [a.f(kreis(x + u, 380 + v, r, r * .62), mal((52, 104, 66), k)) for u, v, r, k in ((0, 0, 170, .7), (-60, -40, 120, 1), (70, -50, 120, .9), (0, -90, 110, 1.2))]) for x in (60, 1040)]; L.append(a); g = E(1.2, mitte=(540, 1130), weg=lambda t: (40 * t, 4 * abs(math.sin(t * 5)), 1, 0, 1)); figur(g, 440, 1170, .36, (120, 40, 56)); hundseite(g, 620, 1180, .30, gang=.3); L.append(g); return L
SH = dict(art="shelley", farbe=(56, 84, 130), haar=(150, 96, 52), C=HE)
def s38():
    L = [honig(1.0, 79)]; b = E(.4); b.f([(170, 60), (910, 60), (910, 1400), (170, 1400)], (150, 66, 52), False); b.f([(220, 110), (860, 110), (860, 1400), (220, 1400)], (176, 212, 216), False); L.append(b); L.append(licht(540, 360, 620, k=.5)); e = E(1.0, mitte=(540, 900), weg=wipp(.015, 2.4)); mann(e, form(540, 560, 1.05), 1, "gross", "auf", 0, **SH); L.append(e); a = E(1.15, mitte=(880, 0), weg=lambda t: (0, -360 * (1 - weich((t - .5) / .5)), 1, .07 * math.sin(t * 3), 1)); a.s([(960, -200), (962, 40)], 20, BRETT2, False, False); affe(a, form(850, 420, .85), True); L.append(a); return L
def s39():
    L = [rose(.8, 81)]; e = E(1.0); f = form(470, 580, 1.0, dreh=-.04); blatt(e, f, 380, 510); ft(e, f, 0, -420, "Wer hier wohnt:", 76, fo=FK); L.append(e)
    for i in range(5):
        z_ = E(1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - i * .42) / .25))); y = -290 + i * 130; [z_.s(f([(-310 + j * 34, y - 40), (-304 + j * 34, y + 40)]), 13, ROT, False) for j in range(4)]; z_.s(f([(-330, y + 24), (-180, y - 24)]), 13, ROT, False); q = f([(-120, y)])[0]; boegen(z_, q[0], q[1], 420, 50, 1, seed=i + 3, w=9); L.append(z_)
    h = E(1.2, mitte=(700, 800), weg=lambda t: (24 * math.sin(t * 7), -300 + 520 * min(1, t / 2.6), 1, 0, 1)); schreibhand(h, 660, 720, (56, 84, 130)); L.append(h); return L
def s40():
    L = [grund((224, 176, 116), (130, 78, 60), 83, .35)]; L.append(licht(540, 300, 700))
    for i, (x, y, s, c, m) in enumerate(((170, 330, .62, (70, 52, 50), (24, 20, 26)), (520, 310, .62, (196, 186, 176), (110, 104, 110)), (840, 330, .62, (150, 88, 50), (60, 34, 30)), (300, 480, .86, (126, 72, 46), (44, 26, 28)), (740, 490, .86, (60, 46, 50), (22, 18, 24)))): e = E(.7 + .1 * i, mitte=(x - 100, 1000), weg=lambda t, i=i: (0, 9 * math.sin(t * 6 + i * 1.7), 1, .03 * math.sin(t * 4 + i), 1)); pferd(e, form(x, y, s), c, m, i % 2 == 1); L.append(e)
    return L
def s41():
    L = [gruen(.95, 85)]; L.append(licht(540, 340, 700)); P = [BW, dict(f=(176, 116, 64), w=FELLW, o=(120, 74, 44)), dict(f=(120, 118, 130), w=(210, 208, 208), o=(78, 76, 90)), dict(f=(96, 60, 44), w=(200, 160, 116), o=(60, 38, 32)), dict(f=(214, 190, 150), w=FELLW, o=(160, 124, 86))]
    for i, (x, y, s) in enumerate(((150, 210, .62), (410, 180, .62), (680, 180, .62), (930, 210, .62), (280, 390, .80), (800, 390, .80), (540, 470, 1.0))): e = E(.7 + .07 * i, mitte=(x, y + 300), weg=lambda t, i=i: (0, 8 * math.sin(t * 8 + i * 2), 1, .03 * math.sin(t * 5 + i), 1)); hund(e, form(x, y, s), 1, "offen", "zunge" if i % 2 == 0 else "zu", True, 0, P[(i + 4) % 5 if i < 6 else 0]); L.append(e)
    return L
def s42():
    L = [rose(1.0, 87)]; b = E(.5); b.s([(540, -60), (540, 60)], 18, OCKER, False, False); b.s([(110, 90), (300, 140), (540, 60), (780, 140), (970, 90)], 24, OCKER, True, False); [kerze(b, None, x, y - 90, 70, 24) for x, y in ((110, 90), (330, 130), (750, 130), (970, 90))]; L.append(b); L.append(licht(540, 120, 620, k=.5)); 
    for i, (x, m) in enumerate(((160, "froh"), (490, "auf"), (820, "froh"))): e = E(1.0, mitte=(x + 80, 110), weg=lambda t, i=i: (0, 0, 1, .10 * math.sin(t * 3.4 + i * 1.6), 1)); affe(e, form(x, 330 + (i == 1) * 20, .66, i == 1 and False), True, ((120, 78, 50), (92, 76, 80), (160, 104, 56))[i], m); L.append(e)
    V = seit("drei Affen", "fünf Katzen") - .1; C = (((206, 124, 60), (112, 58, 40)), ((60, 56, 70), (28, 26, 36)), ((214, 200, 180), (140, 120, 108)), ((130, 128, 140), (66, 64, 78)), ((226, 172, 104), (150, 92, 54)))
    for i in range(5): k = E(1.15, mitte=(130 + i * 205, 800), weg=lambda t, i=i: (0, 420 * (1 - weich((t - V - i * .07) / .25)), 1, 0, 1 if t > V else 0)); katze(k, form(120 + i * 208, 640 + (i % 2) * 24, .68), *C[i]); L.append(k)
    return L
def s44():
    L = [grund((140, 186, 200), (226, 196, 156), 89, .3)]; L.append(licht(540, 320, 660)); b = E(.9); b.s([(-60, 700), (540, 690), (1140, 706)], 46, BRETT2, True, False); b.s([(-60, 690), (540, 680), (1140, 696)], 16, BRETT); L.append(b); T_ = (0, seit("ein Adler", "eine Krähe") - .1, seit("ein Adler", "ein Falke") - .1)
    for i, (x, s, a) in enumerate(((220, .82, "adler"), (560, .72, "kraehe"), (845, .78, "falke"))): e = E(1.0 + i * .03, mitte=(x, 680), weg=lambda t, i=i: (0, -500 * (1 - weich((t - T_[i]) / .3)) if i else 0, 1, .02 * math.sin(t * 5 + i), 1 if t >= T_[i] else 0)); vogel(e, form(x, 680 - 350 * s, s), a); L.append(e)
    return L
def s46():
    L = [honig(1.0, 91)]; b = E(.3); b.f([(-80, -80), (1160, -80), (1160, 760), (-80, 760)], (196, 108, 96), False); [(b.f([(x, 130), (x + 210, 130), (x + 210, 480), (x, 480)], OCKER, False), b.f([(x + 24, 154), (x + 186, 154), (x + 186, 456), (x + 24, 456)], c, False)) for x, c in ((60, FL), (435, BLAUG), (810, ROSE2))]; b.f([(-80, 740), (1160, 740), (1160, 770), (-80, 770)], FELLW, False)
    for j, (y0, y1) in enumerate(((770, 830), (830, 920), (920, 1050), (1050, 1240), (1240, 1500), (1500, 1950))):
        for i in range(-8, 9): k0, k1 = 60 + (y0 - 770) * .5, 60 + (y1 - 770) * .5; b.f([(540 + i * k0, y0), (540 + (i + 1) * k0, y0), (540 + (i + 1) * k1, y1), (540 + i * k1, y1)], FELLW if (i + j) % 2 else (62, 52, 66), False)
    L.append(b); L.append(licht(540, 400, 760)); v = E(1.15, mitte=(540, 300), weg=lambda t: (-330 + 210 * t, 40 * math.sin(t * 6), 1, .1 * math.sin(t * 6), 1)); f = form(560, 280, 1.0); k_ = (30, 30, 42); v.f(f([(-60, -10), (-150, -150), (-250, -210), (-190, -120), (-210, -110), (-150, -60), (-40, 20)]), mal(k_, .7), False); v.f(f([(-250, 50), (-130, 0), (0, -34), (90, -40), (140, -24), (150, 6), (90, 30), (-20, 44), (-140, 34), (-240, 84), (-226, 62)]), k_); v.f(f([(136, -26), (210, -2), (140, 12)]), (120, 116, 120), False); v.f(f([(70, -20), (90, -170), (60, -300), (36, -210), (14, -270), (-6, -190), (-40, -236), (-44, -150), (-86, -170), (-70, -20)]), mal(k_, 1.7), False); v.f(f(kreis(112, -18, 8)), FELLW); L.append(v)
    g = E(.9, mitte=(700, 800), weg=lambda t: (560 - 240 * t, -40 * abs(math.sin(t * 7)), 1, .05 * math.sin(t * 7), 1)); hundseite(g, 480, 880, .62, True, .9, C=dict(f=(176, 116, 64), w=FELLW, o=(120, 74, 44))); L.append(g); h = E(1.1, mitte=(400, 1000), weg=lambda t: (-330 + 220 * t, -50 * abs(math.sin(t * 6)), 1, .06 * math.sin(t * 6), 1)); hundseite(h, 420, 1090, .92, False, 1.0); affe(h, form(400, 560, .55), False); L.append(h); k = E(1.25, mitte=(900, 1100), weg=lambda t: (200 - 60 * t, 0, 1, .02 * math.sin(t * 8), 1)); katze(k, form(860, 900, .72), (130, 128, 140), (66, 64, 78)); L.append(k); return L
def s47():
    L = [gruen(.95, 93)]; L.append(licht(500, 440, 680)); e = E(1.0, mitte=(500, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 5), 1)); mann(e, form(500, 520, 1.12), 1, "gross", "ernst", 14, **SH); L.append(e); b = E(1.15); f = form(420, 1010, 1.0, dreh=-.06); b.f(f([(-280, -140), (280, -140), (280, 160), (-280, 160)]), PAPIER, False); b.s(f([(-280, -140), (0, 30), (280, -140)]), 9, PAPIER2, False, False); b.f(f(kreis(0, 30, 54)), ROT); b.f(f(kreis(-3, 26, 34)), mal(ROT, .7)); L.append(b)
    q = E(1.3, mitte=(1000, 500), weg=lambda t: (420 * (1 - weich((t - .9) / .5)), 0, 1, .03 * math.sin(t * 6), 1)); pfau(q, form(930, 640, 1.0), False); L.append(q); return L
def treppe(L, y0=420):
    b = E(.5); b.f([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)], (184, 96, 88), False); b.f(bogen(540, 520, 210, 440), OCKER); b.f(bogen(540, 520, 180, 400), (178, 214, 214))
    for i in range(7): y, w = y0 + 90 + i * 110, 330 + i * 66; b.f([(540 - w, y), (540 + w, y), (540 + w + 20, y + 30), (540 - w - 20, y + 30)], MARM, False); b.f([(540 - w - 20, y + 30), (540 + w + 20, y + 30), (540 + w + 20, y + 112), (540 - w - 20, y + 112)], mal(MARM, .68), False); b.f([(540 - w * .5, y), (540 + w * .5, y), (540 + w * .5 + 8, y + 112), (540 - w * .5 - 8, y + 112)], ROT, False); b.f([(540 - w * .5 - 8, y + 30), (540 + w * .5 + 8, y + 30), (540 + w * .5 + 8, y + 112), (540 - w * .5 - 8, y + 112)], mal(ROT, .66), False)
    L.append(b)
def s48():
    L = []; treppe(L); L.append(licht(540, 340, 700))
    for i, (x, y, s) in enumerate(((330, 440, .46), (750, 440, .46), (200, 700, .62), (880, 700, .62), (540, 780, .92))): e = E(.7 + .1 * i, mitte=(x, y + 280 * s), weg=lambda t, i=i: (0, 0, .4 + .6 * weich((t - .2 * i + .3) / .3) , .02 * math.sin(t * 3 + i), 1)); pfau(e, form(x, y, s)); L.append(e)
    return L
def s49():
    L = []; treppe(L, 300); L.append(licht(540, 400, 700)); V = seit("zwei Perlhühner", "ein ägyptischer"); [L.append(e) for e in ()]
    for i, (x, y, s, fl) in enumerate(((250, 820, 1.05, False), (560, 900, 1.05, True))): e = E(1.0 + .1 * i, mitte=(x, y + 280), weg=lambda t, i=i: (12 * math.sin(t * 2 + i), -12 * abs(math.sin(t * 6 + i)), 1, .03 * math.sin(t * 6 + i), 1)); perlhuhn(e, form(x, y, s, fl)); L.append(e)
    k = E(1.2, mitte=(830, 1100), weg=lambda t: (500 * (1 - weich((t - V + .2) / .4)), 0, 1, .015 * math.sin(t * 3), 1)); kranich(k, form(830, 620, 1.0, True)); L.append(k); return L
def s50():
    L = [nacht(1.15, 95)]; b = E(.3); mond(b, 800, 230, 100); [baum(b, x, 1000, 1.0, (30, 34, 52)) for x in (60, 1030)]; wiese(b, 960, (44, 66, 72)); L.append(b); L.append(E(.1, True).schein(800, 230, 640, (170, 196, 255), .5)); e = E(.9); monument(e, form(740, 1060, .82), col=(196, 206, 222)); L.append(e); g = E(1.1, mitte=(300, 900), weg=wipp(.01, 1.6)); byron(g, form(290, 610, .95), 1, "zu", "ernst", 0, True, (92, 40, 60)); L.append(g); return L
def s51():
    L = [grund((166, 180, 186), (120, 118, 128), 97, .4)]; e = E(.6); wiese(e, 960, (92, 116, 82)); C = (168, 152, 140); p = e.f([(330, 990), (330, 260), (600, 260), (600, 990)], C, False); e.in_(p, [(500, 200), (640, 200), (640, 1000), (500, 1000)], mal(C, .6), False); [e.f([(x, 214), (x + 40, 214), (x + 40, 262), (x, 262)], C if x < 500 else mal(C, .6), False) for x in range(326, 600, 58)]; e.f([(600, 990), (600, 600), (680, 520), (980, 520), (1030, 600), (1030, 990)], mal(C, .82), False); e.f([(580, 610), (670, 490), (990, 490), (1060, 610)], (92, 80, 92), False); [e.f(bogen(x, 860, 40, 190), (52, 44, 58)) for x in (700, 820, 940)]; e.f(bogen(465, 480, 40, 160), (52, 44, 58)); e.f(kreis(465, 590, 48), FELLW); e.s([(465, 590), (465, 556)], 7, TINTE, False); e.s([(465, 590), (490, 600)], 7, TINTE, False); e.f(bogen(465, 990, 74, 230), (52, 40, 50)); e.rillen(p, 0, 46, 5, mal(C, .6), 0, 1, 2)
    for x, y in ((130, 1010), (230, 1050), (760, 1050), (930, 1030)): e.f([(x - 40, y), (x - 40, y - 90), (x, y - 120), (x + 40, y - 90), (x + 40, y)], (140, 140, 148))
    L.append(e); L.append(licht(465, 420, 560, k=.35)); b = E(1.1); baum(b, 90, 1200, 1.2, (40, 34, 44)); L.append(b); return L
def s52():
    L = [grund((130, 194, 220), (220, 226, 186), 99, .25)]; b = E(.3); [baum(b, x, 960, s, (92, 62, 48), False, (74, 138, 78)) for x, s in ((90, .95), (980, 1.0))]; wiese(b, 940, (104, 158, 84)); L.append(b); L.append(licht(540, 380, 720)); e = E(.9); monument(e, form(540, 1010, .88)); L.append(e); g = E(1.1, mitte=(850, 1100), weg=atmen); figur(g, 200, 1160, .52, (206, 84, 70), (120, 74, 46), schritt=.4); hundseite(g, 840, 1170, .50, True, 0, C=dict(f=(214, 160, 90), w=FELLW, o=(160, 104, 56))); L.append(g); return L
def s53():
    L = [honig(1.0, 101)]; L.append(licht(540, 420, 760)); b = E(.4); wiese(b, 1000, (110, 122, 78)); L.append(b); e = E(1.0); monument(e, form(360, 1060, .86)); L.append(e); q = E(1.05, mitte=(850, 1040), weg=auf(.5, .25)); q.f([(720, 1060), (740, 900), (980, 900), (1000, 1060)], mal(MARM, .8), False); q.f([(740, 900), (980, 900), (980, 922), (740, 922)], MARM, False); q.text((860, 976), "BYRON", FB(56), TINTE); L.append(q); d = E(1.1, weg=lambda t: (0, 0, 1, 0, weich((t - .9) / .2))); [d.s([(x, 262), (x + 34, 262)], 9, ROT, False, False) for x in range(480, 980, 56)]; d.s([(860, 870), (860, 300)], 13, ROT, False, False); d.f([(860, 270), (832, 326), (888, 326)], ROT, False); d.f([(860, 892), (832, 838), (888, 838)], ROT, False); L.append(d); return L
def s54():
    L = [rose(1.05, 103)]; b = E(.4); b.f([(60, 90), (400, 90), (400, 400), (60, 400)], FELLW, False); b.f([(90, 120), (370, 120), (370, 370), (90, 370)], (150, 196, 204), False); b.f([(-60, 640), (1140, 640), (1140, 1500), (-60, 1500)], BLAUG); b.f([(-60, 640), (1140, 640), (1140, 700), (-60, 700)], mal(BLAUG, 1.3)); L.append(b); L.append(licht(540, 420, 700, k=.5)); e = E(1.0, mitte=(400, 900), weg=wipp(.02, 2)); mann(e, form(380, 500, 1.02, dreh=.10), 1, "zu", "froh", 0, (232, 178, 96), (130, 70, 44), HR, "frau"); L.append(e)
    h = E(1.1, mitte=(740, 1000), weg=wipp(.025, 3, 1)); hund(h, form(740, 560, 1.12, dreh=-.08), 1, "offen", "zunge", True, 0, dict(f=(206, 146, 78), w=(250, 232, 200), o=(156, 98, 52))); L.append(h); a = E(1.2, mitte=(600, 900), weg=wipp(.02, 2)); arm(a, [(150, 1080), (400, 1010), (700, 900)], 110, (232, 178, 96)); a.f(kreis(730, 890, 58), HR["h"]); [finger(a, [(740, 856 + i * 32), (830, 850 + i * 34)], 32, HR["h"]) for i in range(4)]; L.append(a); return L
def s55():
    L = [nacht(1.2, 105)]; b = E(.2); mond(b, 560, 680, 290, (252, 226, 170)); L.append(b); L.append(E(.1, True).schein(560, 680, 760, (255, 214, 150), .5)); r = np.random.default_rng(6); s = E(.1, weg=lambda t: (0, 0, 1, 0, .6 + .4 * math.sin(t * 3))); [s.f(kreis(x, y, q, n=6), FELLW) for x, y, q in zip(r.uniform(0, W, 40), r.uniform(0, 700, 40), r.uniform(2, 6, 40)) if math.hypot(x - 560, y - 560) > 360]; L.insert(1, s); w = E(.6); wiese(w, 960, (30, 44, 52)); L.append(w)
    g = E(1.0, mitte=(560, 1000), weg=lambda t: (-20 + 26 * t, 6 * abs(math.sin(t * 4)), 1, 0, 1)); baerlauf(g, 290, 985, .68, B=(46, 32, 34), D=(24, 18, 24)); figur(g, 580, 985, .52, (28, 34, 44), (20, 16, 24), schritt=.8); hundseite(g, 780, 990, .42, gang=.35, C=dict(f=(20, 18, 28), w=(120, 112, 110), o=(20, 18, 28))); L.append(g); return L


PLAN = [("s01", None, "staub", ""), ("s02", "an die Universität", "staub", "hart"), ("s03", "Der Student heißt", "staub", "tinte"), ("s04", "und wird später", "gold", "hart"), ("s05", "Sein bester", "staub", "hart"), ("s06", "Den darf", "", "hart"), ("s07", "Also liest", "staub", "hart"), ("s08", "die Hausordnung", "", "hart"),
        ("s09", "Im Herbst", "", "tinte"), ("s10", "Ich habe einen", "gold", "hart"), ("s11", "einen zahmen", "staub", "schlag"), ("s12", "An der Universität", "staub", "hart"), ("s13", "Byron antwortet", "", "hart"), ("s14", "der Bär solle", "gold", "hart"), ("s15", "Das ist frech", "", "hart"), ("s16", "Ob der Bär", "", "blende"), ("s17", "bezweifeln manche", "staub", "hart"), ("s18", "Dass es ihn", "", "hart"),
        ("s19", "Nach dem Studium", "staub", "tinte"), ("s20", "ein halb verfallenes", "regen", "hart"), ("s21", "Dort darf", "gold", "hart"), ("s22", "Doch im November", "regen", "blende"), ("s23", "Die Krankheit", "glut", "hart"), ("s24", "und ein Biss", "", "hart"), ("s25", "Trotzdem pflegt", "staub", "tinte"), ("s26", "Boatswain wird", "staub", "blende"),
        ("s27", "Byron hat zu", "", "tinte"), ("s28", "Für seinen Hund", "staub", "hart"), ("s29", "Darauf steht", "nebel", "hart"), ("s30", "Schönheit ohne", "gold", "hart"), ("s31", "Kraft ohne", "", "hart"), ("s32", "Mut ohne", "regen", "hart"), ("s33", "und alle Tugenden", "gold", "hart"), ("s34", "Geschrieben hat", "staub", "hart"), ("s35", "und Byron gefiel", "", "hart"),
        ("s36", "Danach werden", "", "schlag"), ("s37", "Jahre später", "gold", "tinte"), ("s38", "und bekommt Besuch", "staub", "hart"), ("s39", "Der zählt", "", "hart"), ("s40", "Zehn Pferde", "staub", "hart"), ("s41", "acht riesige", "", "hart"), ("s42", "drei Affen", "", "hart"), ("s44", "ein Adler", "staub", "hart"), ("s46", "Bis auf", "", "hart"), ("s47", "Kaum ist", "", "hart"), ("s48", "Auf der Treppe", "gold", "hart"), ("s49", "zwei Perlhühner", "", "hart"),
        ("s50", "Begraben werden", "nebel", "tinte"), ("s51", "Daraus wurde", "nebel", "hart"), ("s52", "Boatswains Grabmal", "gold", "blende"), ("s53", "und ist größer", "staub", "hart"), ("s54", "Schick das", "gold", "hart"), ("s55", "das wichtigste", "gold", "blende")]
ZITATE = [("Ich habe einen", "Bären", "Lord Byron", "Brief an Elizabeth Pigot, 1807"), ("Schönheit ohne", "Laster", "Inschrift auf dem Hundegrab", "von John Cam Hobhouse, 1808"), ("Zehn Pferde", "Falke", "Percy Bysshe Shelley", "Brief aus Ravenna, 1821")]
TITEL = ("s03", [("LORD BYRON", 226, "GARABD.TTF", 118, 10, False), ("CAMBRIDGE 1807", 326, "GARABD.TTF", 48, 9, True)]); SCHLUSS = [("Über Bären", 196, "GARAIT.TTF", 84, 0, False), ("stand da nichts.", 288, "GARAIT.TTF", 84, 0, False)]
ZEITEN = {}; STOESSE = [("sind in seinem College verboten", 5, 0), ("Zehn Pferde", 0, 0)]; ERSETZEN = {"achtzehnhundertsieben": "1807", "achtzehnhundertacht": "1808"}; STICH = (1.03, 1.0, .95)
