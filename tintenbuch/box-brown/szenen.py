"""Henry Box Brown 1849: Indigo, Kiefernholz und Stempelrot. Eigene Figuren: Brown, seine Familie, Besitzer, Reisende, Abolitionisten; die Kiste von außen, im Schnitt, kopfüber und im Rampenlicht."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
BR = dict(h=(158, 100, 66), s=(98, 56, 40), t=(44, 24, 24), l=(122, 58, 50), b=(26, 18, 20))      # Henry Brown
HE = dict(h=(232, 182, 144), s=(158, 98, 74), t=(30, 18, 22), l=(168, 74, 66), b=(92, 62, 44))
KI, KI2, KI3 = (222, 164, 92), (150, 96, 50), (74, 44, 28)      # Kiefernholz
IND, IND2 = (56, 78, 142), (14, 18, 44)
ROT, ROT2 = (198, 46, 38), (112, 22, 28)
JA, WE = (74, 96, 150), (188, 128, 58)
PAPIER, PAPIER2, TINTE = (242, 230, 200), (176, 156, 120), (34, 28, 40)
SONNE, EISEN, EISEN2 = (255, 196, 96), (150, 158, 172), (74, 82, 98)
FB = lambda g: schrift("GARABD.TTF", g)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
blau = lambda hell=1.0, seed=3: grund(mal(IND, hell), mal(IND2, hell), seed, .5)
warm = lambda hell=1.0, seed=5: grund(mal((206, 122, 54), hell), mal((52, 22, 30), hell), seed, .45)
rot_ = lambda hell=1.0, seed=7: grund(mal((150, 40, 38), hell), mal((36, 10, 20), hell), seed, .55)


# ── Köpfe ──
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


def haar_b(e, f, seite=1):
    """Browns kurzes krauses Haar mit Koteletten"""
    K = (36, 26, 30); q = [(-118, -40), (-128, -96), (-104, -160), (-52, -198), (0, -206), (52, -198), (104, -160), (128, -96), (118, -40), (100, -96), (62, -126), (0, -132), (-62, -126), (-100, -96)]; e.f(f(q), K)
    for i, a in enumerate(np.linspace(math.radians(188), math.radians(352), 13)): e.f(f(kreis(112 * math.cos(a), -88 + 104 * math.sin(a), 22)), K); e.s(f([(100 * math.cos(a) - 9, -92 + 92 * math.sin(a)), (100 * math.cos(a), -100 + 92 * math.sin(a)), (100 * math.cos(a) + 9, -92 + 92 * math.sin(a))]), 5 * f.s, (92, 70, 70) if math.cos(a) * seite < .3 else (54, 40, 44))
    for v in (-1, 1): e.f(f([(v * 122, -60), (v * 102, -70), (v * 104, 0), (v * 100, 44), (v * 114, 40)]), K)


def jacke(e, f, farbe=JA, weste=WE, seite=1, lang=1400, tuch=ROT):
    s = f.s; p = e.f(f([(-60, 180), (-140, 226), (-290, 280), (-372, 440), (-400, lang), (400, lang), (372, 440), (290, 280), (140, 226), (60, 180)]), farbe)
    e.in_(p, f([(seite * 90, 100), (seite * 120, 420), (seite * 90, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .5)); e.in_(p, f([(seite * 240, 100), (seite * 244, 480), (seite * 210, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .2)); e.rillen(p, .2, 30 * s, 9 * s, mal(farbe, .25), 1 if seite > 0 else 0, .5)
    e.f(f([(-82, 210), (82, 210), (0, 560)]), (240, 232, 214), False); q = e.f(f([(-96, 330), (0, 560), (96, 330), (120, lang), (-120, lang)]), weste, False); e.in_(q, f([(seite * 20, 300), (seite * 300, 300), (seite * 300, lang), (seite * 20, lang)]), mal(weste, .5), False)
    for v in (-1, 1): e.f(f([(v * 76, 196), (v * 150, 226), (v * 176, 390), (v * 120, 430), (v * 100, 640), (v * 96, 340)]), mal(farbe, 1.25 if v != seite else .42), False)
    for y in range(620, 900, 80): e.f(f(kreis(0, y, 11)), mal(weste, .35))
    e.f(f([(-70, 190), (0, 222), (70, 190), (78, 236), (0, 268), (-78, 236)]), tuch); e.f(f([(-14, 236), (14, 236), (44, 340), (-30, 330)]), mal(tuch, .75))


def hals(e, f, C): e.f(f([(-58, 110), (58, 110), (72, 250), (-72, 250)]), C["s"], False)
def brown(e, f, seite=1, augen="offen", mund="ernst", blickx=0, koerper=True, adern=False, farbe=JA):
    if koerper: hals(e, f, BR); jacke(e, f, farbe, seite=seite)
    kopf(e, f, BR, seite, augen, mund, blickx, adern=adern); haar_b(e, f, seite)


def zylinder(e, f, col=(34, 36, 50), band=ROT, h=250, seite=1):
    p = e.f(f([(-118, -120), (-128, -120 - h), (0, -136 - h), (128, -120 - h), (118, -120)]), col, False); e.in_(p, f([(seite * 40, 0), (seite * 40, -500), (seite * 300, -500), (seite * 300, 0)]), mal(col, .35), False); e.s(f([(-90, -140), (-98, -110 - h)]), 12 * f.s, mal(col, 2.0)); e.f(f([(-120, -120), (120, -120), (122, -164), (-122, -164)]), band, False); e.f(f([(-196, -128), (-90, -112), (0, -106), (90, -112), (196, -128), (180, -96), (0, -78), (-180, -96)]), mal(col, 1.25))
def schlapphut(e, f, col=(92, 74, 58)):
    e.f(f([(-120, -110), (-112, -200), (-50, -236), (0, -216), (50, -236), (112, -200), (120, -110)]), col); e.f(f([(20, -110), (30, -220), (50, -236), (112, -200), (120, -110)]), mal(col, .5)); e.f(f([(-120, -112), (120, -112), (118, -146), (-118, -146)]), mal(col, .3), False); e.f(f([(-214, -108), (-100, -124), (0, -116), (100, -124), (214, -108), (170, -76), (0, -84), (-170, -76)]), mal(col, 1.15))
def mann(e, f, art="zylinder", bart="koteletten", farbe=(70, 60, 74), seite=1, augen="offen", mund="ernst", blickx=0, C=HE, haar=(110, 74, 48), weste=(120, 60, 54), koerper=True):
    if koerper: hals(e, f, C); jacke(e, f, farbe, weste, seite, tuch=(238, 232, 220))
    if bart == "voll": e.f(f([(-122, 10), (-128, 90), (-90, 200), (0, 262), (90, 200), (128, 90), (122, 10)]), haar)
    kopf(e, f, C, seite, augen, mund, blickx, alt=True)
    if C is BR: haar_b(e, f, seite)
    else: e.f(f([(-122, -20), (-134, -100), (-90, -178), (0, -204), (90, -178), (134, -100), (122, -20), (104, -96), (40, -128), (-50, -120), (-104, -90)]), haar)
    if bart in ("koteletten", "voll"):
        for v in (-1, 1): q = e.f(f([(v * 128, -60), (v * 100, -40), (v * 98, 40), (v * 72, 96 if bart == "koteletten" else 150), (v * 96, 160), (v * 140, 90)]), haar if v != seite else mal(haar, .5)); e.rillen(q, 1.4, 16 * f.s, 5 * f.s, mal(haar, .4), 1, .4, 4)
    if bart == "schnauz": e.f(f([(0, 80), (40, 78), (82, 104), (40, 104), (0, 96), (-40, 104), (-82, 104), (-40, 78)]), haar)
    if bart == "voll": q = e.f(f([(-98, 90), (-60, 150), (0, 152), (60, 150), (98, 90), (84, 200), (0, 258), (-84, 200)]), haar); e.rillen(q, 1.57, 18 * f.s, 6 * f.s, mal(haar, .4), 1, .4, 6)
    if art == "zylinder": zylinder(e, f, seite=seite)
    elif art == "schlapp": schlapphut(e, f)


# ── Hände ──
def arm(e, pts, w, col, seite=1): e.s(pts, w + 10, SCHWARZ, True, False); e.s(pts, w, col, True, False); e.s([(x, y + w * .28) for x, y in pts], w * .34, mal(col, .45), True, False)
def finger(e, pts, w, h): e.s(pts, w + 9, SCHWARZ, True, False); e.s(pts, w, h, True, False); p = pts[-1]; e.f(kreis(p[0], p[1], w * .5), h)
def faust(e, f, C=BR, aermel=JA, v=1, lang=700):
    """Geballte Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-66, 90), (66, 90), (120, lang), (-120, lang)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (170, lang + 20), (20, lang + 20)]), mal(aermel, .5), False); e.s(m([(-70, 104), (70, 104)]), 26 * s, (236, 228, 210), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), C["h"]); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), C["s"])
    for y in (-46, -10, 26, 58): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), C["h"]); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, C["t"])
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, C["t"]); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, C["h"])
def langhand(e, f, C=BR, aermel=JA, auf=False, lang=900):
    """Waagerechte Hand, Finger nach rechts, Handgelenk bei (-90, 0); auf: Handfläche nach oben"""
    s = f.s; q = e.f(f([(-80, -58), (-lang, -110), (-lang, 130), (-80, 66)]), aermel, False); e.in_(q, f([(-60, 14), (-lang, 20), (-lang, 160), (-60, 90)]), mal(aermel, .45), False); e.s(f([(-86, -62), (-86, 70)]), 30 * s, (236, 228, 210), False, False)
    F = [[(40, y), (120, y + (2 if not auf else 8)), (196 - abs(i - 1) * 14, y + (14 if not auf else -6))] for i, y in enumerate((-34, -8, 18, 42))]
    for p in F: finger(e, f(p), 30 * s, C["h"])
    p = e.f(f([(-84, -50), (0, -62), (62, -48), (74, 10), (58, 56), (-10, 66), (-84, 56)]), C["h"]); e.in_(p, f([(-100, 20), (100, 10), (100, 90), (-100, 90)]), C["s"]); finger(e, f([(-30, -40), (30, -78), (92, -84)]), 32 * s, C["h"])


# ── Die Kiste ──
def bretter(e, f, x0, y0, x1, y1, n, quer=True, seed=1, hell=1.0):
    """Bretterwand aus n Brettern"""
    r = np.random.default_rng(seed); s = f.s
    for i in range(n):
        if quer: a = [(x0, y0 + (y1 - y0) * i / n + 4), (x1, y0 + (y1 - y0) * i / n + 4), (x1, y0 + (y1 - y0) * (i + 1) / n - 4), (x0, y0 + (y1 - y0) * (i + 1) / n - 4)]
        else: a = [(x0 + (x1 - x0) * i / n + 4, y0), (x0 + (x1 - x0) * (i + 1) / n - 4, y0), (x0 + (x1 - x0) * (i + 1) / n - 4, y1), (x0 + (x1 - x0) * i / n + 4, y1)]
        c = mal(KI, hell * r.uniform(.86, 1.02)); p = e.f(f(a), c, False); xa, ya, xb, yb = a[0][0], a[0][1], a[2][0], a[2][1]
        for _ in range(3):
            if quer: y = r.uniform(ya + 14, yb - 14); u = r.uniform(xa, xa + (xb - xa) * .5); w = r.uniform(.25, .5) * (xb - xa); e.s(f([(u, y), (u + w * .5, y + r.uniform(-7, 7)), (u + w, y)]), 5 * s, mal(KI2, hell))
            else: x = r.uniform(xa + 14, xb - 14); u = r.uniform(ya, ya + (yb - ya) * .5); w = r.uniform(.25, .5) * (yb - ya); e.s(f([(x, u), (x + r.uniform(-7, 7), u + w * .5), (x, u + w)]), 5 * s, mal(KI2, hell))
def leiste(e, f, x0, y0, x1, y1, hell=1.0):
    """Randleiste mit Nägeln"""
    s = f.s; e.f(f([(x0 - 5, y0 - 5), (x1 + 5, y0 - 5), (x1 + 5, y1 + 5), (x0 - 5, y1 + 5)]), SCHWARZ, False); e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), mal(KI, 1.1 * hell), False)
    if x1 - x0 > y1 - y0: e.f(f([(x0, y1 - (y1 - y0) * .3), (x1, y1 - (y1 - y0) * .3), (x1, y1), (x0, y1)]), mal(KI2, hell), False); N = [(x, (y0 + y1) / 2 - 4) for x in np.linspace(x0 + 26, x1 - 26, 5)]
    else: e.f(f([(x1 - (x1 - x0) * .3, y0), (x1, y0), (x1, y1), (x1 - (x1 - x0) * .3, y1)]), mal(KI2, hell), False); N = [((x0 + x1) / 2 - 4, y) for y in np.linspace(y0 + 70, y1 - 70, 3)]
    for x, y in N: e.f(f(kreis(x, y, 8)), KI3)
def rahmen(e, f, b, h, w=56, hell=1.0): leiste(e, f, -b, -h, -b + w, h, hell); leiste(e, f, b - w, -h, b, h, hell); leiste(e, f, -b, -h, b, -h + w, hell); leiste(e, f, -b, h - w, b, h, hell)
def pfeil(e, f, x, y, g=1.0, col=ROT): e.f(f([(x + a * g, y + c * g) for a, c in ((0, -130), (90, -20), (34, -20), (34, 120), (-34, 120), (-34, -20), (-90, -20))]), col, False)
def kiste(e, f, b=380, h=330, spalt=None, hell=1.0, pf=True, seed=1):
    """Kiste von vorn, Mitte (0, 0). spalt = (y0, y1): offener Schlitz zwischen den Brettern"""
    if spalt: bretter(e, f, -b, -h, b, spalt[0], 2, seed=seed, hell=hell); bretter(e, f, -b, spalt[1], b, h, 2, seed=seed + 1, hell=hell)
    else: bretter(e, f, -b, -h, b, h, 5, seed=seed, hell=hell)
    rahmen(e, f, b, h, 52, hell)
    if pf: pfeil(e, f, 0, 0, h / 230)
def ktext(e, f, x, y, t, g, col=ROT2, dreh=0): X, Y = f([(x, y)])[0]; e.text((X, Y), t, FB(int(g * f.s)), col, dreh=dreh)


def kauern(e, f, augen="offen", mund="ernst", blickx=0, adern=False, seite=1):
    """Brown mit angezogenen Knien, Platz etwa 600 breit, y -330 bis 420"""
    s = f.s; g = form(*f([(0, -130)])[0], s * .96, dreh=math.atan2(f([(1, 0)])[0][1] - f([(0, 0)])[0][1], f([(1, 0)])[0][0] - f([(0, 0)])[0][0]))
    e.f(f([(-60, 30), (-170, 70), (-270, 150), (-300, 420), (300, 420), (270, 150), (170, 70), (60, 30)]), JA); e.f(f([(60, 30), (170, 70), (270, 150), (300, 420), (80, 420)]), mal(JA, .4)); e.f(f([(-56, 30), (56, 30), (0, 150)]), (240, 232, 214), False)
    kopf(e, g, BR, seite, augen, mund, blickx, adern=adern); haar_b(e, g, seite); e.f(f([(-64, 62), (0, 88), (64, 62), (70, 96), (0, 122), (-70, 96)]), ROT)
    H1 = (168, 152, 134)
    for v in (-1, 1):
        q = e.f(f([(v * 22, 210), (v * 44, 142), (v * 104, 118), (v * 160, 150), (v * 172, 230), (v * 146, 400), (v * 40, 400)]), H1 if v != seite else mal(H1, .5)); e.s(f([(v * 50, 176), (v * 104, 146), (v * 146, 176)]), 8 * s, mal(H1, 1.3 if v != seite else .75)); [e.s(f([(v * 60, y), (v * 100, y + 14), (v * 140, y)]), 6 * s, mal(H1, .35)) for y in (222, 370)]
        e.f(f([(v * 30, 388), (v * 150, 388), (v * 186, 424), (v * 30, 426)]), (64, 40, 36))
    for v in (-1, 1): e.s(f([(v * 256, 170), (v * 246, 296), (v * 60, 300)]), 76 * s, SCHWARZ, True, False); e.s(f([(v * 256, 170), (v * 246, 296), (v * 70, 300)]), 62 * s, JA if v != seite else mal(JA, .55), True, False)
    for i in range(4): finger(e, f([(-64, 274 + i * 17), (0, 268 + i * 18), (54, 274 + i * 17)]), 16 * s, BR["h"] if i % 2 else mal(BR["h"], .85))


def innen(L, dreh=0, augen="offen", mund="ernst", blickx=0, adern=False, extra=None, zittern=0, y=575, hell=1.0):
    """Schnitt durch die Kiste, Brown darin"""
    f = form(540, y, 1.0, dreh=dreh); w = lambda t: (zittern * math.sin(t * 47), zittern * .6 * math.sin(t * 61), 1, 0, 1)
    b = E(.6); b.f(f([(-420, -460), (420, -460), (420, 470), (-420, 470)]), (30, 22, 34), False); [b.s(f([(x, -460), (x, 470)]), 8, (52, 36, 42), False, False) for x in (-250, -80, 90, 260)]; L.append(b)
    p = f([(-410, -240)])[0]; q = f([(380, 330)])[0]; q2 = f([(380, 40)])[0]; L.append(E(.65, True, flacker=.1).strahl([p, q2, q], (255, 200, 120), .75 * hell, 18)); L.append(E(.65, True).schein(540, y - 40, 560, (200, 140, 90), .35 * hell))
    e = E(.9, weg=w); kauern(e, form(*f([(0, 24)])[0], 1.0, dreh=dreh), augen, mund, blickx, adern); L.append(e)
    if extra: extra(L, f)
    r = E(1.1); rahmen(r, f, 460, 510, 62); L.append(r); return f


# ── Einstellungen ──
def s01():  # die Kiste mit den Augen
    L = [blau(1.15, 3)]; L.append(E(.1, True).schein(540, 520, 800, SONNE, .45)); f = form(540, 620, 1.12); d = E(.8); d.f(f([(-370, -160), (370, -160), (370, 190), (-370, 190)]), (20, 14, 24), False); L.append(d)
    e = E(.85, weg=lambda t: (26 * math.sin(t * 2.4 + .4), 5 * math.sin(t * 5), 1, 0, 1)); brown(e, form(540, 630, 1.12), 1, "offen", "ernst", 0, False); L.append(e)
    k = E(1.0); kiste(k, f, 420, 440, (-118, 96), pf=False); ktext(k, f, 0, -262, "NACH", 74); ktext(k, f, 0, -178, "PHILADELPHIA", 90); L.append(k); return L
def s02():  # der Weg in die Freiheit
    L = [grund((74, 92, 160), (240, 150, 70), 11, .35)]; so = E(.15); so.f(kreis(540, 640, 190, n=40), (255, 226, 150)); L += [so, E(.1, True).schein(540, 640, 900, SONNE, .8)]
    h = E(.3); h.f([(-80, 720), (200, 660), (460, 690), (700, 664), (1160, 716), (1160, 1990), (-80, 1990)], (40, 44, 84)); L.append(h); w = E(.4); w.f([(500, 690), (580, 690), (1000, 1990), (80, 1990)], (196, 138, 84), False); [w.s([(540 + v * 20, 700), (540 + v * 250, 1990)], 16, (110, 70, 58), False, False) for v in (-1, 1)]; L.append(w)
    k = E(1.0, mitte=(540, 690), weg=lambda t: (4 * math.sin(t * 19), 4 * math.sin(t * 23), 1 - .22 * weich(t / 2.2), 0, 1)); f = form(540, 900, .62); kiste(k, f, 380, 330)
    [k.f(kreis(540 + v * 170, 1130, 56, n=24), SCHWARZ) for v in (-1, 1)]; [k.f(kreis(540 + v * 170, 1130, 34, n=24), KI2) for v in (-1, 1)]; L.append(k); return L
def haus(h, x, y, b, hh, c, r, licht=.6, giebel=True):
    h.f([(x, 1990), (x, y - hh), (x + b, y - hh), (x + b, 1990)], c, False); h.f([(x + b * .66, 1990), (x + b * .66, y - hh), (x + b, y - hh), (x + b, 1990)], mal(c, .5), False)
    if giebel: h.f([(x - 12, y - hh + 4), (x + b / 2, y - hh - 80), (x + b + 12, y - hh + 4)], mal(c, .6), False)
    n = max(2, int(b // 62))
    for k in range(n):
        for m in range(int(hh // 95)): h.f([(xx := x + b * (k + .28) / n, yy := y - hh + 34 + m * 90), (xx + 26, yy), (xx + 26, yy + 46), (xx, yy + 46)], SONNE if r.random() < licht else mal(c, .28), False)
def rauch(L, x, y, seed=1, g=1.0, dx=60):
    for i in range(3): e = E(.35, mitte=(x, y), unschaerfe=10, weg=lambda t, i=i: (dx * ((t * .3 + i / 3) % 1), -190 * ((t * .3 + i / 3) % 1), .6 + 1.3 * ((t * .3 + i / 3) % 1), 0, .7 * math.sin(math.pi * ((t * .3 + i / 3) % 1)))); [e.f(kreis(x + a * g, y + b * g, 40 * g), (124, 116, 136)) for a, b in ((0, 0), (34, -22), (-28, -30), (6, -56))]; L.append(e)
def s03():  # Richmond
    L = [grund((62, 70, 130), (226, 126, 66), 13, .4)]; L.append(E(.1, True).schein(540, 900, 800, (255, 160, 80), .5)); r = np.random.default_rng(4); [rauch(L, x, y, i) for i, (x, y) in enumerate(((236, 470), (836, 430)))]
    h = E(.35); [haus(h, x, 900, b, hh, (52, 50, 92), r, .35) for x, b, hh in ((-40, 200, 210), (380, 170, 260), (560, 190, 200), (960, 200, 250))]; L.append(h); h = E(.6)
    for x, y in ((210, 470), (810, 430)): h.f([(x, 960), (x + 10, y), (x + 50, y), (x + 60, 960)], (112, 48, 42), False); h.f([(x + 34, 960), (x + 34, y), (x + 50, y), (x + 60, 960)], (58, 24, 28), False); h.f([(x, y), (x + 60, y), (x + 60, y + 22), (x, y + 22)], (160, 78, 60), False)
    haus(h, 60, 1000, 400, 300, (142, 62, 50), r, .8, False); haus(h, 620, 1000, 420, 330, (124, 54, 48), r, .8, False); L.append(h); w = E(.9); w.f([(-80, 1000), (1160, 1000), (1160, 1990), (-80, 1990)], (44, 54, 104), False); [w.s([(x, y), (x + 60, y + 8), (x + 130, y)], 7, (236, 160, 96)) for x, y in ((80, 1040), (330, 1070), (560, 1034), (800, 1066), (180, 1100), (640, 1100))]; L.append(w); return L
def blattwerk(e, x, y, s=1.0, col=(150, 104, 44), dr=0):
    """Bündel Tabakblätter, oben aufgehängt"""
    for i, (a, l) in enumerate(((-.34, 300), (.34, 300), (-.17, 350), (.17, 350), (0, 380))): f = form(x, y, s, dreh=a * (1.5 if dr else 1) + dr); c = mal(col, (.62, .5, .9, .74, 1.08)[i]); e.f(f([(0, 0), (52, l * .35), (60, l * .65), (0, l), (-60, l * .65), (-52, l * .35)]), c); e.s(f([(0, 10), (0, l * .92)]), 7 * s, mal(c, .5)); [e.s(f([(0, l * q), (v * 42, l * (q + .12))]), 5 * s, mal(c, .55)) for q in (.3, .48, .66) for v in (-1, 1)]
    e.f(form(x, y, s)(kreis(0, 6, 26, 20)), KI3)
def s04():  # die Tabakfabrik
    L = [warm(.8, 17)]; b = E(.4); b.f([(-80, 110), (1160, 110), (1160, 160), (-80, 160)], KI3, False); [blattwerk(b, x, 150, .95, (128, 84, 40)) for x in (70, 270, 470, 670, 870, 1050)]; L.append(b); L.append(E(.4, True).schein(200, 300, 700, SONNE, .4))
    e = E(.9); brown(e, form(620, 540, 1.12), 1, "offen", "ernst", -10); L.append(e); t = E(1.15, mitte=(300, 1000), weg=lambda t: (0, 0, 1, .03 * math.sin(t * 2.2), 1)); blattwerk(t, 250, 850, 1.05, (206, 150, 58), math.pi); faust(t, form(250, 890, .8, dreh=.05)); L.append(t); return L
def kettenglied(e, pts, r=22):
    q = kurve(pts, False); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    for i, u in enumerate(np.linspace(0, c[-1], int(c[-1] / (r * 1.6)))):
        x, y = np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1]); e.s(kreis(x, y, r, r * (.72 if i % 2 else .4)) + [(x + r, y)], r * .55, SCHWARZ, True, False); e.s(kreis(x, y, r, r * (.72 if i % 2 else .4)) + [(x + r, y)], r * .36, EISEN if i % 2 else EISEN2, True, False)
def s05():  # versklavt
    L = [rot_(.9, 19)]; L.append(E(.1, True).schein(540, 460, 700, (255, 120, 80), .4)); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, 40 * (1 - weich(t * 4)), 1, 0, 1)); [faust(e, form(540 + v * 230, 480, 1.35, dreh=v * .06), v=-v, lang=1200) for v in (-1, 1)]
    for v in (-1, 1): f = form(540 + v * 222, 640, 1.3, dreh=v * .06); e.f(f([(-90, -34), (90, -34), (96, 40), (-96, 40)]), SCHWARZ, False); e.f(f([(-84, -27), (84, -27), (89, 33), (-89, 33)]), EISEN, False); e.f(f([(20, -27), (84, -27), (89, 33), (22, 33)]), EISEN2, False); [e.f(f(kreis(x, 3, 9)), SCHWARZ) for x in (-56, 0, 56)]
    kettenglied(e, [(400, 680), (450, 790), (540, 830), (630, 790), (680, 680)], 27); L.append(e); return L
def muenze(e, x, y, r=34): e.f(kreis(x, y, r + 5), SCHWARZ); e.f(kreis(x, y, r), GOLD); e.s(kreis(x, y, r * .68) + [(x + r * .68, y)], 5, GOLD2, True, False); e.s([(x - r * .5, y - r * .5), (x - r * .1, y - r * .72)], 7, (255, 240, 190))
def s06():  # er bezahlt
    L = [blau(1.0, 23)]; L.append(E(.1, True).schein(560, 560, 700, SONNE, .4)); a = E(.95, mitte=(300, 400), weg=lambda t: (0, 7 * math.sin(t * 6), 1, 0, 1)); langhand(a, form(400, 400, 1.35, dreh=.16)); L.append(a); b = E(1.0); langhand(b, form(690, 860, 1.4, True, -.06), HE, (74, 66, 78), True); L.append(b)
    [muenze(b, x, y, 40) for x, y in ((520, 800), (590, 806), (556, 764))]
    for i in range(4): m = E(1.05, mitte=(600, 520), weg=lambda t, i=i: (0, 290 * ((t * 1.3 + i / 4) % 1) ** 1.6, 1, 0, 1 if (t * 1.3 + i / 4) % 1 < .95 else 0)); muenze(m, 570 + 22 * (i % 2), 480, 36); L.append(m)
    return L
def nancy(e, f, seite=1, augen="offen", mund="froh", bauch=True, blickx=0):
    K = (196, 92, 74); p = e.f(f([(-60, 180), (-200, 240), (-270, 420), (-250, 700), (-330, 1400), (330, 1400), (250, 700), (270, 420), (200, 240), (60, 180)]), K); e.in_(p, f([(seite * 70, 100), (seite * 110, 500), (seite * 60, 1400), (seite * 500, 1400), (seite * 500, 100)]), mal(K, .5)); hals(e, f, BR)
    if bauch: q = e.f(f(kreis(-10, 700, 235, 210)), mal(K, 1.12)); e.in_(q, f([(seite * 60, 400), (seite * 100, 1000), (seite * 500, 1000), (seite * 500, 400)]), mal(K, .55))
    e.f(f([(-110, 210), (0, 300), (110, 210), (60, 190), (-60, 190)]), (240, 232, 214)); kopf(e, f, BR, seite, augen, mund, blickx, br=.93); t = e.f(f([(-120, -50), (-136, -130), (-90, -214), (0, -240), (90, -214), (136, -130), (120, -50), (70, -112), (0, -126), (-70, -112)]), SONNE); e.rillen(t, .3, 22 * f.s, 7 * f.s, (176, 104, 44), 1, .5, 3); e.f(f([(70, -210), (150, -262), (166, -214), (100, -180)]), (226, 160, 74))
def kind(e, f, farbe, seite=1, maedchen=False, augen="offen", mund="froh", blickx=0):
    p = e.f(f([(-50, 170), (-150, 230), (-190, 420), (-210, 1100), (210, 1100), (190, 420), (150, 230), (50, 170)]), farbe); e.in_(p, f([(seite * 60, 100), (seite * 60, 1100), (seite * 400, 1100), (seite * 400, 100)]), mal(farbe, .5)); hals(e, f, BR); kopf(e, f, BR, seite, augen, mund, blickx, br=1.05); haar_b(e, f, seite)
    if maedchen: [e.f(f(kreis(v * 142, -120, 46)), (36, 26, 30)) for v in (-1, 1)]; [e.f(f(kreis(v * 116, -110, 17)), ROT) for v in (-1, 1)]
def s07():  # die Familie
    L = [warm(1.0, 29)]; L.append(E(.1, True).schein(540, 460, 800, SONNE, .5)); e = E(.8); brown(e, form(330, 430, .92), 1, "offen", "froh", 8); L.append(e); e = E(.9); nancy(e, form(740, 500, .86), 1, blickx=-8); L.append(e)
    e = E(1.05, mitte=(540, 1100), weg=lambda t: (0, 5 * math.sin(t * 5), 1, 0, 1)); [kind(e, form(x, y, s), c, 1, m, blickx=b) for x, y, s, c, m, b in ((200, 860, .62, (92, 134, 160), False, 6), (520, 900, .56, (222, 178, 96), True, 0), (850, 930, .50, (120, 150, 104), False, -6))]; L.append(e); return L
def beutel(e, f):
    p = e.f(f([(-40, -90), (-150, 10), (-170, 130), (-90, 200), (90, 200), (170, 130), (150, 10), (40, -90)]), (170, 126, 76)); e.in_(p, f([(40, -120), (70, 240), (260, 240), (260, -120)]), (92, 62, 42)); e.f(f([(-40, -90), (-90, -170), (0, -140), (90, -170), (40, -90)]), (190, 144, 90)); e.s(f([(-54, -90), (54, -90)]), 22 * f.s, ROT2, False, False); X, Y = f([(0, 80)])[0]; e.text((X, Y), "$", FB(int(170 * f.s)), (60, 36, 26))
def s08():  # der Besitzer nimmt das Geld
    L = [rot_(.85, 31)]; L.append(E(.1, True).schein(500, 420, 640, (255, 150, 90), .4)); e = E(.9, mitte=(540, 900), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 3), 1)); mann(e, form(480, 530, 1.12), "zylinder", "koteletten", (66, 54, 72), 1, "eng", "lach", 9); L.append(e)
    b = E(1.15, mitte=(760, 1000), weg=lambda t: (0, 170 * (1 - weich(t * 3)), 1, .05 * math.sin(t * 8), 1)); beutel(b, form(790, 900, .92)); faust(b, form(790, 790, .72), HE, (66, 54, 72), lang=1); L.append(b); return L
def s09():  # verkauft
    T_ = seit("Und verkauft", "verkauft sie"); L = [grund((92, 54, 40), (34, 18, 24), 37, .4)]; e = E(.9, mitte=(540, 600)); f = form(540, 560, 1.0, dreh=-.05); p = e.f(f([(-330, -400), (330, -390), (322, 420), (-326, 410)]), PAPIER, False); e.in_(p, f([(200, -400), (240, 430), (500, 430), (500, -400)]), PAPIER2, False); ktext(e, f, 0, -310, "KAUFVERTRAG", 74, TINTE, 3)
    for i, t in enumerate(("Nancy", "drei Kinder")): ktext(e, f, 0, -190 + i * 90, t, 66, TINTE, 3)
    for i in range(4): e.s(f([(-260 + q * (520 if i < 3 else 280), 40 + i * 80 + 8 * math.sin(q * 60 + i)) for q in np.linspace(0, 1, 60)]), 7, TINTE, False, False)
    L.append(e); s = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, 1 + 1.6 * (1 - weich((t - T_) * 9)), 0, 1 if t > T_ - .04 else 0)); g = form(540, 700, 1.0, dreh=-.22); s.f(g([(-330, -95), (330, -95), (330, 95), (-330, 95)]), PAPIER, False); s.s(g([(-330, -95), (330, -95), (330, 95), (-330, 95), (-330, -95)]), 16, ROT, False, False); s.text((540, 700), "VERKAUFT", FB(118), ROT, dreh=12.6); L.append(s); return L
def s10():  # Frau und Kinder werden fortgefahren
    L = [grund((96, 60, 104), (232, 118, 60), 41, .4)]; so = E(.1); so.f(kreis(540, 520, 150, n=36), (255, 196, 116)); L += [so, E(.1, True).schein(540, 520, 800, (255, 150, 80), .6)]; h = E(.3); h.f([(-80, 640), (300, 606), (760, 612), (1160, 650), (1160, 1990), (-80, 1990)], (66, 38, 58)); h.f([(490, 612), (590, 612), (1010, 1990), (70, 1990)], (142, 84, 70), False); L.append(h)
    w = E(.8, mitte=(540, 600), weg=lambda t: (3 * math.sin(t * 14), 0, 1.12 - .5 * weich(t / 3.4), 0, 1)); 
    nancy(w, form(430, 560, .55), 1, "offen", "ernst", False); [kind(w, form(x, y, s), c, 1, m, "offen", "ernst") for x, y, s, c, m in ((610, 600, .44, (92, 134, 160), False), (720, 650, .38, (222, 178, 96), True), (320, 660, .36, (120, 150, 104), False))]; w.im.paste((0, 0, 0, 0), (0, 1512, W * 2, H * 2)); [w.f(kreis(x, 900, 34, 118, 28), SCHWARZ) for x in (270, 810)]; [w.f(kreis(x, 900, 14, 88, 28), KI3) for x in (270, 810)]; w.f([(300, 900), (780, 900), (780, 950), (300, 950)], KI3, False); bretter(w, form(540, 850, 1.0), -250, -110, 250, 60, 3, seed=5, hell=.75); leiste(w, form(540, 850, 1.0), -260, -130, 260, -96, .8); L.append(w)
    b = E(1.3, unschaerfe=2, mitte=(200, 1200), weg=lambda t: (0, 10 * math.sin(t * 1.6), 1, 0, 1)); f = form(210, 900, 1.05); b.f(f([(-200, 1000), (-190, 260), (-70, 190), (-60, 100), (60, 100), (80, 190), (230, 270), (300, 1000)]), (44, 50, 100)); b.f(f(sp([(0, -190), (90, -170), (126, -80), (118, 40), (70, 130)])), (20, 14, 20)); b.s(f([(80, -168), (126, -80), (116, 40), (74, 124)]), 9, (226, 120, 70)); b.s(f([(86, 196), (226, 270), (290, 700)]), 10, (226, 120, 70)); L.append(b); return L
def s12():  # die Idee
    L = [blau(.95, 43)]; L.append(E(.1, True, weg=lambda t: (0, 0, 1, 0, weich((t - .3) * 1.4))).schein(800, 640, 760, SONNE, .8)); e = E(.9); brown(e, form(400, 500, 1.12), -1, "offen", "froh", 14); L.append(e)
    k = E(1.1, mitte=(810, 760), weg=lambda t: (0, 0, .3 + .7 * weich((t - .5) * 2.2), .03 * math.sin(t * 3), weich((t - .5) * 4))); kiste(k, form(810, 740, .56), 330, 300); [k.s([(810 + 230 * math.cos(a), 740 + 220 * math.sin(a)), (810 + 290 * math.cos(a), 740 + 280 * math.sin(a))], 14, SONNE) for a in np.radians((-160, -125, -90, -55, -20))]; L.append(k); return L
def wache(e, f, flip=1, bart="voll"):
    """Bewaffneter Wächter, Gewehr senkrecht vor der Schulter"""
    mann(e, f, "schlapp", bart, (92, 98, 128), 1, "eng", "ernst", 14 * flip); e.s(f([(flip * 215, 900), (flip * 215, 180)]), 44 * f.s, SCHWARZ, False, False); e.s(f([(flip * 215, 900), (flip * 215, 180)]), 34 * f.s, (150, 92, 58), False, False); e.s(f([(flip * 215, 200), (flip * 215, -260)]), 20 * f.s, EISEN, False, False)
    for y in (420, 640): e.f(f(kreis(flip * 205, y, 62, 46)), SCHWARZ); e.f(f(kreis(flip * 205, y, 55, 39)), HE["h"]); [e.s(f([(flip * 170, y + d), (flip * 246, y + d)]), 6 * f.s, HE["t"]) for d in (-14, 6)]
def tor(L, auf):
    L.append(grund((60, 74, 132), (30, 26, 58), 47, .5) if not auf else grund((92, 96, 150), (150, 90, 70), 47, .4)); L.append(E(.1, True).schein(540, 560, 760, SONNE if auf else (130, 160, 230), .9 if auf else .35)); z = E(.4)
    for x in list(range(-20, 270, 72)) + list(range(812, 1110, 72)): z.f([(x, 1990), (x, 330), (x + 32, 280), (x + 64, 330), (x + 64, 1990)], (86, 58, 50), False); z.f([(x + 44, 1990), (x + 44, 300), (x + 64, 330), (x + 64, 1990)], (44, 30, 34), False)
    if not auf: bretter(z, form(540, 640, 1.0), -262, -370, 262, 420, 6, False, 9, .62); leiste(z, form(540, 640, 1.0), -270, -250, 270, -200, .6); leiste(z, form(540, 640, 1.0), -270, 190, 270, 240, .6); [z.f([(540 + v * 268 - 20, 220), (540 + v * 268 + 20, 220), (540 + v * 268 + 20, 1990), (540 + v * 268 - 20, 1990)], KI3, False) for v in (-1, 1)]; z.f([(500, 600), (580, 600), (580, 690), (500, 690)], EISEN, False); z.s([(514, 604), (514, 560), (540, 540), (566, 560), (566, 604)], 16, EISEN2, True, False); z.f(kreis(540, 642, 13), SCHWARZ)
    else: z.f([(272, 1060), (808, 1060), (900, 1990), (180, 1990)], (214, 150, 96), False); [z.f([(540 + v * 268 - 20, 220), (540 + v * 268 + 20, 220), (540 + v * 268 + 20, 1990), (540 + v * 268 - 20, 1990)], KI3, False) for v in (-1, 1)]; [z.f([(540 + v * 268, 270), (540 + v * 190, 330), (540 + v * 190, 1130), (540 + v * 268, 1060)], mal(KI, .5), False) for v in (-1, 1)]
    L.append(z); w = E(.9); [wache(w, form(x, 470, .74), v, b) for x, v, b in ((140, 1, "voll"), (940, -1, "schnauz"))]; L.append(w)
def s13():  # kein Mensch kommt hier raus
    L = []; tor(L, False); b = E(1.1); f = form(540, 850, .72); b.f(f([(-60, 110), (-190, 170), (-230, 400), (-230, 1500), (230, 1500), (230, 400), (190, 170), (60, 110)]), mal(JA, .8)); b.f(f([(60, 110), (190, 170), (230, 400), (230, 1500), (90, 1500)]), mal(JA, .35)); b.f(f([(-56, 60), (56, 60), (64, 170), (-64, 170)]), BR["s"], False); b.f(f(sp([(0, -150), (90, -130), (118, -50), (106, 50), (50, 110)])), (36, 26, 30)); [b.f(f(kreis(v * 116, 0, 20, 34)), BR["s"]) for v in (-1, 1)]; b.s(f([(-84, -128), (-116, -50)]), 9, (150, 170, 220)); L.append(b); return L
def s14():  # aber ein Paket
    L = []; tor(L, True); k = E(1.0, mitte=(540, 700), weg=lambda t: (3 * math.sin(t * 21), 0, 1.15 - .28 * weich(t / 2), 0, 1)); kiste(k, form(540, 830, .68), 330, 300); [k.f(kreis(540 + v * 150, 1060, 46), SCHWARZ) for v in (-1, 1)]; [k.f(kreis(540 + v * 150, 1060, 26), KI2) for v in (-1, 1)]; L.append(k); return L
def ganz(e, f, art=None, armr=False):
    """Brown in ganzer Figur, Füße bei (0, 0), Höhe rund 1000"""
    H1 = (122, 96, 80)
    for v in (-1, 1): e.f(f([(v * 6, -470), (v * 124, -480), (v * 116, -30), (v * 24, -30)]), H1 if v < 0 else mal(H1, .55), False); e.f(f([(v * 20, -40), (v * 110, -40), (v * 150, 0), (v * 20, 4)]), (28, 22, 28))
    for v in (-1, 1): a = [(v * 150, -770), (v * 196, -620), (v * 180, -470)] if not (armr and v > 0) else [(150, -770), (240, -740), (300, -880)]; e.s(f(a), 82 * f.s, SCHWARZ, True, False); e.s(f(a), 70 * f.s, JA if v < 0 else mal(JA, .55), True, False); e.f(f(kreis(*(a[-1][0], a[-1][1] + (30 if a[-1][1] > -600 else -20)), 34)), BR["h"])
    p = e.f(f([(-40, -850), (-160, -800), (-172, -640), (-150, -420), (150, -420), (172, -640), (160, -800), (40, -850)]), JA); e.in_(p, f([(50, -900), (60, -400), (300, -400), (300, -900)]), mal(JA, .5), False); e.f(f([(-50, -840), (50, -840), (0, -640)]), (240, 232, 214), False); e.f(f([(-54, -700), (0, -630), (54, -700), (60, -430), (-60, -430)]), WE, False); c = f([(0, -920)])[0]; g = form(c[0], c[1], f.s * .54); e.f(g([(-58, 100), (58, 100), (66, 220), (-66, 220)]), BR["s"], False); kopf(e, g, BR, 1, "offen", "froh" if art else "ernst", 6 if not art else 0); haar_b(e, g)
    e.f(g([(-70, 186), (0, 210), (70, 186), (76, 236), (0, 260), (-76, 236)]), ROT)
    if art == "zylinder": zylinder(e, g)
def s15():  # nicht einmal einen Meter
    L = [blau(1.1, 53)]; L.append(E(.1, True).schein(640, 700, 760, SONNE, .4)); b = E(.5); b.f([(-80, 1060), (1160, 1060), (1160, 1990), (-80, 1990)], (40, 34, 56), False); L.append(b); e = E(.9); ganz(e, form(290, 1090, .92)); L.append(e)
    k = E(1.0, mitte=(740, 1090), weg=lambda t: (0, -260 * (1 - weich(t * 3.5)), 1, 0, 1)); kiste(k, form(740, 880, .62), 390, 330); L.append(k)
    m = E(1.1, weg=lambda t: (0, 0, 1, 0, weich((t - 1.2) * 4))); m.s([(500, 600), (980, 600)], 10, PAPIER, False, False); [m.s([(x, 570), (x, 630)], 10, PAPIER, False, False) for x in (500, 980)]; m.text((740, 535), "91 cm", FB(96), PAPIER); L.append(m); return L
def s16():  # Wasser, Kekse und er
    L = [blau(.7, 59)]; Tw, Tk = seit("Darin", "Wasser"), seit("Darin", "Kekse")
    def extra(L, f):
        w = E(1.0, mitte=(200, 860), weg=lambda t: (0, 0, 1 + .5 * max(0, 1 - abs(t - Tw - .15) * 5), 0, 1 if t > Tw - .1 else 0)); w.f(f([(-372, 400), (-388, 220), (-350, 160), (-346, 110), (-306, 110), (-302, 160), (-262, 220), (-276, 400)]), (112, 170, 206)); w.f(f([(-320, 400), (-316, 180), (-262, 220), (-276, 400)]), (48, 88, 132)); w.f(f([(-350, 116), (-302, 116), (-306, 76), (-346, 76)]), KI2, False); w.s(f([(-366, 230), (-358, 340)]), 11, (226, 244, 250)); L.append(w)
        k = E(1.0, mitte=(860, 900), weg=lambda t: (0, 0, 1 + .5 * max(0, 1 - abs(t - Tk - .15) * 5), 0, 1 if t > Tk - .1 else 0)); [(k.f(f(kreis(x, y, 62, 30)), SCHWARZ), k.f(f(kreis(x, y - 4, 56, 25)), (226, 176, 104)), [k.f(f(kreis(x + d, y - 6 + abs(d) * .1, 5)), KI3) for d in (-28, 0, 28)]) for x, y in ((320, 410), (310, 372), (324, 334))]; L.append(k)
    innen(L, 0, "offen", "ernst", 0, extra=extra); return L
def beschriftet(e, f): kiste(e, f, 420, 400, pf=False); pfeil(e, f, 0, -160, 1.15); ktext(e, f, 0, 90, "DIESE SEITE", 104); ktext(e, f, 0, 220, "NACH OBEN", 112)
def s17():  # diese Seite nach oben
    L = [blau(1.1, 61)]; L.append(E(.1, True).schein(540, 560, 760, SONNE, .4)); k = E(1.0); beschriftet(k, form(540, 600, 1.08)); L.append(k); return L
def s18():  # daran hält sich niemand
    L = [warm(.9, 67)]; k = E(1.0, mitte=(540, 520), weg=lambda t: (0, -120 * math.sin(min(1, t / 1.2) * math.pi), .82, math.pi * weich(t / 1.05), 1)); beschriftet(k, form(540, 520, 1.0)); L.append(k)
    h = E(1.2, mitte=(540, 1200), weg=lambda t: (0, -60 * math.sin(min(1, t / .9) * math.pi), 1, 0, 1)); [arm(h, [(x0, 1500), (x, 1000)], 110, (120, 74, 62)) for x0, x in ((60, 190), (1020, 890))]; [h.f(kreis(x, 960, 62, 66), HE["h"]) for x in (190, 890)]; [finger(h, [(x + d, 940), (x + d * 1.3, 880)], 26, HE["h"]) for x in (190, 890) for d in (-42, -14, 14, 42)]; L.append(h); return L
def s19():  # das Dampfschiff
    L = [grund((44, 62, 122), (18, 24, 56), 71, .5)]; m = E(.1); m.f(kreis(830, 300, 84, n=36), (240, 232, 206)); L += [E(.1, True).schein(830, 300, 420, (200, 210, 240), .5), m]; [rauch(L, x, 330, i, 1.2, -120) for i, x in enumerate((330, 470))]
    s = E(.8, mitte=(540, 900), weg=lambda t: (30 * t - 40, 6 * math.sin(t * 2), 1, .012 * math.sin(t * 1.7), 1)); [(s.f([(x, 700), (x + 4, 350), (x + 56, 350), (x + 60, 700)], (40, 38, 54), False), s.f([(x - 4, 350), (x + 64, 350), (x + 72, 316), (x - 12, 316)], ROT, False)) for x in (300, 440)]
    s.f([(150, 640), (640, 640), (640, 860), (150, 860)], (226, 216, 196), False); s.f([(130, 620), (660, 620), (660, 646), (130, 646)], ROT2, False); [s.f([(x, 690), (x + 44, 690), (x + 44, 760), (x, 760)], SONNE, False) for x in (180, 260, 560)]; s.f([(20, 850), (1060, 850), (980, 1060), (90, 1060)], (150, 54, 46), False); s.f([(20, 850), (1060, 850), (1052, 880), (30, 880)], (240, 226, 200), False)
    s.f(kreis(430, 910, 176, n=40), SCHWARZ); s.f(kreis(430, 910, 162, n=40), (232, 190, 110)); kiste(s, form(830, 730, .46, dreh=math.pi), 330, 270); L.append(s)
    r = E(.8, mitte=(430, 910), weg=lambda t: (30 * t - 40, 6 * math.sin(t * 2), 1, t * 2.4, 1)); [r.s([(430, 910), (430 + 150 * math.cos(a), 910 + 150 * math.sin(a))], 20, ROT2, False, False) for a in np.linspace(0, 6.283, 11)[:-1]]; r.f(kreis(430, 910, 34), SCHWARZ); L.append(r)
    for i, y in enumerate((1040, 1090)): w = E(1.0 + .1 * i, weg=lambda t, i=i: (26 * math.sin(t * 1.8 + i * 2), 0, 1, 0, 1)); w.f([(-120, 1990)] + [(x, y + (16 if k % 2 else -14)) for k, x in enumerate(range(-120, 1240, 70))] + [(1220, 1990)], ((60, 92, 160), (34, 52, 104))[i]); L.append(w)
    return L
def s20():  # Brown steht kopf
    L = [blau(.7, 73)]; innen(L, math.pi, "offen", "auf", 0, y=590); return L
def kopfueber(L, augen, mund, bx, adern, s=1.75, y=520, hell=1.0):
    b = E(.3); bretter(b, form(540, 700, 1.0), -640, -800, 640, 900, 9, seed=8, hell=.30 * hell); L.append(b); L.append(E(.3, True).schein(400, 480, 760, (255, 180, 110), .45)); e = E(.9, mitte=(540, y), weg=lambda t: (3 * math.sin(t * 43), 3 * math.sin(t * 57), 1 + .015 * math.sin(t * 7), 0, 1)); f = form(540, y, s, dreh=math.pi); hals(e, f, BR); jacke(e, f, JA); kopf(e, f, BR, 1, augen, mund, bx, adern=adern); haar_b(e, f); L.append(e); return e
def s21():  # nicht rühren
    L = [blau(.6, 79)]; e = kopfueber(L, "eng", "ernst", 14, False)
    for i, (x, y) in enumerate(((330, 640), (770, 700))): d = E(1.0, weg=lambda t, i=i: (0, 90 * t + 20 * i, 1, 0, 1)); d.f([(x, y - 46), (x + 22, y), (x, y + 24), (x - 22, y)], (170, 210, 236)); L.append(d)
    return L
def stiefel(e, f, v=1):
    p = e.f(f([(-110, -1100), (110, -1100), (100, -140), (150, -90), (330, -60), (350, 0), (-110, 0), (-120, -120)]), (150, 98, 66)); e.in_(p, f([(20, -1200), (30, -100), (400, -60), (400, -1200)]), (72, 44, 40)); e.f(f([(-120, -10), (352, -10), (352, 26), (-120, 26)]), SCHWARZ, False); e.s(f([(-84, -900), (-88, -200)]), 18 * f.s, (220, 164, 116)); [e.s(f([(-100, y), (0, y + 24), (96, y)]), 9 * f.s, (28, 18, 20)) for y in (-220, -180)]
def s22():  # ein Laut, und alles ist verloren
    L = [blau(.75, 83)]; b = E(.4); bretter(b, form(540, 1180, 1.0), -700, -160, 700, 700, 7, seed=4, hell=.42); L.append(b); L.append(E(.4, True, flacker=.2).schein(880, 420, 800, (255, 180, 90), .6)); f = form(300, 760, .82); d = E(.75); d.f(f([(-300, -120), (300, -120), (300, 150), (-300, 150)]), (18, 12, 22), False); g = form(300, 760, .74, dreh=math.pi); kopf(d, g, BR, -1, "offen", "ernst", -13); L.append(d); k = E(.8); kiste(k, f, 350, 340, (-70, 100), pf=False); L.append(k)
    s = E(1.1, mitte=(800, 1060), weg=lambda t: (90 * (1 - weich(t * 1.2)), -30 * max(0, math.sin(t * 5)), 1, 0, 1)); stiefel(s, form(870, 1080, .92, True)); L.append(s); s = E(1.15, mitte=(960, 1060)); stiefel(s, form(1040, 1110, 1.0, True)); L.append(s); return L
def s23():  # die Augen schwellen an
    L = [rot_(.8, 89)]; kopfueber(L, "gross", "schmerz", 0, True, 1.5, 400, 1.0); return L
def s24():  # als wollten sie platzen
    L = [grund(BR["h"], BR["t"], 97, .35)]; e = E(.9, mitte=(540, 480), weg=lambda t: (3 * math.sin(t * 41), 0, 1 + .10 * abs(math.sin(t * 5.5)) + .05 * t, 0, 1)); f = form(540, 440, .96)
    el = lambda a, b, y=0: f([(a * math.cos(q), y + b * math.sin(q)) for q in np.linspace(0, 6.283, 41)[:-1]])
    e.f(el(450, 340), BR["s"]); e.f(el(410, 296), SCHWARZ); p = e.f(el(388, 272), (246, 236, 220)); e.in_(p, f([(170, -400), (240, 0), (150, 400), (600, 400), (600, -400)]), (196, 160, 140)); r = np.random.default_rng(6)
    for a in np.linspace(0, 6.283, 19)[:-1]: q = [(380 * k * math.cos(a + r.uniform(-.07, .07)), 266 * k * math.sin(a + r.uniform(-.07, .07))) for k in (1.0, .84, .7, .56)]; e.s(f(q), 11, ROT); e.s(f([q[1], (q[1][0] * .84 - q[1][1] * .16, q[1][1] * .84 + q[1][0] * .10)]), 7, ROT)
    e.f(el(148, 148), (30, 16, 16)); e.f(el(134, 134), (112, 62, 34)); [e.s(f([(70 * math.cos(a), 70 * math.sin(a)), (126 * math.cos(a), 126 * math.sin(a))]), 8, (170, 104, 52)) for a in np.linspace(0, 6.283, 25)[:-1]]; e.f(el(68, 68), SCHWARZ); e.f(f(kreis(-50, -56, 30)), (255, 255, 250)); L.append(e); return L
def s25():  # zwei Reisende
    L = [blau(1.1, 101)]; m = E(.2); m.f([(-80, 900), (1160, 900), (1160, 1990), (-80, 1990)], (60, 92, 160), False); [m.s([(x, y), (x + 70, y + 8), (x + 140, y)], 8, (130, 164, 216)) for x, y in ((420, 930), (60, 950), (860, 940))]; m.s([(-80, 760), (1160, 760)], 22, (226, 216, 196), False, False); [m.s([(x, 760), (x, 1200)], 14, (226, 216, 196), False, False) for x in range(20, 1100, 150)]; L.append(m)
    for x, a, b, c, s, bl, ph in ((290, "schlapp", "voll", (92, 82, 64), 1, 14, 0), (790, "zylinder", "schnauz", (104, 58, 66), 1, -14, 2)): e = E(.95, mitte=(x, 1100), weg=lambda t, ph=ph: (12 * math.sin(t * 2 + ph), 0, 1, .035 * math.sin(t * 2 + ph), 1)); mann(e, form(x, 560, .98), a, b, c, s, "offen", "ernst", bl); L.append(e)
    return L
def s26():  # sie kippen die Kiste um
    L = [blau(1.05, 103)]; b = E(.4); bretter(b, form(540, 1300, 1.0), -700, -260, 700, 700, 7, seed=6, hell=.45); L.append(b); k = E(1.0, mitte=(600, 740), weg=lambda t: (90 * weich(t / 1.1) - 40, -70 * math.sin(min(1, t / 1.1) * math.pi), 1, math.pi + math.pi * weich(t / 1.1), 1)); kiste(k, form(600, 740, .86), 380, 330); L.append(k)
    h = E(1.1, mitte=(0, 600), weg=lambda t: (170 * math.sin(min(1, t / 1.1) * math.pi) - 60, 0, 1, 0, 1)); langhand(h, form(170, 480, 1.0, dreh=.12), HE, (92, 82, 64)); langhand(h, form(150, 800, 1.0, dreh=-.05), HE, (104, 58, 66)); L.append(h); return L
def s27():  # und setzen sich drauf
    L = [blau(1.1, 107)]; b = E(.4); b.f([(-80, 1090), (1160, 1090), (1160, 1990), (-80, 1990)], (70, 48, 42), False); L.append(b); f = form(540, 860, .86); d = E(.8); d.f(f([(-370, -260), (370, -260), (370, 280), (-370, 280)]), (30, 22, 34), False); L.append(d); L.append(E(.8, True).schein(540, 840, 380, (255, 180, 110), .5)); g = E(.9); kauern(g, form(540, 852, .60), "offen", "froh", 0); L.append(g); r = E(1.0); rahmen(r, f, 420, 320, 50); L.append(r)
    for x, a, bb, c, v, ph in ((300, "schlapp", "voll", (92, 82, 64), -1, 0), (780, "zylinder", "schnauz", (104, 58, 66), 1, 1.5)):
        e = E(1.05, mitte=(x, 590), weg=lambda t, ph=ph: (0, -130 * (1 - weich(t * 4)) + 3 * math.sin(t * 4 + ph), 1, 0, 1)); h = form(x, 300, .62); hals(e, h, HE); jacke(e, h, c, (120, 60, 54), 1, 470, (238, 232, 220)); mann(e, h, a, bb, c, 1, "zu" if v < 0 else "offen", "froh", 0, koerper=False)
        for d in (-52, 52):
            X = x + v * 62 + d; e.s([(X, 560), (X, 900)], 92, SCHWARZ, False, False); e.s([(X, 564), (X, 900)], 78, (136, 128, 134) if x < 540 else (112, 92, 92), False, False); e.s([(X + 24, 600), (X + 24, 900)], 24, (70, 62, 72), False, False); e.f([(X - 46, 880), (X + 46, 880), (X + 50, 970), (X - 50, 970)], (30, 22, 28))
        L.append(e)
    return L
def s28():  # gerettet
    L = [blau(.8, 109)]; innen(L, 0, "zu", "froh", 0, hell=1.3); return L
def stadt(L):
    L.append(grund((84, 110, 176), (250, 170, 96), 113, .35)); so = E(.1); so.f(kreis(300, 640, 130, n=36), (255, 236, 176)); L += [so, E(.1, True).schein(300, 640, 900, SONNE, .7)]; r = np.random.default_rng(9); h = E(.35); [haus(h, x, 940, b, hh, (90, 78, 120), r, .3) for x, b, hh in ((-60, 190, 240), (150, 170, 200), (840, 170, 230), (1000, 190, 270))]; L.append(h)
    t = E(.5); c, c2, w = (168, 80, 58), (96, 44, 42), (242, 232, 212); t.f([(400, 1990), (400, 740), (780, 740), (780, 1990)], c, False); t.f([(620, 1990), (620, 740), (780, 740), (780, 1990)], c2, False); t.f([(380, 744), (590, 670), (800, 744)], w, False); t.f([(510, 700), (510, 520), (670, 520), (670, 700)], c, False); t.f([(600, 700), (600, 520), (670, 520), (670, 700)], c2, False); t.f([(496, 524), (684, 524), (684, 500), (496, 500)], w, False); t.f([(530, 500), (530, 400), (650, 400), (650, 500)], w, False); t.f(kreis(590, 450, 38), TINTE); t.f(kreis(590, 450, 31), PAPIER); t.s([(590, 450), (590, 426)], 6, TINTE); t.s([(590, 450), (606, 458)], 6, TINTE); t.f([(546, 400), (552, 310), (628, 310), (634, 400)], w, False); t.f([(540, 314), (590, 250), (640, 314)], (120, 140, 160)); t.s([(590, 260), (590, 150)], 10, GOLD); [t.f([(x, 800), (x + 34, 800), (x + 34, 880), (x, 880)], SONNE, False) for x in (430, 500, 570, 650, 716)]; L.append(t)
def s29():  # Philadelphia
    L = []; stadt(L); b = E(.9); b.f([(-80, 1040), (1160, 1040), (1160, 1990), (-80, 1990)], (74, 58, 84), False); L.append(b); T_ = seit("Nach mehr", "Philadelphia"); k = E(1.0, mitte=(540, 1000), weg=lambda t: (-520 * (1 - weich(t / 2.0)), 4 * math.sin(t * 17) * max(0, 1 - t / 2), 1, 0, 1)); kiste(k, form(290, 900, .56), 330, 290); [k.f(kreis(290 + v * 130, 1090, 48), SCHWARZ) for v in (-1, 1)]; [k.f(kreis(290 + v * 130, 1090, 26), KI2) for v in (-1, 1)]; L.append(k)
    s = E(1.1, mitte=(790, 1100), weg=lambda t: (0, 0, 1, .03 * math.sin(t * 2), weich((t - T_ + .3) * 6))); s.f([(770, 1000), (806, 1000), (806, 1990), (770, 1990)], KI3, False); s.f([(560, 900), (1020, 900), (1020, 1020), (560, 1020)], SCHWARZ, False); s.f([(570, 910), (1010, 910), (1010, 1010), (570, 1010)], PAPIER, False); s.text((790, 962), "PHILADELPHIA", FB(62), TINTE); L.append(s); return L
M4 = ((180, 520, "keins", "voll", (84, 90, 110), HE, (130, 128, 130)), (420, 430, "zylinder", "koteletten", (70, 60, 74), HE, (110, 74, 48)), (680, 440, "keins", "keiner", (150, 106, 60), BR, (0, 0, 0)), (910, 530, "schlapp", "schnauz", (96, 70, 66), HE, (150, 92, 48)))
def runde(L, augen="offen", mund="ernst", s=.80, dy=0, sprung=0):
    for i in (1, 2, 0, 3): x, y, a, b, c, C, h = M4[i]; e = E(.85, mitte=(x, 1100), weg=lambda t, i=i: (0, 4 * math.sin(t * 3 + i) - sprung * max(0, math.sin(min(1, t * 2.4) * math.pi)), 1, .02 * math.sin(t * 2 + i), 1)); mann(e, form(x, y + dy, s), a, b, c, 1 if x > 540 else -1, augen, mund, 8 if x < 540 else -8, C, h if C is HE else (36, 26, 30)); L.append(e)
def s30():  # Männer um die Kiste
    L = [warm(.75, 127)]; L.append(E(.1, True, flacker=.12).schein(540, 700, 860, SONNE, .5)); runde(L); k = E(1.1); kiste(k, form(540, 960, .72), 400, 270); L.append(k); return L
def blase(L, x, y, b, h, dx, dy, txt, t0, gr=60):
    e = E(1.2, mitte=(x + dx, y + dy), weg=lambda t: (0, 0, .2 + .8 * weich((t - t0) * 6), 0, 1 if t > t0 else 0)); e.f([(x + dx * .25 - 40, y + dy * .4), (x + dx * .25 + 40, y + dy * .4), (x + dx, y + dy)], PAPIER, False); e.f(kreis(x, y, b, h, 34), PAPIER); [e.text((x, y + (i - (len(txt) - 1) / 2) * gr * 1.02), z, FB(gr), TINTE) for i, z in enumerate(txt)]; L.append(e)
def s31():  # einer klopft
    L = [warm(.8, 131)]; b = E(.7); f = form(540, 1010, 1.0); bretter(b, f, -640, -260, 640, 700, 7, seed=12); leiste(b, f, -660, -300, 660, -236); L.append(b); kl = lambda t: abs(math.sin(t * 9)) if t < 1.05 else 1
    e = E(1.0, mitte=(560, 700), weg=lambda t: (0, -110 * kl(t), 1, 0, 1)); faust(e, form(640, 650, 1.35, dreh=math.pi + .32), HE, (70, 60, 74), lang=1100); L.append(e)
    r = E(1.1, mitte=(470, 760), weg=lambda t: (0, 0, 1, 0, 1 if t < 1.05 and kl(t) < .5 else 0)); [r.s([(640 + 190 * math.cos(a), 760 + 120 * math.sin(a)), (640 + 290 * math.cos(a), 760 + 190 * math.sin(a))], 18, ROT) for a in np.radians((-165, -140, -40, -15))]; L.append(r); blase(L, 320, 290, 270, 130, 60, 230, ("Alles in Ordnung", "da drin?"), seit("Einer klopft", "Alles in Ordnung da") + .5, 62) ; return L
def s32():  # die Kiste antwortet
    L = [blau(1.1, 137)]; L.append(E(.1, True).schein(540, 800, 800, SONNE, .5)); f = form(540, 850, .92); d = E(.8); d.f(f([(-370, -60), (370, -60), (370, 160), (-370, 160)]), (18, 12, 22), False); L.append(d); e = E(.85, weg=lambda t: (18 * math.sin(t * 3), 0, 1, 0, 1)); brown(e, form(540, 868, .92), 1, "offen", "froh", 0, False); L.append(e); k = E(1.0); kiste(k, f, 420, 330, (-96, 84), pf=False); L.append(k)
    blase(L, 540, 300, 330, 130, 60, 260, ("Alles in Ordnung.",), seit("Und die Kiste", "antwortet", 1) - .05, 78); return L
def s33():  # der Deckel geht auf
    L = [blau(.8, 139)]; runde(L, "gross", "auf", .74, 10, 40); T_ = .7; L.append(E(.95, True, weg=lambda t: (0, 0, 1, 0, weich((t - T_) * 3))).strahl([(330, 900), (750, 900), (1050, -40), (30, -40)], (255, 220, 140), .55, 30)); k = E(1.05); kiste(k, form(540, 1010, .82), 400, 250); L.append(k)
    d = E(1.15, mitte=(870, 800), weg=lambda t: (30 * weich((t - T_) * 3), -40 * weich((t - T_) * 3), 1, .95 * weich((t - T_) * 2.6), 1)); bretter(d, form(540, 790, .82), -430, -34, 430, 34, 1, seed=3); leiste(d, form(540, 790, .82), -430, -34, 430, 34); L.append(d); return L
def s34():  # Brown erhebt sich, die Hand ausgestreckt
    L = [warm(1.05, 149)]; L.append(E(.1, True).schein(540, 480, 900, (255, 220, 150), .7)); e = E(.9, mitte=(540, 1000), weg=lambda t: (0, 420 * (1 - weich(t / 1.0)), 1, 0, 1)); brown(e, form(380, 470, 1.05), 1, "offen", "froh", 8); L.append(e); k = E(1.0); kiste(k, form(400, 1130, .9), 420, 230); L.append(k)
    T_ = seit("Brown erhebt", "streckt"); h = E(1.2, mitte=(300, 800), weg=lambda t: (-300 * (1 - weich((t - T_) * 2.4)), 90 * (1 - weich((t - T_) * 2.4)), 1, 0, weich((t - T_ + .1) * 8))); langhand(h, form(850, 800, 1.05, dreh=-.12), lang=300); L.append(h); return L
def s35():  # Handschlag
    L = [warm(1.15, 151)]; L.append(E(.1, True).schein(540, 460, 900, (255, 226, 160), .7)); e = E(.85); brown(e, form(250, 420, .92), -1, "offen", "lach", 10); L.append(e); e = E(.85); mann(e, form(850, 430, .90), "zylinder", "koteletten", (70, 60, 74), 1, "offen", "auf", -12); L.append(e)
    h = E(1.1, mitte=(540, 740), weg=lambda t: (0, 22 * math.sin(t * 9) * max(0, 1 - t / 2.2), 1, 0, 1)); langhand(h, form(600, 760, .9, True, 0), HE, (70, 60, 74)); langhand(h, form(480, 760, .9)); L.append(h); return L
def s36():  # Henry Box Brown
    L = [blau(1.05, 157)]; L.append(E(.1, True).schein(540, 560, 800, SONNE, .45)); T_ = seit("Von nun an", "Henry Box"); T2 = seit("Von nun an", "Henry Box", 1); T3 = seit("Von nun an", "Henry Box", 2)
    for txt, y, tt in (("HENRY", 250, T_), ("BROWN", 960, T3)): e = E(1.0, mitte=(540, y), weg=lambda t, tt=tt: (0, 0, 1 + .6 * (1 - weich((t - tt) * 6)), 0, weich((t - tt + .05) * 8))); e.text((543, y + 5), txt, FB(190), SCHWARZ); e.text((540, y), txt, FB(190), PAPIER); L.append(e)
    k = E(1.1, mitte=(540, 600), weg=lambda t: (0, -700 * (1 - weich((t - T2 + .15) * 4)), 1, .03 * math.sin(t * 3), 1)); f = form(540, 605, .72); kiste(k, f, 400, 310, pf=False); ktext(k, f, 0, -8, "BOX", 330, ROT); L.append(k); return L
def vorhang(L, hell=1.0):
    L.append(grund(mal((74, 40, 66), hell), mal((26, 14, 34), hell), 163, .4)); v_ = E(.4)
    for v in (-1, 1):
        for i in range(5): x = 540 + v * (560 - i * 62); v_.f([(x - 38, -40), (x + 38, -40), (x + 34 + v * (30 - i * 6), 1060), (x - 34 + v * (30 - i * 6), 1060)], mal((ROT, ROT2)[i % 2], hell), False)
    [v_.f([(x, -40), (x + 220, -40), (x + 200, 130), (x + 110, 190), (x + 20, 130)], mal((ROT, (160, 34, 34))[(x // 200) % 2], hell)) for x in range(-60, 1100, 200)]; v_.s([(-60, 130), (200, 178), (540, 150), (880, 178), (1140, 130)], 14, GOLD); L.append(v_); b = E(.6); b.f([(-80, 1040), (1160, 1040), (1160, 1990), (-80, 1990)], mal((150, 92, 56), hell), False); L.append(b)
def s38():  # auf der Bühne in England
    L = []; vorhang(L); L.append(E(.7, True).strahl([(480, -40), (600, -40), (820, 1080), (260, 1080)], (255, 236, 180), .7, 20)); e = E(.9, mitte=(440, 1060), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 3), 1)); ganz(e, form(430, 1060, .72), "zylinder", True); L.append(e); k = E(.95); kiste(k, form(770, 950, .42), 330, 270); L.append(k); m = E(1.2); menge(m, 1130, 9, 120, (20, 14, 30), 5); L.append(m); return L
def stern(e, x, y, r, c=SONNE): e.f([(x + (r if i % 2 == 0 else r * .36) * math.cos(a), y + (r if i % 2 == 0 else r * .36) * math.sin(a)) for i, a in enumerate(np.linspace(-1.571, 4.712, 9)[:-1])], c, False)
def s39():  # der Zauberer
    L = [grund((104, 52, 120), (30, 14, 48), 167, .5)]; L.append(E(.1, True).schein(780, 440, 700, (255, 210, 130), .6)); e = E(.9); brown(e, form(450, 580, 1.05), -1, "offen", "lach", 12, farbe=(52, 44, 82)); zylinder(e, form(450, 580, 1.05), seite=-1); L.append(e)
    h = E(1.1, mitte=(850, 1100), weg=lambda t: (0, 0, 1, .16 * math.sin(t * 6), 1)); h.s([(850, 860), (780, 500)], 26, SCHWARZ, False, False); h.s([(789, 545), (780, 500)], 26, PAPIER, False, False); faust(h, form(850, 860, .80, dreh=-.1), aermel=(52, 44, 82)); L.append(h); s = E(1.2, mitte=(780, 470), weg=lambda t: (0, 0, .7 + .5 * abs(math.sin(t * 5)), t * .5, 1)); [stern(s, 780 + d * math.cos(a), 470 + d * math.sin(a), r) for a, d, r in ((0, 0, 60), (.5, 170, 34), (1.7, 150, 26), (2.9, 190, 38), (4.2, 170, 30), (5.3, 180, 40))]; L.append(s); return L
def s40():  # die Kiste im Rampenlicht
    L = []; vorhang(L, .8); L.append(E(.7, True).strahl([(470, -40), (610, -40), (900, 1100), (180, 1100)], (255, 236, 180), .85, 22)); s = E(.8); s.f(kreis(540, 1070, 400, 44, 34), (226, 160, 96)); L.append(s); k = E(1.0); kiste(k, form(540, 850, .80), 400, 270); f = form(540, 716, .8); g = form(540, 636 + 100, .82); zylinder(k, g); L.append(k)
    for i in range(6): e = E(1.1, mitte=(200 + i * 136, 700), weg=lambda t, i=i: (0, -90 * ((t * .3 + i * .37) % 1), .5 + .5 * abs(math.sin(t * 3 + i)), t * .4, math.sin(math.pi * ((t * .3 + i * .37) % 1)))); stern(e, 200 + i * 136, 620 + 90 * (i % 3), 26); L.append(e)
    return L


PLAN = [("s01", None, "staub", ""), ("s02", "In die Freiheit", "gold", "hart"), ("s03", "Richmond", "glut", "blende"), ("s04", "Henry Brown arbeitet", "staub", "hart"), ("s05", "Er ist versklavt", "", "schlag"), ("s06", "Er bezahlt", "", "hart"), ("s07", "damit die", "gold", "blende"), ("s08", "Der nimmt", "", "hart"), ("s09", "Und verkauft", "staub", "hart"), ("s10", "Seine schwangere", "staub", "tinte"),
        ("s12", "Da hat Brown", "gold", "blende"), ("s13", "Ein Mensch", "", "hart"), ("s14", "Aber vielleicht", "gold", "hart"), ("s15", "Eine Holzkiste", "staub", "hart"), ("s16", "Darin", "staub", "tinte"), ("s17", "Außen steht", "staub", "hart"), ("s18", "Daran hält", "", "schlag"), ("s19", "Auf dem Dampfschiff", "", "hart"), ("s20", "Und Brown mit", "staub", "schlag"), ("s21", "Er darf", "", "hart"), ("s22", "Ein Laut", "staub", "hart"),
        ("s23", "Ich fühlte", "", "schlag"), ("s24", "als wollten", "", "hart"), ("s25", "Dann suchen", "", "blende"), ("s26", "Sie kippen", "staub", "hart"), ("s27", "setzen sich", "", "hart"), ("s28", "es zu ahnen", "gold", "hart"), ("s29", "Nach mehr", "gold", "tinte"), ("s30", "Männer stehen", "staub", "hart"), ("s31", "Einer klopft", "staub", "hart"), ("s32", "Und die Kiste", "staub", "hart"),
        ("s33", "Der Deckel", "gold", "schlag"), ("s34", "Brown erhebt", "gold", "hart"), ("s35", "Wie geht es", "gold", "hart"), ("s36", "Von nun an", "staub", "tinte"), ("s38", "Jahre später", "staub", "blende"), ("s39", "Als Zauberer", "funken", "schlag"), ("s40", "größten Trick", "gold", "hart")]
ZITATE = [("Ich fühlte", "platzen", "Henry Box Brown", "Narrative, Manchester 1851"), ("Wie geht es Ihnen", "Herren", "Henry Box Brown", "Erste Worte in Freiheit, 1849")]
TITEL = ("s03", [("RICHMOND", 226, "GARABD.TTF", 110, 14, False), ("VIRGINIA 1849", 322, "GARABD.TTF", 48, 9, True)]); SCHLUSS = [("Hättest du dich getraut?", 270, "GARAIT.TTF", 80, 0, False)]
ZEITEN = {}; STOESSE = [("verkauft sie", 0, .08), ("Henry Box", 1, 0)]; ERSETZEN = {"achtzehnhundertneunundvierzig": "1849"}; STICH = (1.0, 1.0, 1.0)
