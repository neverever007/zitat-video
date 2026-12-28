"""Dostojewski vor dem Erschießungskommando, Teil 1: Morgenrosa, Bleigrau und Zinnober, dazu Leichenhemd-Weiß; am Ende Spieltisch-Grün. Eigene Figuren: Dostojewski (jung im weißen Hemd, als Soldat, älter mit Vollbart), Bruder Michail, Zar Nikolaus, Bischof, Soldatenreihen als Schattenriss, Verurteilte mit Augenbinde, Reiter; Petersburg, Pfähle, Festungszelle, Marionettenkreuz, Schlittenzug, Roulette, Sanduhr."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nacht import *
weich = lambda u: min(1, max(0, u)) ** 2 * (3 - 2 * min(1, max(0, u)))
E = Ebene
mal = lambda c, k: tuple(int(min(255, v * k)) for v in c)
HE = dict(h=(242, 208, 184), s=(176, 120, 112), t=(52, 32, 48), l=(172, 78, 78), b=(84, 56, 44))      # Dostojewski
HR = dict(h=(226, 178, 148), s=(158, 100, 88), t=(48, 28, 42), l=(160, 76, 72), b=(48, 32, 34))      # andere
HZ = dict(h=(232, 190, 164), s=(160, 104, 94), t=(44, 26, 38), l=(150, 58, 58), b=(70, 48, 40))      # Zar
TINTE, PAPIER, FELLW = (30, 24, 34), (244, 232, 210), (240, 234, 224)
KUTTE = (74, 82, 100)      # Bleigrau
HEMD, ZINN, ZINN2 = (238, 230, 222), (214, 62, 40), (104, 22, 26)
RISS = (30, 24, 40)      # Schattenriss
SCHNEE, SCHNEE2 = (238, 206, 206), (170, 132, 156)
GOLDG, FILZ = (232, 174, 72), (34, 112, 78)
HAAR = (126, 84, 56)
FB = lambda g: schrift("GARABD.TTF", g)
FK = lambda g: schrift("GARAIT.TTF", g)
_n = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower())
_W = json.load(open(Path(__file__).resolve().parent / "worte.json", encoding="utf8")); _w = [_n(x[0]) for x in _W]
def wz(p, v=0): q = _n(p).split(); return _W[next(i for i in range(len(_w)) if _w[i:i + len(q)] == q) + v][1]
seit = lambda szene, p, v=0: wz(p, v) - wz(szene) + .10
licht = lambda x, y, r, c=(255, 224, 160), k=.45: E(.1, True).schein(x, y, r, c, k)
wipp = lambda a=.012, w=2.2, p=0: (lambda t: (0, 0, 1, a * math.sin(t * w + p), 1))
FH = lambda t0=.0, d=.35, w=60: (lambda t: (0, w * (1 - weich((t - t0) / d)), 1, 0, weich((t - t0) / (d * .7))))
kasten = lambda e, x0, y0, x1, y1, c: e.f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, False)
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
        g = {"offen": 1.0, "eng": .52, "gross": 1.22}[augen]; w = 1.06 if augen == "gross" else 1
        el = lambda r1, r2: f([(a + r1 * w * math.cos(q), -14 + r2 * g * math.sin(q)) for q in np.linspace(0, 6.28, 19)[:-1]])
        e.f(el(36, 25), SCHWARZ); e.f(el(30, 19), (246, 240, 228))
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
def arm(e, pts, w, col, seite=1): e.s(pts, w + 10, SCHWARZ, True, False); e.s(pts, w, col, True, False); e.s([(x + w * .24, y + w * .2) for x, y in pts], w * .34, mal(col, .45), True, False)
def finger(e, pts, w, h): e.s(pts, w + 9, SCHWARZ, True, False); e.s(pts, w, h, True, False); p = pts[-1]; e.f(kreis(p[0], p[1], w * .5), h)
def faust(e, f, C=HE, aermel=KUTTE, v=1, lang=700):
    """Geballte Hand, Handmitte (0, 0), Ärmel nach unten"""
    s = f.s; m = lambda p: f([(x * v, y) for x, y in p]); q = e.f(m([(-66, 90), (66, 90), (120, lang), (-120, lang)]), aermel, False); e.in_(q, m([(20, 60), (150, 60), (170, lang + 20), (20, lang + 20)]), mal(aermel, .5), False); e.s(m([(-70, 104), (70, 104)]), 26 * s, (236, 228, 210), False, False)
    p = e.f(m([(-64, 92), (-78, 10), (-66, -60), (0, -78), (66, -56), (78, 14), (60, 92)]), C["h"]); e.in_(p, m([(24, -100), (30, 100), (140, 100), (140, -100)]), C["s"])
    for y in (-46, -10, 26, 58): e.f(m([(-82, y - 16), (8, y - 20), (22, y), (8, y + 18), (-82, y + 16), (-94, y)]), C["h"]); e.s(m([(-80, y + 18), (-20, y + 21), (14, y + 16)]), 6 * s, C["t"])
    e.s(m([(66, 40), (50, -20), (6, -70)]), 40 * s, C["t"]); e.s(m([(66, 40), (50, -20), (6, -70)]), 30 * s, C["h"])
def gewand(e, f, farbe=KUTTE, seite=1, kragen=PAPIER, lang=1400):
    s = f.s; p = e.f(f([(-64, 176), (-150, 222), (-290, 286), (-366, 450), (-396, lang), (396, lang), (366, 450), (290, 286), (150, 222), (64, 176)]), farbe)
    e.in_(p, f([(seite * 90, 100), (seite * 124, 420), (seite * 80, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .56)); e.in_(p, f([(seite * 244, 100), (seite * 248, 480), (seite * 214, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .24)); e.rillen(p, .2, 30 * s, 9 * s, mal(farbe, .3), 1 if seite > 0 else 0, .5)
    for x in (-210, -90, 60): e.s(f([(x, 420), (x + 12, 700), (x - 8, 1000)]), 14 * s, mal(farbe, .5))
    e.f(f([(-88, 190), (0, 262), (88, 190), (112, 236), (0, 330), (-112, 236)]), kragen); e.s(f([(0, 330), (0, 470)]), 9 * s, mal(farbe, .3)); [e.s(f([(-20, y), (20, y + 16)]), 7 * s, kragen, False) for y in (350, 392, 434)]
def hals(e, f, C): e.f(f([(-58, 110), (58, 110), (72, 250), (-72, 250)]), C["s"], False)
def boegen(e, x0, y0, b, h, n=9, col=TINTE, seed=1, w=6):
    """Schreibzeilen"""
    r = np.random.default_rng(seed); [e.s([(x0 + i * 22, y0 + k * h + r.uniform(-6, 6) * (i % 2)) for i in range(int(b * r.uniform(.75, 1) / 22))], w, col, True, False) for k in range(n)]
def rock(e, f, farbe=KUTTE, seite=1, lang=1400):
    """Gehrock mit breitem Revers und offenem weißem Hemdkragen"""
    gewand(e, f, farbe, seite, FELLW, lang); s = f.s; e.f(f([(-70, 200), (70, 200), (40, 520), (0, 620), (-40, 520)]), FELLW, False); e.f(f([(-52, 150), (52, 150), (34, 330), (0, 380), (-34, 330)]), HE["s"], False)
    for v in (-1, 1):
        e.f(f([(v * 58, 160), (v * 150, 196), (v * 120, 330), (v * 22, 392)]), FELLW if v != seite else mal(FELLW, .74), False); e.s(f([(v * 150, 200), (v * 120, 330), (v * 22, 392)]), 6 * s, mal(farbe, .3), False)
        e.f(f([(v * 150, 210), (v * 236, 300), (v * 170, 420), (v * 196, 452), (v * 40, 700), (v * 24, 560), (v * 110, 380)]), mal(farbe, 1.35 if v != seite else .7), False)
def mann(e, f, seite=1, augen="offen", mund="ernst", blickx=0, farbe=KUTTE, haar=(110, 70, 44), C=HR, art="kurz", koerper=True, br=1.0):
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
def blatt(e, f, b=360, h=500, zeilen=0, seed=3): e.f(f([(-b + 16, -h + 20), (b + 16, -h + 20), (b + 16, h + 20), (-b + 16, h + 20)]), (56, 32, 36), False); p = e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.in_(p, f([(b * .7, -h), (b, -h), (b, h), (b * .5, h)]), mal(PAPIER, .9), False)
def schreibhand(e, x, y, aermel=KUTTE, C=HE):
    """Hand mit Feder, Federspitze bei (x, y)"""
    f = form(x, y, 1.0); p = e.f(f([(30, -70), (110, -240), (250, -410), (350, -450), (320, -310), (190, -150), (60, -20)]), (246, 242, 230)); e.in_(p, f([(50, -20), (190, -210), (350, -450), (370, -290), (190, -70)]), (192, 188, 194)); e.s(f([(0, 0), (150, -210), (340, -440)]), 9, (150, 140, 130)); arm(e, f([(560, 420), (330, 190), (170, 30)]), 130, aermel); e.s(f([(210, 74), (150, 10)]), 134, FELLW, False, False); e.f(f([(30, -10), (110, -70), (210, -20), (220, 80), (110, 100)]), C["h"]); [finger(e, f([(130, -10 + i * 34), (30, -20 + i * 30)]), 32, C["h"]) for i in range(3)]
def stern(e, x, y, r, col=(255, 240, 196)): e.f([(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r), (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], col, False)
def sonne(e, x, y, r, c=(255, 226, 140)): e.f(kreis(x, y, r, n=40), c); e.f(kreis(x, y, r * .86, n=40), mal(c, 1.05))
def pferd(e, f, col=(126, 72, 46), maehne=(48, 30, 32), blesse=True):
    """Pferdekopf im Profil, Blick nach rechts"""
    s = f.s; p = e.f(f([(-330, 620), (-260, 260), (-170, 20), (-80, -150), (-20, -220), (40, -230), (110, -170), (170, -40), (232, 70), (240, 130), (200, 166), (150, 150), (90, 96), (30, 90), (20, 220), (90, 420), (150, 620)]), col)
    e.in_(p, f([(-340, 640), (-60, 200), (10, 60), (80, 60), (260, 150), (260, 700)]), mal(col, .58)); e.in_(p, f([(150, 60), (260, 40), (260, 200), (150, 180)]), mal(col, .62)); e.rillen(p, 1.0, 40 * s, 9 * s, mal(col, .45), 1, .6, 3)
    if blesse: e.in_(p, f([(60, -230), (130, -170), (190, -30), (240, 70), (200, 60), (130, -60)]), FELLW)
    e.f(f([(-40, -200), (-46, -310), (0, -330), (20, -220)]), col); e.f(f([(-28, -220), (-26, -286), (0, -300), (6, -226)]), mal(col, .5))
    for i, (x, y) in enumerate(((-20, -240), (-70, -190), (-120, -110), (-165, -20), (-205, 80), (-245, 190), (-280, 310), (-310, 430))): e.f(f([(x + 30, y - 10), (x - 40, y + 20), (x - 80, y + 130), (x - 20, y + 110), (x + 44, y + 60)]), maehne)
    e.f(f([(30, -200), (66, -170), (70, -90), (40, -120)]), maehne); e.f(f(kreis(74, -96, 25, 21)), SCHWARZ); e.f(f(kreis(68, -103, 7)), (255, 255, 250)); e.s(f([(44, -122), (76, -130), (104, -106)]), 9 * s, mal(col, .4)); e.f(f(kreis(212, 82, 14, 18)), SCHWARZ); e.s(f([(212, 142), (176, 130), (150, 124)]), 8 * s, SCHWARZ)

# ── Himmel und Orte dieser Folge ──
morgen = lambda h=1.0, s=3: grund(mal((92, 92, 128), h), mal((248, 164, 150), h), s, .3)      # Bleigrau in Rosa
blei = lambda h=1.0, s=5: grund(mal((92, 104, 126), h), mal((40, 42, 60), h), s, .42)
zinn = lambda h=1.0, s=7: grund(mal((222, 74, 48), h), mal((90, 20, 32), h), s, .42)
warm = lambda h=1.0, s=9: grund(mal((226, 160, 92), h), mal((112, 58, 50), h), s, .38)
nachtl = lambda h=1.0, s=11: grund(mal((44, 46, 78), h), mal((72, 58, 92), h), s, .42)
filz = lambda h=1.0, s=13: grund(mal((44, 130, 90), h), mal((14, 52, 46), h), s, .4)


def feld(e, y=900, col=SCHNEE, seed=2):
    """Schneefläche"""
    r = np.random.default_rng(seed); e.f([(-80, y), (300, y - 14), (700, y + 8), (1160, y - 6), (1160, 2000), (-80, 2000)], col)
    for i in range(12): x, yy, l = r.uniform(-60, 1000), y + 20 + i * 30, r.uniform(90, 260); e.s([(x, yy), (x + l * .5, yy - 7), (x + l, yy + 4)], 9, SCHNEE2)


def soldat(e, x, y, s=1.0, col=RISS, kante=None, ziel=0):
    """Schattenriss mit Pickelhaube, Füße (0, 0), Höhe 900. ziel=1 oder -1: legt in diese Richtung an"""
    f = form(x, y, s, ziel < 0)
    for v in (-1, 1): e.f(f([(v * 8, -420), (v * 82, -420), (v * 74, -20), (v * 100, 0), (v * 12, 0)]), col, False)
    e.f(f([(-60, -760), (-116, -720), (-104, -520), (-120, -330), (120, -330), (104, -520), (116, -720), (60, -760)]), col); hx = 26 if ziel else 0
    e.f(f([(hx + a, b) for a, b in kreis(0, -812, 52, 62)]), col); e.f(f([(hx - 74, -826), (hx - 62, -890), (hx, -924), (hx + 62, -890), (hx + 82, -822)]), col); e.f(f([(hx - 12, -910), (hx + 12, -910), (hx + 3, -992), (hx - 3, -992)]), col, False)
    if ziel:
        e.s(f([(-60, -700), (70, -640), (190, -744)]), 62 * s, col, True, False); e.s(f([(60, -700), (190, -660), (300, -756)]), 52 * s, col, True, False); e.f(f([(-10, -760), (60, -790), (640, -806), (640, -784), (300, -764), (70, -742), (-6, -700)]), col, False)
        if kante: e.s(f([(60, -792), (640, -808)]), 7 * s, kante, False, False)
    else:
        e.s(f([(-104, -700), (-136, -540), (-60, -440)]), 56 * s, col, True, False); e.s(f([(104, -700), (150, -560), (118, -440)]), 56 * s, col, True, False); e.f(f([(96, -420), (150, -420), (146, -1010), (132, -1010)]), col, False); e.f(f([(136, -1000), (144, -1000), (141, -1180)]), col, False)
        if kante: e.s(f([(141, -1170), (146, -1000), (150, -440)]), 7 * s, kante, False, False)
    if kante: e.s(f([(hx - 70, -830), (hx - 60, -888), (hx, -922), (hx + 56, -890)]), 9 * s, kante); e.s(f([(-58, -756), (-112, -718), (-104, -560)]), 9 * s, kante)


def stadt(e, y=900, col=(66, 60, 92), gold=GOLDG, s=1.0):
    """Petersburg: Peter-und-Paul-Nadel, Isaakskuppel, Paläste"""
    r = np.random.default_rng(8); x = -60
    while x < 1140: b = r.uniform(90, 190); h = r.uniform(110, 200); kasten(e, x, y - h, x + b, y + 10, mal(col, r.uniform(.8, 1.1))); [kasten(e, a, y - h + 34, a + 16, y - h + 64, (250, 196, 120) if r.random() < .4 else mal(col, .55)) for a in np.arange(x + 18, x + b - 24, 38)]; x += b
    f = form(300, y, s); kasten(e, 300 - 60 * s, y - 330 * s, 300 + 60 * s, y, mal(col, .8)); kasten(e, 300 - 42 * s, y - 430 * s, 300 + 42 * s, y - 320 * s, mal(col, .95)); e.f(f([(-40, -430), (-14, -500), (-5, -800), (5, -800), (14, -500), (40, -430)]), gold, False); e.f(f([(4, -430), (4, -790), (14, -500), (40, -430)]), mal(gold, .6), False); e.s(f([(0, -790), (0, -850)]), 6, gold, False, False); e.s(f([(-16, -828), (16, -828)]), 6, gold, False, False)
    f = form(760, y, s); kasten(e, 760 - 190 * s, y - 190 * s, 760 + 190 * s, y, mal(col, .8)); [kasten(e, 760 + a * s, y - 180 * s, 760 + (a + 18) * s, y, mal(col, 1.35)) for a in range(-170, 170, 46)]; kasten(e, 760 - 100 * s, y - 300 * s, 760 + 100 * s, y - 180 * s, mal(col, 1.0)); p = e.f(f([(-116, -296), (-108, -390), (-60, -470), (0, -500), (60, -470), (108, -390), (116, -296)]), gold); e.in_(p, f([(30, -520), (50, -290), (200, -290), (200, -520)]), mal(gold, .55)); kasten(e, 760 - 18 * s, y - 560 * s, 760 + 18 * s, y - 490 * s, mal(col, 1.2)); e.f(f([(-22, -556), (0, -606), (22, -556)]), gold); e.s(f([(0, -596), (0, -650)]), 6, gold, False, False); e.s(f([(-15, -632), (15, -632)]), 6, gold, False, False)


def pfahl(e, x, y, s=1.0, col=(176, 122, 88)): h_ = 1110 * s; kasten(e, x - 48 * s, y - h_, x + 48 * s, y, col); kasten(e, x + 10 * s, y - h_, x + 48 * s, y, mal(col, .55)); e.f([(x - 58 * s, y - h_ + 10 * s), (x, y - h_ - 30 * s), (x + 58 * s, y - h_ + 10 * s)], SCHNEE)


def verurteilt(e, x, y, s=1.0):
    """Ganze Figur im weißen Totenhemd am Pfahl, Augen verbunden, Füße (0, 0)"""
    f = form(x, y, s); pfahl(e, x, y, s); [e.f(f([(v * 12, -80), (v * 66, -80), (v * 78, 0), (v * 14, 0)]), TINTE, False) for v in (-1, 1)]
    p = e.f(f([(-60, -690), (-130, -640), (-136, -420), (-170, -60), (170, -60), (136, -420), (130, -640), (60, -690)]), HEMD); e.in_(p, f([(30, -700), (50, -400), (40, -40), (260, -40), (260, -700)]), mal((196, 182, 200), .8)); [e.s(f([(a, -380), (a * 1.25, -80)]), 9 * s, (150, 136, 160)) for a in (-70, -20, 30, 80)]
    [e.s(f([(-140, yy), (0, yy + 22), (140, yy)]), 17 * s, (120, 84, 62), True, False) for yy in (-520, -480, -300)]
    k = form(x, y - 772 * s, s * .56); kopf(e, k, HR, 1, "zu", "ernst"); haar = (62, 42, 40); e.f(k([(-122, -30), (-136, -120), (-80, -196), (0, -212), (80, -196), (136, -120), (122, -30), (90, -96), (0, -124), (-90, -96)]), haar); binde(e, k)


def binde(e, f, col=HEMD):
    p = e.f(f([(-126, -62), (0, -46), (126, -62), (128, 14), (0, 32), (-128, 14)]), col); e.in_(p, f([(46, -90), (46, 60), (200, 60), (200, -90)]), mal(col, .64), False); [e.s(f([(-120, a), (0, a + 16), (120, a)]), 5 * f.s, mal(col, .55)) for a in (-38, -12)]


# ── Menschen dieser Folge ──
def dosto(e, f, seite=1, augen="offen", mund="ernst", blickx=0, tracht="hemd", alt=False, bind=False, koerper=True):
    """Hohe Stirn, dünnes aschblondes Haar, schütterer Bart. tracht: hemd (Totenhemd), rock, soldat, haft. alt: Vollbart, Geheimratsecken"""
    s = f.s; H_ = (112, 78, 58) if alt else HAAR
    if koerper:
        hals(e, f, HE)
        if tracht == "rock": rock(e, f, (62, 58, 84) if not alt else (52, 46, 58), seite); e.f(f([(-60, 300), (0, 324), (60, 300), (66, 366), (0, 344), (-66, 366)]), ZINN2 if alt else TINTE)
        elif tracht == "soldat":
            gewand(e, f, (112, 104, 112), seite, ZINN); [e.f(f(kreis(0, y, 15)), GOLDG) for y in (400, 520, 640)]
            for v in (-1, 1): e.f(f([(v * 190, 236), (v * 330, 290), (v * 350, 340), (v * 200, 290)]), ZINN if v != seite else ZINN2, False)
        else:
            c = HEMD if tracht == "hemd" else (128, 118, 116); gewand(e, f, c, seite, mal(c, .84)); e.f(f([(-46, 196), (46, 196), (0, 330)]), HE["s"], False)
    kopf(e, f, HE, seite, augen, mund, blickx, .92)
    for v in (-1, 1): e.f(f([(v * 58, 56), (v * 92, 34), (v * 84, 92), (v * 62, 112)]), mal(HE["s"], 1.18 if v != seite else .5))      # eingefallene Wangen
    if alt:
        b = e.f(f([(-108, 30), (-84, 70), (-44, 84), (0, 78), (44, 84), (84, 70), (108, 30), (118, 130), (98, 240), (46, 330), (0, 352), (-46, 330), (-98, 240), (-118, 130)]), H_); e.in_(b, f([(seite * 34, 0), (seite * 30, 380), (seite * 300, 380), (seite * 300, 0)]), mal(H_, .55)); [e.s(f([(x, 120 + abs(x) * -.3), (x * 1.05, 230), (x * .6, 330 - abs(x) * .6)]), 6 * s, mal(H_, .5 if x * seite > 0 else 1.5)) for x in (-84, -56, -28, 28, 56, 84)]
        e.f(f([(-40, 116), (0, 108), (40, 116), (20, 134), (-20, 134)]), HE["l"]); e.s(f([(-38, 122), (0, 119), (38, 122)]), 6 * s, SCHWARZ)
        [e.s(f([(0, 88), (v * 34, 92), (v * 70, 118)]), 26 * s, H_ if v != seite else mal(H_, .7)) for v in (-1, 1)]
    else:
        r = np.random.default_rng(6)
        for i in range(74):      # Bartstoppeln der Haft
            a = r.uniform(-1.25, 1.25); q = r.uniform(.84, .98); x, y = 112 * q * math.sin(a), 20 + 176 * q * math.cos(a) * (1 if abs(a) < .9 else 1.1)
            if y > 60 and not (abs(x) < 52 and 88 < y < 150): e.s(f([(x, y), (x * 1.03, y + 15)]), 5 * s, H_ if x * seite < 30 else mal(H_, .5))
    for v in (-1, 1):      # Haar: hohe Stirn, seitlich voll
        c = H_ if v != seite else mal(H_, .55); e.f(f([(v * 96, -128), (v * 134, -110), (v * 144, -40), (v * 132, 22), (v * 106, 10), (v * 104, -60)]), c); [e.s(f([(v * (106 + i * 11), -112 + i * 8), (v * (116 + i * 8), -10)]), 5 * s, mal(c, 1.5)) for i in range(3)]
    p = e.f(f([(-134, -84), (-128, -160), (-70, -214), (10, -226), (90, -204), (134, -150), (134, -84), (104, -134), (70, -158 if alt else -132), (-40, -176 if alt else -158), (-84, -146)]), H_); e.in_(p, f([(seite * 44, -300), (seite * 44, 0), (seite * 200, 0), (seite * 200, -300)]), mal(H_, .55), False); [e.s(f([(-70 + i * 22, -154 - i * 3), (-30 + i * 26, -196), (30 + i * 22, -190 + i * 5)]), 5 * s, mal(H_, 1.55)) for i in range(5)]
    if tracht == "soldat": m = e.f(f([(-140, -118), (-150, -196), (-90, -244), (0, -256), (90, -244), (150, -196), (140, -118), (0, -136)]), (84, 78, 92)); e.in_(m, f([(seite * 40, -300), (seite * 200, -300), (seite * 200, -80), (seite * 40, -80)]), (42, 38, 52), False); e.s(f([(-140, -128), (0, -146), (140, -128)]), 32 * s, ZINN, True, False); e.f(f([(-104, -116), (0, -130), (104, -116), (70, -86), (0, -80), (-70, -86)]), TINTE)
    if bind: binde(e, f)


def zar(e, f, seite=1, augen="eng", mund="ernst", blickx=0):
    """Nikolaus I.: Uniform, Epauletten, gezwirbelter Schnurrbart, Orden, blaues Band"""
    s = f.s; hals(e, f, HZ); gewand(e, f, (36, 62, 60), seite, ZINN); e.f(f([(-78, 176), (78, 176), (90, 250), (0, 286), (-90, 250)]), ZINN); e.s(f([(-84, 214), (0, 246), (84, 214)]), 10 * s, GOLDG)
    e.s(f([(-210, 270), (-40, 540), (180, 900)]), 74 * s, (74, 128, 176), False, False)
    for v in (-1, 1): c = GOLDG if v != seite else mal(GOLDG, .6); e.f(f([(v * 180, 240), (v * 300, 256), (v * 372, 316), (v * 350, 360), (v * 210, 310)]), c); [e.s(f([(v * (236 + i * 24), 318 + i * 8), (v * (242 + i * 26), 396 + i * 8)]), 14 * s, mal(c, .85), False, False) for i in range(6)]
    [e.f(f(kreis(64, y, 14)), GOLDG) for y in (400, 520, 640)]; stern(e, *f([(-190, 470)])[0], 74 * s, GOLDG); e.f(f(kreis(-190, 470, 20)), ZINN)
    kopf(e, f, HZ, seite, augen, mund, blickx, 1.0); h = (92, 60, 46)
    p = e.f(f([(-124, 20), (-140, -100), (-96, -190), (0, -206), (100, -190), (140, -100), (124, 20), (104, -84), (60, -150), (-20, -140), (-84, -150), (-106, -84)]), h); e.in_(p, f([(seite * 40, -300), (seite * 40, 60), (seite * 200, 60), (seite * 200, -300)]), mal(h, .55), False)
    for v in (-1, 1): e.f(f([(0, 78), (v * 44, 78), (v * 92, 96), (v * 132, 58), (v * 118, 112), (v * 74, 124), (0, 104)]), h if v != seite else mal(h, .6)); e.f(f([(v * 104, 0), (v * 124, 0), (v * 116, 84), (v * 92, 60)]), h if v != seite else mal(h, .5))


def bischof(e, f, seite=-1):
    """Orthodoxer Bischof: schwarzer Schleier, grauer Bart, Kreuz"""
    s = f.s; e.f(f([(-150, -160), (-190, 100), (-260, 420), (260, 420), (190, 100), (150, -160)]), (30, 26, 38)); gewand(e, f, (74, 34, 60), seite, (74, 34, 60)); kopf(e, f, HR, seite, "eng", "ernst"); b = e.f(f([(-108, 30), (-60, 84), (0, 78), (60, 84), (108, 30), (124, 180), (70, 360), (0, 420), (-70, 360), (-124, 180)]), (196, 190, 194)); e.in_(b, f([(seite * 30, 0), (seite * 30, 440), (seite * 300, 440), (seite * 300, 0)]), (112, 106, 122)); [e.s(f([(x, 130), (x * 1.1, 240), (x * .5, 380)]), 7 * s, (120, 112, 128)) for x in (-80, -45, 45, 80)]; e.s(f([(-44, 116), (0, 110), (44, 116)]), 10 * s, HR["l"])
    m = e.f(f([(-132, -96), (-146, -330), (146, -330), (132, -96), (0, -120)]), (40, 34, 48), False); e.in_(m, f([(seite * 40, -400), (seite * 300, -400), (seite * 300, 0), (seite * 40, 0)]), (18, 16, 24), False); kx, ky = 0, -220; e.s(f([(kx, ky - 60), (kx, ky + 60)]), 15 * s, GOLDG, False, False); e.s(f([(kx - 34, ky - 22), (kx + 34, ky - 22)]), 15 * s, GOLDG, False, False)


# ── Dinge ──
def buch(e, f, b, h, col, titel=None, g=60):
    e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), TINTE, False); p = e.f(f([(-b + 8, -h + 8), (b - 8, -h + 8), (b - 8, h - 8), (-b + 8, h - 8)]), col, False); e.in_(p, f([(-b, -h), (-b + 46, -h), (-b + 46, h), (-b, h)]), mal(col, .6), False); e.s(f([(-b + 76, -h + 34), (b - 34, -h + 34), (b - 34, h - 34), (-b + 76, h - 34), (-b + 76, -h + 34)]), 7 * f.s, GOLDG, False, False)
    if titel: [ft(e, f, 20, (i - (len(titel) - 1) / 2) * g * 1.25, t, g, PAPIER) for i, t in enumerate(titel)]


def ruecken(e, x, y, b, h, col, t, dreh=0.0, g=56): f = form(x, y, 1, dreh=dreh); e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), TINTE, False); p = e.f(f([(-b + 6, -h + 6), (b - 6, -h + 6), (b - 6, h - 6), (-b + 6, h - 6)]), col, False); [e.f(f([(v * (b - 34) - 7, -h + 6), (v * (b - 34) + 7, -h + 6), (v * (b - 34) + 7, h - 6), (v * (b - 34) - 7, h - 6)]), GOLDG, False) for v in (-1, 1)]; ft(e, f, 0, -4, t, g, PAPIER)


def stehbuch(e, x, y, h, c): h *= 1.4; kasten(e, x - 29, y - h, x + 29, y, TINTE); kasten(e, x - 23, y - h + 6, x + 23, y, c); [kasten(e, x - 23, y - h * k, x + 23, y - h * k + 12, GOLDG) for k in (.85, .3)]


def uhr(e, x, y, r, rest=True):
    e.f(kreis(x, y - r * 1.2, r * .16, r * .2), GOLDG); e.f(kreis(x, y, r * 1.12, n=40), mal(GOLDG, .5)); e.f(kreis(x, y, r * 1.06, n=40), GOLDG); e.f(kreis(x, y, r * .94, n=40), PAPIER)
    if rest: e.f([(x, y)] + [(x + r * .86 * math.sin(a), y - r * .86 * math.cos(a)) for a in np.linspace(-.62, 0, 10)], ZINN, False)
    for i in range(12): a = i * math.pi / 6; e.s([(x + r * k * math.sin(a), y - r * k * math.cos(a)) for k in (.74 if i % 3 else .68, .86)], r * (.03 if i % 3 else .055), TINTE, False, False)


def zeiger(L, x, y, r, a0, tempo, stunde=-.35, tiefe=1.02):
    e = E(tiefe, mitte=(x, y), weg=lambda t: (0, 0, 1, a0 + tempo * (math.floor(t * 2) / 2 + .5 * weich((t * 2 % 1) / .25)), 1)); e.f([(x - r * .035, y + r * .14), (x - r * .02, y - r * .8), (x + r * .02, y - r * .8), (x + r * .035, y + r * .14)], TINTE, False); L.append(e); h = E(tiefe); q = form(x, y, 1, dreh=stunde); h.f(q([(-r * .045, r * .1), (-r * .03, -r * .5), (r * .03, -r * .5), (r * .045, r * .1)]), TINTE, False); h.f(kreis(x, y, r * .07), ZINN); L.append(h)


def gitter(L, x, y, b, h, col=(250, 206, 176)):
    """Zellenfenster mit Lichtbahn"""
    e = E(.4); kasten(e, x - b - 26, y - h - 26, x + b + 26, y + h + 26, (38, 38, 54)); kasten(e, x - b, y - h, x + b, y + h, col); [kasten(e, x + k * b * .5 - 9, y - h, x + k * b * .5 + 9, y + h, TINTE) for k in (-1, 0, 1)]; kasten(e, x - b, y - 8, x + b, y + 8, TINTE); L.append(e); L.append(E(.5, True).strahl([(x - b, y - h), (x + b, y - h), (x + b + 330, 1300), (x - b + 60, 1300)] if x < 540 else [(x - b, y - h), (x + b, y - h), (x + b - 60, 1300), (x - b - 330, 1300)], (240, 180, 160), .42))


def mauer(e, col=(70, 72, 92), y1=2000):
    kasten(e, -60, -60, 1140, y1, mal(col, .6)); r = np.random.default_rng(4)
    for j in range(24):
        for i in range(-1, 7): x = i * 190 + (95 if j % 2 else 0); kasten(e, x + 5, j * 86 - 40, x + 184, j * 86 + 38, mal(col, r.uniform(.78, 1.05)))


def kerze_(L, x, y, h=170, r=420, k=.5): e = E(1.05); li = E(1.1, True, flacker=.3); kerze(e, li, x, y, h, 34, k, r); L.append(e); L.append(li)


def brief(e, f, b=330, h=420, n=9, gross=None): blatt(e, f, b, h); (gross and ft(e, f, -b * .28, -h + 84, gross, 78, TINTE, 0, FK)); q = f([(-b + 60, -h + (170 if gross else 80))])[0]; boegen(e, q[0], q[1], (2 * b - 120) * f.s, 62 * f.s, n, (62, 54, 74), 4, 6 * f.s)


def schlittenzug(e, x, y, s, col=RISS):
    f = form(x, y, s); q = e.f(f([(170, -200), (250, -260), (420, -250), (480, -300), (540, -330), (590, -280), (570, -250), (520, -240), (500, -170), (440, -140), (240, -140)]), col); [e.s(f(p), 24 * s, col, True, False) for p in ([(240, -160), (210, -80), (180, 0)], [(270, -150), (300, -70), (280, 0)], [(450, -160), (490, -80), (530, -10)], [(470, -160), (440, -70), (470, 0)])]; e.s(f([(180, -200), (130, -160), (130, -90)]), 18 * s, col); e.s(f([(480, -240), (300, -210), (60, -110)]), 8 * s, col, False, False)
    e.f(f([(-260, -120), (60, -120), (90, -40), (-250, -40)]), col, False); e.s(f([(-290, -10), (60, -10), (120, -50)]), 16 * s, col, True, False)
    for a, b in ((-190, 1.0), (-90, .95), (10, 1.05)): e.f(f([(a - 50, -110), (a - 44, -210 * b), (a, -240 * b), (a + 44, -210 * b), (a + 50, -110)]), col); e.f(f(kreis(a, -268 * b, 32, 36)), col)


def birke(e, x, y, h, w=30): e.f([(x - w * .5, y), (x - w * .3, y - h), (x + w * .3, y - h), (x + w * .5, y)], (222, 208, 212), False); r = np.random.default_rng(int(x) + 100); [e.f([(x - w * .45, y - h * u), (x + w * r.uniform(-.1, .4), y - h * u - 5), (x - w * .45, y - h * u - 12)], TINTE, False) for u in np.linspace(.05, .95, 12)]; [e.s([(x, y - h * u), (x + v * 80, y - h * u - 90), (x + v * 130, y - h * u - 100)], 10, (120, 100, 122)) for u, v in ((.5, 1), (.62, -1), (.75, 1), (.86, -1))]


def roulette(L, x, y, r, tempo=1.6, tiefe=1.0):
    e = E(tiefe - .02); e.f(kreis(x, y, r * 1.22, n=50), (62, 34, 30)); e.f(kreis(x, y, r * 1.16, n=50), (132, 76, 48)); e.f(kreis(x, y, r * 1.03, n=50), GOLDG); L.append(e)
    w = E(tiefe, mitte=(x, y), weg=lambda t: (0, 0, 1, t * tempo, 1)); n = 24
    for i in range(n): a, b = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n; w.f([(x + q * math.cos(c), y + q * math.sin(c)) for q, c in ((r, a), (r, (a + b) / 2), (r, b), (r * .6, b), (r * .6, a))], FILZ if i == 0 else (ZINN if i % 2 else TINTE), False); w.s([(x + r * .6 * math.cos(a), y + r * .6 * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], 6, GOLDG, False, False)
    w.f(kreis(x, y, r * .6, n=40), GOLDG); w.f(kreis(x, y, r * .56, n=40), (120, 66, 44)); [w.s([(x, y), (x + r * .42 * math.cos(a), y + r * .42 * math.sin(a))], r * .07, GOLDG, False, False) for a in np.arange(4) * math.pi / 2]; w.f(kreis(x, y, r * .13), (255, 220, 140)); L.append(w)
    b = E(tiefe + .02, mitte=(x, y), weg=lambda t: (0, 0, 1, -t * tempo * 2.1, 1)); b.f(kreis(x + r * 1.1, y, r * .06), (255, 252, 244)); L.append(b)


def muenzfall(L, x0, x1, seed=1, n=3, v=700):
    r = np.random.default_rng(seed)
    for j in range(n):
        e = E(1.1 + .05 * j, weg=lambda t, j=j: (0, (t * v * (1 + .2 * j) + j * 500) % 1700 - 1300, 1, 0, 1))
        for i in range(7): x, y = r.uniform(x0, x1), r.uniform(200, 1500); a = r.uniform(.3, 1); e.f(kreis(x, y, 34, 34 * a), mal(GOLDG, .55)); e.f(kreis(x, y - 5, 32, 32 * a), GOLDG); e.f(kreis(x, y - 5, 20, 20 * a), mal(GOLDG, .8))
        L.append(e)


def drei(L, ys=760, a=("offen", "ernst"), b=("zu", "ernst")):
    """Drei Männer im weißen Hemd, Dostojewski in der Mitte"""
    e = E(.9, mitte=(200, 1200), weg=wipp(.006, 1.6)); mann(e, form(190, ys - 20, .8), 1, *a, 6, HEMD, (58, 40, 40), HR); L.append(e); e = E(.92, mitte=(880, 1200), weg=wipp(.006, 1.8, 1)); mann(e, form(890, ys - 10, .8), 1, *b, 0, HEMD, (150, 104, 66), HR); L.append(e)


# ── Einstellungen ──
def s01():
    L = [grund((226, 84, 58), (255, 190, 150), 3, .28)]; L.append(licht(540, 640, 900, (255, 210, 160), .5)); s = E(.2); sonne(s, 540, 560, 190, (255, 226, 190)); L.append(s); e = E(.7); [soldat(e, x, 1240, .80, (74, 34, 50)) for x in (60, 300, 540, 780, 1020)]; L.append(e)
    v = E(1.1, mitte=(540, 1200), weg=lambda t: (0, -10 * weich(t / .4), 1.0 + .02 * t, 0, 1)); [soldat(v, x, 1560, 1.22, (24, 18, 30), ZINN) for x in (150, 530, 910)]; L.append(v); return L
def s02():
    L = [zinn(1.0, 5)]; L.append(licht(540, 480, 700, (255, 170, 130), .5)); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); dosto(e, form(540, 740, 1.32), 1, "gross", "ernst"); L.append(e); return L
def s03():
    L = [morgen(1.0, 3)]; L.append(licht(620, 760, 800, (255, 190, 160), .5)); s = E(.15); sonne(s, 540, 640, 84, (255, 214, 190)); L.append(s); e = E(.5); stadt(e, 940, s=.92); L.append(e); v = E(1.0); feld(v, 940); L.append(v); return L
def s04():
    L = [morgen(.9, 13)]; L.append(licht(540, 640, 800, (255, 190, 160), .4)); m = E(.4); stadt(m, 700, (92, 82, 112), mal(GOLDG, .8), .55); L.append(m); b = E(.6); feld(b, 700, seed=5); menge(b, 760, 26, 60, (66, 52, 76), 3); kasten(b, -60, 860, 1140, 900, (66, 52, 76)); L.append(b)
    e = E(1.0); feld(e, 880, seed=7); K = (44, 34, 48); e.f([(200, 860), (880, 860), (980, 1010), (100, 1010)], (84, 62, 72), False); kasten(e, 100, 1010, 980, 1130, K); [kasten(e, x, 1010, x + 10, 1130, mal(K, .5)) for x in range(130, 970, 60)]; [kasten(e, x - 9, 640, x + 9, 900, TINTE) for x in (330, 540, 750)]; [soldat(e, x, 1000, .26, TINTE) for x in (170, 240, 840, 910)]; L.append(e); return L
def s05():
    L = [morgen(1.0, 23)]; L.append(licht(540, 560, 800, (255, 200, 180), .45)); b = E(.5); feld(b, 1000); L.append(b); e = E(1.0); [verurteilt(e, x, 1240 + d, .98) for x, d in ((210, 0), (540, 30), (870, 0))]; L.append(e); return L
def s06():
    L = [blei(1.2, 25)]; L.append(licht(540, 420, 760, (255, 190, 170), .5)); drei(L); m = E(1.05, mitte=(540, 1200), weg=wipp(.005, 2)); dosto(m, form(540, 640, 1.06), 1, "offen", "ernst", -10); L.append(m); return L
def s07():
    L = [zinn(.9, 27)]; L.append(licht(540, 600, 800, (255, 190, 140), .5)); e = E(1.0); uhr(e, 540, 640, 360); L.append(e); zeiger(L, 540, 640, 360, -.62, .06); return L
def s08():
    L = [warm(1.0, 29)]; L.append(licht(300, 420, 760, (255, 210, 140), .5)); r = E(.5); [stehbuch(r, 100 + i * 62, 556, 180 + i * 37 % 50 * 2, c) for i, c in enumerate(((112, 44, 46), (60, 84, 96), (134, 92, 48), (72, 60, 92)))]; [stehbuch(r, 800 + i * 62, 556, 170 + i * 29 % 40 * 2, c) for i, c in enumerate(((60, 84, 96), (112, 44, 46), (72, 60, 92), (134, 92, 48)))]; kasten(r, -60, 560, 1140, 590, (70, 40, 38)); L.append(r); e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 2)); dosto(e, form(540, 560, 1.12), 1, "offen", "froh", 0, "rock"); L.append(e); return L
def s09():
    L = [warm(1.1, 31)]; L.append(licht(540, 600, 820, (255, 224, 150), .7)); s = E(.4, mitte=(540, 620), weg=lambda t: (0, 0, 1, .12 * t, 1)); [s.f([(540, 620), (540 + 1300 * math.cos(a), 620 + 1300 * math.sin(a)), (540 + 1300 * math.cos(a + .2), 620 + 1300 * math.sin(a + .2))], (250, 196, 116), False) for a in np.arange(0, 6.28, .4488)]; L.append(s); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 40 * (1 - weich(t / .4)), .92 + .08 * weich(t / .4), -.05 + .02 * math.sin(t * 2), 1)); buch(e, form(540, 640, 1.0), 270, 370, (120, 40, 46), ["Arme", "Leute"], 104); ft(e, form(540, 640), 20, -262, "F. Dostojewski", 50, GOLDG); L.append(e); return L
def s10():
    L = [blei(1.0, 33)]; L.append(licht(540, 420, 760, (255, 200, 180), .45)); e = E(1.0, mitte=(540, 600), weg=lambda t: (0, 0, 1, -.03 + .01 * t, 1)); f = form(540, 640); brief(e, f, 340, 430, 5); e.f(f([(-280, -370), (280, -370), (280, -200), (-280, -200)]), PAPIER, False); ft(e, f, 0, -300, "Anklage", 130, ZINN2); L.append(e); s = E(1.05, mitte=(700, 900), weg=lambda t: (0, 0, 1 + 1.4 * (1 - weich((t - .5) / .18)), 0, weich((t - .45) / .08))); s.f([(700 + (104 if i % 2 else 90) * math.cos(i * .26), 930 + (104 if i % 2 else 90) * math.sin(i * .26)) for i in range(24)], ZINN); s.f(kreis(700, 930, 66), ZINN2); s.f(kreis(700, 930, 58), ZINN); s.text((700, 926), "N I", FB(62), ZINN2); L.append(s); return L
def s11():
    L = [nachtl(.9, 35)]; li = E(.6, True, flacker=.2).schein(540, 470, 700, (255, 190, 100), .85); L.append(li); e = E(.8); e.s([(540, -20), (540, 260)], 8, TINTE, False, False); e.f([(420, 340), (480, 250), (600, 250), (660, 340)], (150, 60, 50), False); e.f(kreis(540, 350, 44, 30), (255, 236, 180)); L.append(e)
    m = E(.95); [mann(m, form(x, y, .66, dreh=d), sd, "offen", "auf" if i == 1 else "ernst", bx, c, h, HR) for i, (x, y, d, sd, bx, c, h) in enumerate(((190, 620, .06, -1, 12, (84, 100, 92), (50, 36, 38)), (890, 620, -.06, 1, -12, (128, 74, 64), (150, 100, 60))))]; dosto(m, form(540, 600, .7), 1, "offen", "auf", 0, "rock"); L.append(m)
    v = E(1.1); v.f([(-60, 930), (1140, 930), (1140, 2000), (-60, 2000)], (92, 52, 46), False); v.f([(-60, 930), (1140, 930), (1140, 960), (-60, 960)], (156, 96, 66), False); f = form(540, 930, .9); v.f(f([(-60, 0), (-80, -20), (80, -20), (60, 0)]), GOLDG); q = v.f(f([(-54, -20), (-88, -120), (-70, -190), (70, -190), (88, -120), (54, -20)]), GOLDG); v.in_(q, f([(24, -220), (40, 0), (200, 0), (200, -220)]), mal(GOLDG, .5)); v.f(f([(-40, -190), (0, -240), (40, -190)]), GOLDG); v.s(f([(0, -90), (0, -50), (0, -40)]), 14, TINTE); [(v.f(kreis(x, 916, 44, 14), PAPIER), v.f([(x - 30, 910), (x - 34, 856), (x + 34, 856), (x + 30, 910)], PAPIER, False)) for x in (300, 780)]; L.append(v); return L
def s12():
    L = [blei(.9, 37)]; L.append(licht(540, 560, 760, (255, 180, 140), .5)); e = E(1.0, mitte=(540, 700), weg=wipp(.01, 3)); buch(e, form(560, 860, 1, dreh=.05), 300, 120, (64, 84, 96)); buch(e, form(530, 640, 1, dreh=-.06), 290, 110, (120, 92, 50)); buch(e, form(550, 430, 1, dreh=.03), 280, 105, (116, 44, 50))
    for pts in ([(230, 260), (540, 640), (860, 1000)], [(860, 260), (540, 640), (230, 1000)]):
        p = kurve(pts, False); n = 15; q = [p[int(i * (len(p) - 1) / (n - 1))] for i in range(n)]
        for i, (x, y) in enumerate(q): e.s([(x + 30 * math.cos(a), y + (30 if i % 2 else 22) * math.sin(a)) for a in np.linspace(0, 6.28, 14)], 15, (170, 172, 184) if i % 2 else (112, 114, 132), True, False)
    kasten(e, 440, 610, 640, 790, TINTE); kasten(e, 450, 620, 630, 780, GOLDG); kasten(e, 560, 620, 630, 780, mal(GOLDG, .62)); e.s([(480, 610), (484, 530), (540, 496), (596, 530), (600, 610)], 30, (150, 152, 166), True, False); e.f(kreis(540, 680, 22), TINTE); e.f([(530, 690), (550, 690), (558, 748), (522, 748)], TINTE, False); L.append(e); return L
def s13():
    L = [nachtl(1.0, 39)]; L.append(licht(300, 700, 820, (255, 190, 110), .7)); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 2)); dosto(e, form(560, 500, 1.08), 1, "offen", "auf", -8, "rock"); L.append(e); b = E(1.08, mitte=(560, 1100), weg=lambda t: (0, 5 * math.sin(t * 3), 1, .012 * math.sin(t * 2), 1)); f = form(560, 960, .8); brief(b, f, 280, 220, 6); [finger(b, [(560 + v * 300, 1010 + i * 40), (560 + v * 214, 1000 + i * 40)], 42, HE["h"]) for v in (-1, 1) for i in range(3)]; L.append(b); kerze_(L, 170, 880, 260); return L
def s14():
    L = [zinn(.85, 41)]; L.append(licht(540, 420, 760, (255, 180, 130), .45)); a = E(.95, mitte=(280, 1100), weg=wipp(.007, 1.7)); zar(a, form(280, 560, .98), -1, "eng", "ernst", 8); L.append(a); b = E(1.0, mitte=(820, 1100), weg=wipp(.007, 1.9, 1)); bischof(b, form(830, 640, .9), 1); L.append(b); return L
def s15():
    L = [blei(.7, 43)]; m = E(.2); mauer(m); L.append(m); gitter(L, 300, 400, 130, 170); e = E(.6); [e.s([(610 + (i % 4) * 90 + (i // 4) * 0, 330 + (i // 4) * 190), (616 + (i % 4) * 90, 460 + (i // 4) * 190)], 20, (236, 220, 214), False) for i in range(8)]; L.append(e)
    f = E(1.0, mitte=(600, 1200), weg=wipp(.005, 1.5)); dosto(f, form(560, 860, .82), 1, "offen", "ernst", -12, "haft"); L.append(f); return L
def s16():
    L = [morgen(.85, 45)]; L.append(licht(540, 520, 760, (255, 180, 160), .5)); b = E(.5); feld(b, 960); L.append(b); e = E(1.0); pfahl(e, 540, 1180, .92); e.f(kreis(540, 1190, 150, 30), SCHNEE2); [e.s([(498, y), (540, y + 14), (584, y)], 22, (164, 118, 82), True, False) for y in (560, 590, 620)]; L.append(e); s = E(1.05, mitte=(580, 600), weg=lambda t: (0, 0, 1, .09 * math.sin(t * 2.3), 1)); s.s([(580, 606), (610, 720), (596, 860), (620, 930)], 22, (164, 118, 82), True, False); L.append(s); return L
def s17():
    L = [morgen(.95, 47)]; L.append(licht(540, 440, 760, (255, 200, 170), .5)); a = E(.9, mitte=(540, 1200), weg=lambda t: (50 * (1 - weich(t / .8)) * -1, 0, 1, .02, 1)); mann(a, form(250, 600, .92, dreh=.12), -1, "zu", "ernst", 0, HEMD, (58, 40, 40), HR); L.append(a); b = E(.92, mitte=(540, 1200), weg=lambda t: (50 * (1 - weich(t / .8)), 0, 1, -.02, 1)); mann(b, form(830, 600, .92, dreh=-.12), 1, "zu", "ernst", 0, HEMD, (150, 104, 66), HR); L.append(b)
    m = E(1.0, mitte=(540, 1100)); dosto(m, form(540, 540, 1.02), 1, "zu", "schmerz" if 0 else "ernst"); L.append(m); h = E(1.05, mitte=(540, 1000), weg=lambda t: (0, 0, 1 + .08 * (1 - weich(t / .8)), 0, 1))
    for v in (-1, 1): h.s([(540 + v * 560, 1010), (540 + v * 420, 900), (540 + v * 250, 800)], 142, mal(HEMD, .55), True, False); h.s([(540 + v * 560, 1010), (540 + v * 420, 900), (540 + v * 250, 800)], 128, mal(HEMD, .94 if v < 0 else .8), True, False); [finger(h, [(540 + v * 250, 760 + i * 34), (540 + v * 140, 776 + i * 34)], 38, HR["h"] if v < 0 else mal(HR["h"], .85)) for i in range(4)]
    L.append(h); return L
def s18():
    L = [nachtl(1.1, 49)]; L.append(licht(760, 330, 560, (255, 214, 150), .75)); w = E(.7, mitte=(740, 360), weg=lambda t: (0, 6 * math.sin(t * 1.6), .96 + .04 * weich(t / .5), 0, weich(t / .35))); [w.f(kreis(x, y, r), (250, 220, 176)) for x, y, r in ((740, 340, 230), (560, 380, 130), (920, 380, 130), (660, 210, 130), (850, 220, 130), (740, 500, 130), (500, 610, 38), (450, 680, 22))]; q = form(740, 370, .72); w.f(q([(-60, 170), (-210, 250), (-250, 330), (250, 330), (210, 250), (60, 170)]), (70, 104, 104)); hals(w, q, HR); w.f(q([(-80, 190), (0, 270), (80, 190), (100, 240), (0, 330), (-100, 240)]), PAPIER); mann(w, q, 1, "offen", "froh", 0, KUTTE, (74, 48, 40), HR, koerper=False); L.append(w)
    e = E(1.0, mitte=(380, 1100), weg=wipp(.006, 1.7)); dosto(e, form(350, 850, .92), 1, "zu", "froh"); L.append(e); return L
def s19():
    L = [zinn(1.15, 51)]; L.append(licht(980, 460, 900, (255, 210, 150), .7)); e = E(.8); [soldat(e, x, 1250, .86, (92, 20, 30), None, 1) for x in (420, 200)]; L.append(e); v = E(1.05, mitte=(300, 1200), weg=lambda t: (-60 * (1 - weich(t / .3)), 0, 1, 0, 1)); soldat(v, 130, 1420, 1.2, (20, 14, 24), (255, 150, 90), 1); L.append(v); return L
def s20():
    L = [blei(1.5, 53)]; L.append(licht(540, 440, 800, (240, 230, 240), .5)); e = E(1.0, mitte=(540, 1100), weg=wipp(.004, 1.4)); dosto(e, form(540, 640, 1.4), 1, "zu", "auf", bind=True); L.append(e)
    for i, (x, y, r, v) in enumerate(((210, 240, 38, 90), (880, 130, 32, 120), (700, 60, 46, 60), (330, 60, 30, 110))):
        s = E(1.2 + i * .02, mitte=(x, y), weg=lambda t, v=v, i=i: (24 * math.sin(t * 1.5 + i), v * t, 1, t * .5, 1)); [s.s([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], 8, (255, 250, 250), False) for a in (0, 1.047, 2.094)]; L.append(s)
    return L
def s21():
    L = [morgen(1.05, 55)]; L.append(licht(800, 500, 800, (255, 210, 170), .5)); b = E(.4, weg=lambda t: (-90 * t, 0, 1, 0, 1)); stadt(b, 880, (112, 96, 124), mal(GOLDG, .85), .5); L.append(b); v = E(.6); feld(v, 880); L.append(v)
    e = E(1.0, mitte=(480, 1100), weg=lambda t: (-140 + 90 * t, -26 * abs(math.sin(t * 7)), 1, .035 * math.sin(t * 7), 1)); f = form(330, 520, .86); K = (58, 84, 82)
    e.f(f([(-190, 100), (-250, 260), (-300, 560), (-330, 900), (180, 900), (150, 500), (120, 180), (60, 90)]), K); e.in_(f([(-190, 100), (-330, 900), (180, 900), (60, 90)]), f([(-190, 100), (-140, 500), (-120, 900), (-400, 900), (-400, 100)]), mal(K, .55)); [e.f(f(kreis(40, y, 13)), GOLDG) for y in (250, 340, 430)]; g = form(*f([(-40, -50)])[0], .66); mann(e, g, -1, "gross", "auf", 14, K, (60, 40, 38), HR, koerper=False)
    e.f(g([(-136, -84), (-124, -200), (0, -270), (124, -200), (150, -84), (0, -110)]), TINTE); e.f(g([(-12, -250), (12, -250), (3, -370), (-3, -370)]), GOLDG, False); e.s(g([(-136, -92), (0, -118), (150, -92)]), 15, GOLDG, True, False)
    e.f([(350, 1290), (840, 1290), (930, 2000), (240, 2000)], mal((92, 56, 48), .6), False); pferd(e, form(680, 780, 1.0), (92, 56, 48), (34, 24, 32)); arm(e, [f([(40, 190)])[0], (560, 520), (640, 380)], 84, mal(K, 1.15)); q = form(700, 290, .9, dreh=.12); blatt(e, q, 120, 160); boegen(e, 620, 190, 150, 38, 5, TINTE, 3, 5); e.f(q(kreis(60, 110, 32)), ZINN); e.f(kreis(640, 380, 40), HR["h"]); L.append(e); return L
def s22():
    L = [warm(.95, 57)]; L.append(licht(540, 520, 800, (255, 224, 160), .6)); e = E(1.0, mitte=(540, 620), weg=lambda t: (0, 60 * (1 - weich(t / .4)), 1, .015 * math.sin(t * 2), 1)); f = form(540, 640); blatt(e, f, 340, 440)
    a = form(540, 380, .8)      # Doppeladler
    for v in (-1, 1): e.f(a([(0, -40), (v * 40, -70), (v * 40, -120), (v * 70, -140), (v * 112, -112), (v * 74, -104), (v * 72, -50), (v * 100, -20), (v * 200, -120), (v * 230, 0), (v * 170, 60), (v * 190, 90), (v * 110, 90), (v * 40, 130), (0, 170)]), TINTE); e.f(a([(v * 40, -146), (v * 48, -176), (v * 60, -158), (v * 72, -180), (v * 82, -150)]), GOLDG, False)
    e.f(a([(-34, -20), (34, -20), (30, 50), (0, 76), (-30, 50)]), ZINN); ft(e, f, 0, 12, "Begnadigt", 124, ZINN2); boegen(e, 290, 770, 480, 62, 3, (62, 54, 74), 4, 7); e.f(kreis(700, 1000, 76), ZINN2); e.f(kreis(700, 1000, 64), ZINN); L.append(e); return L
def s23():
    L = [morgen(1.25, 59)]; L.append(licht(540, 420, 820, (255, 230, 200), .65)); drei(L, 700, ("offen", "lach"), ("zu", "froh")); e = E(1.05, mitte=(540, 1100), weg=wipp(.006, 2.4)); dosto(e, form(540, 560, 1.12), 1, "gross", "auf"); L.append(e); b = E(1.15, mitte=(540, 540), weg=lambda t: (90 * weich((t - .3) / 1.4), 620 * weich((t - .3) / 1.5), 1, .9 * weich((t - .3) / 1.4), 1 - weich((t - 1.4) / .5))); binde(b, form(540, 560, 1.12)); L.append(b); return L
def s24():
    L = [zinn(.7, 61)]; L.append(licht(540, 560, 800, (255, 214, 160), .75)); b = E(.5); kasten(b, 130, 330, 950, 960, (168, 142, 170)); feld(b, 860); L.append(b); m = E(.8); [verurteilt(m, x, 990, .56) for x in (390, 540, 690)]; [soldat(m, x, 1000, .5, RISS) for x in (230, 850)]; L.append(m); s = E(.9); kasten(s, -60, 1000, 1140, 2000, (92, 52, 42)); [kasten(s, x, 1000, x + 6, 2000, (56, 30, 30)) for x in range(0, 1080, 120)]; L.append(s)
    for v in (-1, 1):
        c = E(1.05 + .01 * v, mitte=(540, 0), weg=lambda t, v=v: (v * 330 * weich((t - .25) / 1.4), 0, 1, 0, 1)); X_ = lambda x: 540 + v * x; p = c.f([(X_(0), -40), (X_(1000), -40), (X_(1000), 1090), (X_(0), 1090)], ZINN, False); [c.f([(X_(x), -40), (X_(x + 44), -40), (X_(x + 60), 1090), (X_(x + 6), 1090)], ZINN2, False) for x in range(20, 980, 96)]; c.s([(X_(5), -40), (X_(5), 1090)], 16, GOLDG, False, False); L.append(c)
    t_ = E(1.15); [t_.f([(x - 100, -40), (x + 100, -40), (x + 96, 130), (x, 200), (x - 96, 130)], mal(ZINN, .85)) for x in range(0, 1200, 180)]; [t_.s([(x - 96, 130), (x, 200), (x + 96, 130)], 14, GOLDG) for x in range(0, 1200, 180)]; L.append(t_); return L
def s25():
    L = [blei(.9, 63)]; L.append(licht(540, 420, 760, (255, 190, 150), .5)); e = E(1.0, mitte=(540, 1100), weg=wipp(.005, 1.7)); zar(e, form(540, 540, 1.2), 1, "eng", "ernst"); L.append(e); return L
def s26():
    L = [zinn(.8, 65)]; L.append(licht(540, 700, 760, (255, 200, 150), .7)); w = lambda t: (26 * math.sin(t * 1.8), 0, 1, .025 * math.sin(t * 1.8), 1)
    m = E(.95, mitte=(540, 260), weg=w); [m.s([(x + dx * .5, 400), (x + dx, y)], 5, (250, 226, 200), False, False) for x in (250, 540, 830) for dx, y in ((-60, 720), (0, 600), (60, 720))]; [verurteilt_(m, x, 1110, .56) for x in (250, 540, 830)]; L.append(m)
    e = E(1.05, mitte=(540, 260), weg=w); e.f([(120, 366), (960, 366), (960, 410), (120, 410)], (112, 66, 48), False); [e.f([(x - 20, 330), (x + 20, 330), (x + 20, 450), (x - 20, 450)], (84, 48, 38), False) for x in (250, 540, 830)]; arm(e, [(1140, -60), (900, 110), (700, 270)], 170, (36, 62, 60)); e.s([(790, 196), (720, 254)], 184, GOLDG, False, False); e.s([(776, 208), (730, 246)], 184, (240, 234, 224), False, False); e.f([(700, 200), (560, 230), (470, 300), (480, 400), (640, 420), (760, 340)], (240, 234, 224)); [finger(e, [(500 + i * 62, 300), (490 + i * 62, 420)], 54, (240, 234, 224)) for i in range(4)]; L.append(e); return L
def verurteilt_(e, x, y, s):      # ohne Pfahl
    f = form(x, y, s); [e.f(f([(v * 12, -80), (v * 66, -80), (v * 78, 0), (v * 14, 0)]), TINTE, False) for v in (-1, 1)]; [e.s(f([(v * 110, -640), (v * 170, -520), (v * 120, -690 + 240)]), 56 * s, mal(HEMD, .85 if v < 0 else .6), True, False) for v in (-1, 1)]; p = e.f(f([(-60, -690), (-130, -640), (-136, -420), (-170, -60), (170, -60), (136, -420), (130, -640), (60, -690)]), HEMD); e.in_(p, f([(30, -700), (50, -400), (40, -40), (260, -40), (260, -700)]), (156, 144, 160)); k = form(x, y - 772 * s, s * .56); kopf(e, k, HR, 1, "gross", "auf"); e.f(k([(-122, -30), (-136, -120), (-80, -196), (0, -212), (80, -196), (136, -120), (122, -30), (90, -96), (0, -124), (-90, -96)]), (62, 42, 40))
def zelle(h=.8, s=67, x=800):
    L = [blei(h, s)]; m = E(.2); mauer(m, (78, 74, 98)); L.append(m); gitter(L, x, 330, 110, 140, (150, 150, 200)); return L
def s27():
    L = zelle(); L.append(licht(250, 820, 760, (255, 190, 110), .75)); e = E(1.0, mitte=(560, 1100), weg=wipp(.008, 2.2)); dosto(e, form(520, 600, .96), 1, "offen", "froh", -8, "haft"); L.append(e); t_ = E(1.08); kasten(t_, -60, 1010, 1140, 2000, (84, 52, 44)); kasten(t_, -60, 1010, 1140, 1036, (150, 96, 64)); t_.f([(360, 1000), (780, 1000), (840, 1060), (320, 1060)], PAPIER, False); L.append(t_); kerze_(L, 200, 800, 210); return L
def s28():
    L = [warm(.85, 69)]; L.append(licht(300, 460, 820, (255, 214, 140), .6)); e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, 1, -.03, 1)); brief(e, form(500, 660), 390, 480, 7, "Bruder!"); L.append(e); h = E(1.1, mitte=(600, 900), weg=lambda t: (-250 + 330 * ((t * .7) % 1), 60 * math.floor(t * .7) + 7 * math.sin(t * 16), 1, 0, 1)); schreibhand(h, 560, 700, (128, 118, 116)); L.append(h); return L
def s29():
    L = [nachtl(1.1, 71)]; L.append(licht(540, 500, 820, (255, 204, 140), .6)); e = E(1.0, weg=lambda t: (0, -240 * t, 1, 0, 1)); e.f([(270, 130), (810, 100), (790, 700), (830, 1300), (790, 2000), (270, 2000), (300, 1300), (250, 700)], PAPIER); e.f([(700, 130), (810, 100), (790, 700), (830, 1300), (790, 2000), (690, 2000), (730, 1300), (680, 700)], mal(PAPIER, .82)); boegen(e, 330, 240, 420, 62, 27, (62, 54, 74), 5, 7); L.append(e); o = E(1.1); o.f(kreis(270, 330, 40, 60), HE["h"]); [finger(o, [(120, 300 + i * 50), (290, 300 + i * 44)], 48, HE["h"]) for i in range(3)]; o.s([(-60, 380), (120, 340)], 150, (128, 118, 116), False, False); L.append(o); return L
def s30():
    L = [grund((86, 90, 122), (34, 26, 44), 73, .4)]; L.append(licht(540, 420, 700, (255, 120, 90), .7)); a = E(1.0, mitte=(200, 1000), weg=lambda t: (-20 + 8 * t, 0, 1, .02, 1)); dosto(a, form(270, 440, .98), -1, "gross", "ernst", 16); L.append(a); b = E(1.02, mitte=(880, 1000), weg=lambda t: (30 - 10 * t, 0, 1, -.03, 1)); f = form(820, 430, 1.0); b.f(f([(-190, 60), (-216, -120), (-130, -290), (20, -330), (170, -270), (250, -80), (290, 300), (420, 700), (500, 1400), (-340, 1400), (-250, 600), (-120, 300)]), (24, 20, 32)); schaedel(b, form(806, 440, .86), 1, .2, False, (255, 90, 50), (236, 226, 208)); L.append(b); return L
def s31():
    L = [blei(1.4, 75)]; L.append(licht(420, 420, 760, (255, 214, 180), .6)); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 1.8)); dosto(e, form(540, 570, 1.2), 1, "zu", "froh", 0, "haft"); L.append(e); return L
def s32():
    L = [warm(1.25, 77)]; L.append(licht(540, 460, 860, (255, 236, 170), .8)); s = E(.4, mitte=(540, 520), weg=lambda t: (0, 0, 1, .2 * t, 1)); [s.f([(540, 520), (540 + 1300 * math.cos(a), 520 + 1300 * math.sin(a)), (540 + 1300 * math.cos(a + .2), 520 + 1300 * math.sin(a + .2))], (255, 206, 124), False) for a in np.arange(0, 6.28, .4488)]; L.append(s); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -16 * abs(math.sin(t * 5)), 1, .02 * math.sin(t * 5), 1)); c = (128, 118, 116)
    for v in (-1, 1): arm(e, [(540 + v * 230, 940), (540 + v * 400, 700), (540 + v * 380, 420)], 120, c); e.f(kreis(540 + v * 378, 350, 58, 62), HE["h"]); [finger(e, [(540 + v * (340 + i * 26), 330), (540 + v * (322 + i * 38), 236)], 28, HE["h"]) for i in range(4)]
    dosto(e, form(540, 600, 1.02), 1, "offen", "lach", 0, "haft"); L.append(e); return L
def s33():
    L = [nachtl(1.0, 79)]; L.append(licht(540, 560, 800, (255, 206, 140), .6)); e = E(1.0); brief(e, form(540, 640), 390, 500, 13); L.append(e); g = E(1.05, True).schein(540, 700, 380, (255, 196, 80), .55, .35); L.append(g); m = E(1.05, mitte=(200, 700), weg=lambda t: (0, 0, 1, 0, weich((t - .3) / .4))); m.s([(200, 736), (540, 746), (880, 734)], 16, ZINN, True, False); L.append(m); return L
def s34():
    L = [grund((70, 142, 156), (30, 62, 86), 81, .3)]; L.append(licht(540, 500, 800, (255, 230, 190), .5)); e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, 1, -.04, 1)); f = form(540, 620); e.f(f([(-330, -430), (330, -430), (330, 430), (-330, 430)]), TINTE, False); e.f(f([(-316, -416), (316, -416), (316, 416), (-316, 416)]), (252, 250, 240), False); [e.s(f([(-290, y), (290, y)]), 4, (170, 200, 214), False, False) for y in range(-300, 400, 76)]; [(e.f(f(kreis(x, -420, 13)), TINTE), e.s(f([(x, -460), (x, -414)]), 12, (150, 156, 170), False, False)) for x in range(-280, 300, 80)]
    ft(e, f, 0, -180, "Das Leben ist", 98, (40, 60, 130), 0, FK); ft(e, f, 0, -46, "ein Geschenk", 98, (40, 60, 130), 0, FK); p = f([(150, 60), (190, 30), (220, 66), (150, 140), (80, 66), (110, 30)]); e.f(p, ZINN); L.append(e)
    h = E(1.1, mitte=(760, 900), weg=lambda t: (30 * math.sin(t * 5), 8 * math.sin(t * 11), 1, 0, 1)); arm(h, [(1140, 1240), (960, 1010), (860, 880)], 150, (228, 172, 60)); h.s([(700, 660), (900, 960)], 34, TINTE, False, False); h.s([(704, 666), (896, 954)], 24, (60, 100, 190), False, False); h.f([(690, 640), (716, 670), (696, 682)], TINTE, False); h.f([(760, 800), (850, 760), (930, 830), (920, 930), (830, 940)], HR["h"]); [finger(h, [(850, 790 + i * 40), (764, 770 + i * 34)], 40, HR["h"]) for i in range(3)]; L.append(h); return L
def s35():
    L = [grund((255, 190, 130), (240, 116, 96), 83, .24)]; L.append(licht(540, 560, 900, (255, 236, 180), .8)); s = E(.3, mitte=(540, 620), weg=lambda t: (0, 60 - 40 * t, 1, 0, 1)); sonne(s, 540, 560, 200, (255, 240, 200)); L.append(s); b = E(.5); stadt(b, 860, (142, 78, 98), (255, 222, 140), .62); feld(b, 860, (252, 212, 190)); L.append(b)
    e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 0, 1, 0, 1)); f = form(540, 1010, .62); [(e.s(f([(v * 90, -620), (v * 260, -700), (v * 370, -930)]), 74 * f.s, (70, 40, 58), True, False), e.f(f(kreis(v * 378, -968, 48, 54)), (70, 40, 58)), [e.s(f([(v * 378 + i * 22, -980), (v * 378 + i * 36, -1060 + abs(i) * 10)]), 22 * f.s, (70, 40, 58), False, False) for i in (-1, 0, 1)]) for v in (-1, 1)]; e.f(f([(-60, -690), (-130, -640), (-116, -420), (-170, 200), (170, 200), (116, -420), (130, -640), (60, -690)]), (70, 40, 58)); e.f(f(kreis(0, -770, 70, 84)), (70, 40, 58)); e.s(f([(-66, -790), (-40, -846), (10, -856)]), 10, (255, 236, 190)); L.append(e); return L
def s36():
    L = zelle(1.3, 85, 540); g = E(.45, True).schein(540, 330, 520, (255, 214, 150), .7); L.append(g); 
    w = E(1.0, mitte=(420, 470), weg=lambda t: (-120 + 190 * t, 170 - 130 * t - 16 * math.sin(t * 9), .9, -.1, 1)); f = form(420, 470, 1.0); w.f(f([(-170, 40), (-240, 16), (-236, 64), (-110, 76), (0, 90), (100, 50), (150, 10), (196, 6), (150, -16), (110, -40), (60, -30), (-60, 0)]), HEMD); w.f(f(kreis(120, -8, 8)), TINTE); w.f(f([(150, -14), (200, 6), (150, 10)]), GOLDG, False); L.append(w)
    for v, a in ((1, 0), (-1, .35)): z_ = E(1.02 + .01 * v, mitte=(420, 480), weg=lambda t, a=a: (-120 + 190 * t, 170 - 130 * t - 16 * math.sin(t * 9), .9, -.1 + a + .55 * math.sin(t * 18), 1)); z_.f(f([(-60, 20), (-150, -130), (-140, -260), (-60, -200), (0, -130), (50, -10)]), HEMD if v > 0 else mal(HEMD, .72)); [z_.s(f([(-40 + i * 20, 0), (-110 + i * 30, -170 + i * 14)]), 7, (170, 158, 176)) for i in range(4)]; L.append(z_)
    return L
def s37():
    L = [nachtl(1.0, 87)]; L.append(licht(540, 480, 800, (190, 160, 255), .5)); r = np.random.default_rng(3); s = E(.3); [stern(s, r.uniform(20, 1060), r.uniform(40, 1000), r.uniform(8, 26)) for _ in range(46)]; L.append(s); e = E(1.0); uhr(e, 540, 480, 280, False); e.f(kreis(540, 480, 263, n=40), (36, 32, 70)); [stern(e, 540 + q * math.cos(a), 480 + q * math.sin(a), g) for q, a, g in zip(r.uniform(30, 220, 26), r.uniform(0, 6.28, 26), r.uniform(7, 22, 26))]
    [e.s([(540 + 263 * k * math.sin(i * math.pi / 6), 480 - 263 * k * math.cos(i * math.pi / 6)) for k in (.82, .95)], 12, GOLDG, False, False) for i in range(12)]; L.append(e); m = E(1.05, mitte=(540, 480), weg=lambda t: (0, 0, 1, t * .5, 1)); m.f([(528, 520), (533, 262), (547, 262), (552, 520)], PAPIER, False); m.f(kreis(540, 480, 20), ZINN); L.append(m); return L
def s38():
    L = [blei(1.0, 89)]; L.append(licht(540, 460, 760, (255, 190, 170), .4)); b = E(.5); feld(b, 860); L.append(b); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, -40 * max(0, math.sin(t * 4)), 1, 0, 1)); G_ = (112, 114, 132); K = (66, 56, 66)
    for x, d in ((350, 1), (720, .7)): p = e.f([(x - 92, 60), (x + 92, 60), (x + 76, 800), (x - 76, 800)], mal(K, d), False); e.in_(p, [(x + 30, 0), (x + 200, 0), (x + 200, 900), (x + 20, 900)], mal(K, .5), False); q = e.f([(x - 80, 780), (x + 78, 780), (x + 92, 890), (x + 190, 930), (x + 200, 984), (x - 86, 984)], mal((104, 68, 50), d + .1), False); e.in_(q, [(x - 100, 940), (x + 300, 940), (x + 300, 1000), (x - 100, 1000)], TINTE, False); e.s([(x - 96, 730), (x, 748), (x + 96, 730)], 58, TINTE, True, False); e.s([(x - 94, 726), (x, 744), (x + 94, 726)], 42, G_, True, False); e.f(kreis(x, 742, 13), TINTE)
    L.append(e); k = E(1.05, mitte=(540, 800)); p = kurve([(430, 760), (480, 880), (540, 910), (590, 880), (632, 760)], False); q = [p[int(i * (len(p) - 1) / 8)] for i in range(9)]; [k.s([(x + (30 if i % 2 else 20) * math.cos(a), y + (20 if i % 2 else 28) * math.sin(a)) for a in np.linspace(0, 6.28, 14)], 13, (190, 192, 204) if i % 2 else G_, True, False) for i, (x, y) in enumerate(q)]; L.append(k); return L
def s39():
    L = [nachtl(1.1, 91)]; L.append(licht(780, 300, 560, (220, 210, 255), .5)); b = E(.2); b.f(kreis(780, 300, 92, n=40), (244, 234, 226)); L.append(b); v = E(.5); feld(v, 860, (176, 166, 206), 3); [birke(v, x, 880, h, 24) for x, h in ((90, 620), (230, 520), (930, 600), (1030, 500), (480, 420))]; L.append(v); e = E(1.0, weg=lambda t: (-170 + 80 * t, 5 * math.sin(t * 8), 1, 0, 1)); schlittenzug(e, 470, 1060, 1.0); L.append(e); n = E(1.1); feld(n, 1050, (206, 192, 222), 9); L.append(n); w = E(1.15); birke(w, 40, 1300, 1300, 60); L.append(w); return L
def s40():
    L = [blei(1.2, 93)]; L.append(licht(540, 420, 760, (255, 200, 170), .5)); b = E(.5); [soldat(b, x, 1160, .62, (52, 54, 76)) for x in (60, 230, 850, 1020)]; L.append(b); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -9 * abs(math.sin(t * 5)), 1, 0, 1)); dosto(e, form(540, 560, 1.08), 1, "offen", "ernst", 0, "soldat"); L.append(e); return L
def s41():
    L = [grund((160, 176, 196), (250, 206, 170), 95, .26)]; L.append(licht(540, 600, 800, (255, 220, 180), .5)); b = E(.4); stadt(b, 860, (104, 104, 134), GOLDG, .82); feld(b, 860); L.append(b); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, .94 + .02 * t, 0, 1)); dosto(e, form(530, 660, .98), 1, "offen", "ernst", 0, "rock", True); L.append(e); return L
def s42():
    L = [warm(1.0, 97)]; L.append(licht(540, 600, 840, (255, 224, 150), .6)); b = E(.5); kasten(b, -60, 1060, 1140, 2000, (84, 50, 44)); L.append(b)
    for i, (t_, c, d, y) in enumerate((("Die Brüder Karamasow", (120, 44, 48), .012, 980), ("Die Dämonen", (52, 54, 84), -.02, 830), ("Der Idiot", (44, 98, 82), .015, 680), ("Schuld und Sühne", (140, 60, 38), -.012, 530))): e = E(1.0 + .01 * i, weg=lambda t, i=i: (0, -900 * (1 - weich((t - .15 - i * .42) / .3)), 1, 0, 1)); ruecken(e, 540 + (-14, 18, -10, 8)[i], y, 390, 72, c, t_, d, 76); L.append(e)
    return L
def s43():
    L = [grund((250, 206, 130), (214, 118, 90), 99, .28)]; L.append(licht(540, 440, 860, (255, 236, 170), .7)); e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 2)); f = form(540, 560, 1.1); dosto(e, f, 1, "zu", "ernst", 0, "rock", True)
    for v in (-1, 1): [e.f(form(*f([(v * 150 * math.sin(a), -96 - 150 * math.cos(a))])[0], 1.1, v < 0, a * 1.0 + .5)([(-12, 0), (-24, -44), (0, -84), (24, -44), (12, 0)]), (96, 138, 74) if i % 2 else (132, 170, 90)) for i, a in enumerate(np.linspace(.25, 1.55, 7))]
    L.append(e); return L
def s44():
    L = [filz(.9, 101)]; L.append(licht(540, 460, 760, (255, 214, 130), .5)); roulette(L, 540, 480, 400, .9, .5); e = E(1.05, mitte=(540, 1100), weg=wipp(.008, 2.4)); dosto(e, form(540, 640, 1.0), 1, "gross", "ernst", 0, "rock", True); L.append(e); return L
def s45():
    L = [filz(.75, 103)]; L.append(licht(540, 520, 760, (255, 214, 130), .55)); muenzfall(L, 330, 750, 5, 3, 800); h = E(1.0, mitte=(540, 900), weg=wipp(.012, 3))
    for v in (-1, 1): h.s([(540 + v * 480, 1330), (540 + v * 330, 1100), (540 + v * 210, 900)], 170, (52, 46, 58), True, False); h.s([(540 + v * 290, 1016), (540 + v * 256, 966)], 176, FELLW, False, False); p = h.f([(540 + v * x, y) for x, y in ((250, 990), (120, 940), (70, 780), (110, 690), (210, 700), (300, 820), (320, 930))], HE["h"] if v < 0 else HE["s"]); [finger(h, [(540 + v * (130 + i * 48), 760), (540 + v * (86 + i * 58), 600 + i * 12)], 46, HE["h"] if v < 0 else mal(HE["h"], .84)) for i in range(4)]
    L.append(h); return L
def s46():
    L = [filz(1.1, 105)]; L.append(licht(540, 620, 860, (255, 224, 150), .5)); roulette(L, 540, 640, 380, 2.0); return L
def s47():
    L = [warm(.7, 107)]; L.append(licht(420, 500, 800, (255, 200, 120), .5)); e = E(1.0); f = form(500, 620, dreh=-.03); brief(e, f, 390, 480, 7, "Vertrag"); L.append(e); s = E(1.06, mitte=(480, 980), weg=lambda t: (0, 0, 1, 0, weich((t - .5) / .6))); s.text((470, 1000), "Dostojewski", FK(104), ZINN2, dreh=3); L.append(s)
    h = E(1.1, mitte=(600, 900), weg=lambda t: (-310 + 460 * weich((t - .3) / 1.0), 8 * math.sin(t * 20), 1, 0, 1)); schreibhand(h, 600, 1000, (52, 46, 58)); L.append(h); return L
def s48():
    L = [zinn(.95, 109)]; L.append(licht(540, 560, 800, (255, 200, 150), .55)); e = E(1.0, mitte=(540, 300), weg=wipp(.012, 2.4)); f = form(540, 640); e.f(f([(-320, -350), (340, -350), (340, 370), (-320, 370)]), ZINN2, False); e.f(f([(-330, -360), (330, -360), (330, 360), (-330, 360)]), PAPIER, False); e.f(f([(-330, -360), (330, -360), (330, -210), (-330, -210)]), TINTE, False); ft(e, f, 0, -288, "NOCH", 100, PAPIER); ft(e, f, 0, 30, "26", 390, ZINN); ft(e, f, 0, 278, "TAGE", 100, TINTE); [e.s(f([(x, -400), (x, -330)]), 20, (170, 172, 184), False, False) for x in (-180, 180)]; L.append(e); return L
def s49():
    L = [blei(.9, 111)]; L.append(licht(540, 480, 800, (255, 210, 170), .55)); e = E(1.0); 
    for i in range(22): y = 1090 - i * 15; d = (i * 7 % 5 - 2) * 5; e.f([(230 + d, y), (850 + d, y), (850 + d, y - 13), (230 + d, y - 13)], PAPIER if i % 2 else (206, 192, 178), False)
    f = form(540, 560, .96); L.append(e); o = E(1.02, mitte=(540, 700), weg=wipp(.008, 2)); blatt(o, form(540, 500, 1, dreh=.02), 270, 350); ft(o, form(540, 500, dreh=.02), 0, -240, "Roman", 104, TINTE); ft(o, form(540, 500, dreh=.02), 0, 40, "?", 330, ZINN); L.append(o); return L
def s50():
    L = [grund((96, 60, 70), (34, 22, 36), 113, .4)]; L.append(licht(540, 640, 760, (255, 190, 110), .55)); b = E(.9); buch(b, form(420, 760, 1, dreh=-.05), 150, 220, (120, 44, 48)); buch(b, form(680, 780, 1, dreh=.07), 150, 215, (44, 98, 82)); L.append(b); g = E(1.05, mitte=(540, 200), weg=lambda t: (0, -260 * (1 - weich((t - .1) / .5)), 1, 0, 1)); C = (52, 46, 60)
    arm(g, [(560, -160), (560, 120), (550, 360)], 230, C); g.s([(552, 330), (550, 372)], 250, FELLW, False, False); g.f([(430, 390), (670, 390), (790, 520), (740, 660), (360, 660), (300, 520)], HR["h"]); [finger(g, [(330 + i * 140, 560), (270 + i * 180, 720), (300 + i * 160, 880)], 74, HR["h"] if i < 2 else HR["s"]) for i in range(4)]; g.f(kreis(462, 660, 30), GOLDG); g.f(kreis(462, 650, 18), ZINN); L.append(g); return L
def s51():
    L = [nachtl(1.2, 115)]; L.append(licht(540, 600, 800, (255, 204, 130), .6)); K = (112, 66, 46); g = E(.95); g.f([(290, 200), (790, 200), (770, 470), (570, 640), (770, 810), (790, 1090), (290, 1090), (310, 810), (510, 640), (310, 470)], (120, 128, 160), False); g.f([(330, 380), (750, 380), (740, 460), (552, 620), (528, 620), (340, 460)], (236, 186, 110), False); g.s([(540, 610), (540, 760)], 14, (236, 186, 110), False, False); L.append(g)
    f = E(1.0, mitte=(540, 1000), weg=wipp(.01, 3)); dosto(f, form(540, 850, .56), 1, "gross", "auf", 0, "rock", True); f.d.rectangle((0, 2200, W * 2, H * 2), fill=(0, 0, 0, 0)); L.append(f); s = E(1.02, weg=lambda t: (0, 40 - 34 * t, 1, 0, 1)); s.f([(300, 1130), (420, 1060), (540, 1020), (660, 1060), (780, 1130)], (236, 186, 110)); L.append(s); r = E(1.05); [(kasten(r, 220, y, 860, y + 60, K), kasten(r, 220, y + 40, 860, y + 60, mal(K, .5))) for y in (150, 1080)]; [kasten(r, x, 200, x + 30, 1090, mal(K, .85)) for x in (236, 814)]; [r.s([(330, 250), (322, 400), (380, 500)], 14, (232, 236, 250))]; L.append(r); return L
def s52():
    L = [filz(.8, 117)]; L.append(licht(540, 560, 800, (255, 214, 150), .6)); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 0, .94 + .06 * weich(t / .3), -.03, 1)); buch(e, form(540, 640), 300, 400, ZINN2); ft(e, form(540, 640), 20, -80, "Teil", 150, PAPIER); ft(e, form(540, 640), 20, 130, "2", 300, GOLDG); L.append(e); return L
def s53():
    L = [grund((58, 54, 82), (32, 26, 44), 119, .35)]; b = E(.4); kasten(b, 330, 400, 750, 1130, (92, 54, 44)); kasten(b, 366, 436, 714, 1130, (255, 214, 140)); L.append(b); L.append(licht(540, 700, 720, (255, 204, 130), .75)); L.append(E(.6, True).strahl([(380, 1000), (700, 1000), (960, 1500), (120, 1500)], (255, 200, 120), .5))
    e = E(1.0, mitte=(540, 1130), weg=lambda t: (0, 0, .96 + .012 * t, 0, 1)); f = form(540, 1130, .74); K = (46, 30, 46); e.f(f([(-60, -640), (-96, -600), (-70, -430), (-220, -20), (-226, 0), (226, 0), (220, -20), (70, -430), (96, -600), (60, -640)]), K); e.f(f(kreis(0, -730, 62, 76)), K); e.f(f(kreis(-8, -806, 46, 40)), K); e.s(f([(80, -590), (130, -470), (40, -400)]), 46 * f.s, K, True, False); e.s(f([(-80, -590), (-130, -470), (-20, -400)]), 46 * f.s, K, True, False); e.f(f([(-70, -460), (90, -460), (90, -330), (-70, -330)]), ZINN, False); e.s(f([(-90, -600), (-66, -440), (-210, -40)]), 9, (255, 226, 170)); L.append(e); return L


PLAN = [("s01", None, "schnee", ""), ("s02", "Fjodor Dostojewski ist als", "schnee", "hart"), ("s03", "Es ist ein eiskalter", "schnee", "tinte"), ("s04", "im Jahr", "schnee", "hart"), ("s05", "Vor ihm stehen", "schnee", "hart"), ("s06", "Dostojewski gehört", "schnee", "hart"), ("s07", "Er rechnet sich", "", "schlag"),
        ("s08", "Er ist achtundzwanzig", "staub", "blende"), ("s09", "seinen Durchbruch", "gold", "hart"), ("s10", "Sein Verbrechen", "staub", "tinte"), ("s11", "Er hat sich", "", "hart"), ("s12", "über verbotene", "staub", "hart"), ("s13", "dabei einen Brief", "", "hart"), ("s14", "der den Zaren", "glut", "hart"), ("s15", "Dafür saß", "staub", "tinte"), ("s16", "Und dafür soll", "schnee", "hart"),
        ("s17", "Er umarmt", "schnee", "hart"), ("s18", "denkt an seinen", "", "blende"), ("s19", "Die Soldaten legen", "glut", "schlag"), ("s20", "Aber es fällt", "", "hart"), ("s21", "Stattdessen kommt", "schnee", "tinte"), ("s22", "mit einem Schreiben", "", "hart"), ("s23", "Die Gefangenen sind", "gold", "hart"), ("s24", "Und nach und nach", "", "tinte"), ("s25", "Der Zar wollte", "staub", "hart"), ("s26", "Er wollte dass", "", "schlag"),
        ("s27", "Noch am selben", "", "blende"), ("s28", "schreibt seinem", "staub", "hart"), ("s29", "Es wird ein", "staub", "hart"), ("s30", "Heute habe ich", "nebel", "tinte"), ("s31", "Wütend ist er", "", "hart"), ("s32", "Er ist fast", "gold", "hart"), ("s33", "Ein paar Zeilen", "staub", "hart"), ("s34", "den bis heute", "", "hart"), ("s35", "Das Leben ist ein", "gold", "tinte"), ("s36", "das Leben ist Glück", "gold", "hart"), ("s37", "jede Minute", "gold", "hart"),
        ("s38", "Frei ist er", "schnee", "schlag"), ("s39", "Er muss für", "schnee", "hart"), ("s40", "und danach noch", "schnee", "hart"), ("s41", "Erst zehn Jahre", "schnee", "tinte"), ("s42", "Dort schreibt er", "gold", "hart"), ("s43", "Man könnte also", "gold", "hart"), ("s44", "Aber Dostojewski", "", "schlag"), ("s45", "das ihn fast", "", "hart"), ("s46", "Er kann nicht", "", "hart"),
        ("s47", "Und eines Tages", "staub", "tinte"), ("s48", "bei dem er in", "", "hart"), ("s49", "einen ganzen", "staub", "hart"), ("s50", "Schafft er das", "staub", "hart"), ("s51", "Wie er da", "gold", "hart"), ("s52", "erzähle ich", "gold", "hart"), ("s53", "Folge uns", "schnee", "blende")]
ZITATE = [("Heute habe ich", "gesehen", "Fjodor Dostojewski an seinen Bruder", "Sankt Petersburg, 22. Dezember 1849"), ("Das Leben ist ein", "sein", "Fjodor Dostojewski an seinen Bruder", "Sankt Petersburg, 22. Dezember 1849")]
TITEL = ("s02", [("DOSTOJEWSKI", 206, "GARABD.TTF", 104, 6, False), ("TEIL 1", 304, "GARABD.TTF", 54, 9, True)]); SCHLUSS = [("Fortsetzung folgt", 196, "GARAIT.TTF", 92, 0, False), ("TEIL 2", 296, "GARABD.TTF", 56, 9, True)]
ZEITEN = {}; STOESSE = [("kein Schuss", 0, 0)]; ERSETZEN = {"achtzehnhundertneunundvierzig": "1849"}; STICH = (1.0, .98, 1.02)
