"""Dostojewski Teil 2, sechsundzwanzig Tage für einen Roman: Smaragdgrün, Lampengold und Flieder. Eigene Figuren: Anna Snitkina, Verleger Stellowski, Maler mit Barett, Mensch am Laptop; Schraubstock, Roulette-Augen, Kasino, Goldstapel mit Rechen, Vogelkäfig, Druckerpresse, Papiermeer, Kurzschrift, Pfänderkleid."""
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
ROCK = (66, 50, 66)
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
def stern(e, x, y, r, col=(255, 240, 196)): e.f([(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r), (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], col, False)
def sonne(e, x, y, r, c=(255, 226, 140)): e.f(kreis(x, y, r, n=40), c); e.f(kreis(x, y, r * .86, n=40), mal(c, 1.05))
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


def binde(e, f, col=HEMD):
    p = e.f(f([(-126, -62), (0, -46), (126, -62), (128, 14), (0, 32), (-128, 14)]), col); e.in_(p, f([(46, -90), (46, 60), (200, 60), (200, -90)]), mal(col, .64), False); [e.s(f([(-120, a), (0, a + 16), (120, a)]), 5 * f.s, mal(col, .55)) for a in (-38, -12)]


# ── Menschen dieser Folge ──
def dosto(e, f, seite=1, augen="offen", mund="ernst", blickx=0, tracht="rock", alt=True, bind=False, koerper=True, farbe=ROCK):
    """Hohe Stirn, dünnes aschblondes Haar, schütterer Bart. tracht: hemd (Totenhemd), rock, soldat, haft. alt: Vollbart, Geheimratsecken"""
    s = f.s; H_ = (112, 78, 58) if alt else HAAR
    if koerper:
        hals(e, f, HE)
        if tracht == "rock": rock(e, f, farbe, seite); e.f(f([(-60, 300), (0, 324), (60, 300), (66, 366), (0, 344), (-66, 366)]), ZINN2 if alt else TINTE)
        elif tracht == "soldat":
            gewand(e, f, (112, 104, 112), seite, ZINN); [e.f(f(kreis(0, y, 15)), GOLDG) for y in (400, 520, 640)]
            for v in (-1, 1): e.f(f([(v * 190, 236), (v * 330, 290), (v * 350, 340), (v * 200, 290)]), ZINN if v != seite else ZINN2, False)
        else:
            c = HEMD if tracht == "hemd" else (128, 118, 116); gewand(e, f, c, seite, mal(c, .84)); e.f(f([(-46, 196), (46, 196), (0, 330)]), HE["s"], False)
    kopf(e, f, HE, seite, augen, mund, blickx, .92)
    for v in (-1, 1): e.f(f([(v * 58, 56), (v * 92, 34), (v * 84, 92), (v * 62, 112)]), mal(HE["s"], 1.18 if v != seite else .5))      # eingefallene Wangen
    if alt:
        b = e.f(f([(-108, 30), (-84, 70), (-44, 84), (0, 78), (44, 84), (84, 70), (108, 30), (118, 130), (98, 240), (46, 330), (0, 352), (-46, 330), (-98, 240), (-118, 130)]), H_); e.in_(b, f([(seite * 34, 0), (seite * 30, 380), (seite * 300, 380), (seite * 300, 0)]), mal(H_, .55)); [e.s(f([(x, 120 + abs(x) * -.3), (x * 1.05, 230), (x * .6, 330 - abs(x) * .6)]), 6 * s, mal(H_, .5 if x * seite > 0 else 1.5)) for x in (-84, -56, -28, 28, 56, 84)]
        fr = 16 if mund in ('froh', 'lach') else 0; e.f(f([(-40 - fr, 116 - fr), (0, 108 + fr * .6), (40 + fr, 116 - fr), (20, 134 + fr * .3), (-20, 134 + fr * .3)]), HE["l"]); e.s(f([(-38 - fr, 122 - fr), (0, 119 + fr * .5), (38 + fr, 122 - fr)]), 6 * s, SCHWARZ)
        [e.s(f([(0, 88), (v * 34, 92), (v * 70, 118)]), 26 * s, H_ if v != seite else mal(H_, .7)) for v in (-1, 1)]
    else:
        r = np.random.default_rng(6)
        for i in range(74):      # Bartstoppeln der Haft
            a = r.uniform(-1.25, 1.25); q = r.uniform(.84, .98); x, y = 112 * q * math.sin(a), 20 + 176 * q * math.cos(a) * (1 if abs(a) < .9 else 1.1)
            if y > 60 and not (abs(x) < 52 and 88 < y < 150): e.s(f([(x, y), (x * 1.03, y + 15)]), 5 * s, H_ if x * seite < 30 else mal(H_, .5))
    for v in (-1, 1):      # Haar: hohe Stirn, seitlich voll
        c = H_ if v != seite else mal(H_, .55); e.f(f([(v * 96, -128), (v * 134, -110), (v * 144, -40), (v * 132, 22), (v * 106, 10), (v * 104, -60)]), c); [e.s(f([(v * (106 + i * 11), -112 + i * 8), (v * (116 + i * 8), -10)]), 5 * s, mal(c, 1.5)) for i in range(3)]
    p = e.f(f([(-134, -84), (-128, -160), (-70, -214), (10, -226), (90, -204), (134, -150), (134, -84), (104, -134), (70, -138 if alt else -132), (-40, -148 if alt else -158), (-84, -146)]), H_); e.in_(p, f([(seite * 44, -300), (seite * 44, 0), (seite * 200, 0), (seite * 200, -300)]), mal(H_, .55), False); [e.s(f([(-70 + i * 22, -154 - i * 3), (-30 + i * 26, -196), (30 + i * 22, -190 + i * 5)]), 5 * s, mal(H_, 1.55)) for i in range(5)]
    if tracht == "soldat": m = e.f(f([(-140, -118), (-150, -196), (-90, -244), (0, -256), (90, -244), (150, -196), (140, -118), (0, -136)]), (84, 78, 92)); e.in_(m, f([(seite * 40, -300), (seite * 200, -300), (seite * 200, -80), (seite * 40, -80)]), (42, 38, 52), False); e.s(f([(-140, -128), (0, -146), (140, -128)]), 32 * s, ZINN, True, False); e.f(f([(-104, -116), (0, -130), (104, -116), (70, -86), (0, -80), (-70, -86)]), TINTE)
    if bind: binde(e, f)


# ── Dinge ──
def buch(e, f, b, h, col, titel=None, g=60):
    e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), TINTE, False); p = e.f(f([(-b + 8, -h + 8), (b - 8, -h + 8), (b - 8, h - 8), (-b + 8, h - 8)]), col, False); e.in_(p, f([(-b, -h), (-b + 46, -h), (-b + 46, h), (-b, h)]), mal(col, .6), False); e.s(f([(-b + 76, -h + 34), (b - 34, -h + 34), (b - 34, h - 34), (-b + 76, h - 34), (-b + 76, -h + 34)]), 7 * f.s, GOLDG, False, False)
    if titel: [ft(e, f, 20, (i - (len(titel) - 1) / 2) * g * 1.25, t, g, PAPIER) for i, t in enumerate(titel)]


def stehbuch(e, x, y, h, c): h *= 1.4; kasten(e, x - 29, y - h, x + 29, y, TINTE); kasten(e, x - 23, y - h + 6, x + 23, y, c); [kasten(e, x - 23, y - h * k, x + 23, y - h * k + 12, GOLDG) for k in (.85, .3)]


def uhr(e, x, y, r, rest=True):
    e.f(kreis(x, y - r * 1.2, r * .16, r * .2), GOLDG); e.f(kreis(x, y, r * 1.12, n=40), mal(GOLDG, .5)); e.f(kreis(x, y, r * 1.06, n=40), GOLDG); e.f(kreis(x, y, r * .94, n=40), PAPIER)
    if rest: e.f([(x, y)] + [(x + r * .86 * math.sin(a), y - r * .86 * math.cos(a)) for a in np.linspace(-.62, 0, 10)], ZINN, False)
    for i in range(12): a = i * math.pi / 6; e.s([(x + r * k * math.sin(a), y - r * k * math.cos(a)) for k in (.74 if i % 3 else .68, .86)], r * (.03 if i % 3 else .055), TINTE, False, False)


def zeiger(L, x, y, r, a0, tempo, stunde=-.35, tiefe=1.02):
    e = E(tiefe, mitte=(x, y), weg=lambda t: (0, 0, 1, a0 + tempo * (math.floor(t * 2) / 2 + .5 * weich((t * 2 % 1) / .25)), 1)); e.f([(x - r * .035, y + r * .14), (x - r * .02, y - r * .8), (x + r * .02, y - r * .8), (x + r * .035, y + r * .14)], TINTE, False); L.append(e); h = E(tiefe); q = form(x, y, 1, dreh=stunde); h.f(q([(-r * .045, r * .1), (-r * .03, -r * .5), (r * .03, -r * .5), (r * .045, r * .1)]), TINTE, False); h.f(kreis(x, y, r * .07), ZINN); L.append(h)


def kerze_(L, x, y, h=170, r=420, k=.5): e = E(1.05); li = E(1.1, True, flacker=.3); kerze(e, li, x, y, h, 34, k, r); L.append(e); L.append(li)


def brief(e, f, b=330, h=420, n=9, gross=None): blatt(e, f, b, h); (gross and ft(e, f, -b * .28, -h + 84, gross, 78, TINTE, 0, FK)); q = f([(-b + 60, -h + (170 if gross else 80))])[0]; boegen(e, q[0], q[1], (2 * b - 120) * f.s, 62 * f.s, n, (62, 54, 74), 4, 6 * f.s)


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


# ── Neu in Teil 2 ──
smaragd = lambda h=1.0, s=3: grund(mal((30, 132, 104), h), mal((10, 46, 48), h), s, .4)
lampe = lambda h=1.0, s=5: grund(mal((236, 174, 88), h), mal((112, 60, 44), h), s, .34)
flieder = lambda h=1.0, s=7: grund(mal((196, 142, 196), h), mal((98, 58, 108), h), s, .34)
pflaume = lambda h=1.0, s=9: grund(mal((88, 56, 104), h), mal((36, 24, 50), h), s, .4)
petrol = lambda h=1.0, s=11: grund(mal((56, 120, 136), h), mal((20, 44, 62), h), s, .38)
HA = dict(h=(248, 212, 190), s=(196, 138, 126), t=(74, 42, 56), l=(196, 70, 80), b=(74, 46, 38))      # Anna
KLEID, HAARA, ROSE = (134, 92, 168), (96, 58, 42), (236, 112, 128)
def strahlen(L, x, y, c, v=.12): s = E(.4, mitte=(x, y), weg=lambda t: (0, 0, 1, v * t, 1)); [s.f([(x, y), (x + 1500 * math.cos(a), y + 1500 * math.sin(a)), (x + 1500 * math.cos(a + .2), y + 1500 * math.sin(a + .2))], c, False) for a in np.arange(0, 6.28, .4488)]; L.append(s)
def herzchen(e, x, y, r, c=ZINN, dreh=0.0): f = form(x, y, r / 100, dreh=dreh); p = e.f(f([(0, -40), (30, -84), (76, -90), (104, -50), (92, 10), (46, 66), (0, 108), (-46, 66), (-92, 10), (-104, -50), (-76, -90), (-30, -84)]), c); e.in_(p, f([(40, -120), (60, 0), (0, 120), (160, 120), (160, -120)]), mal(c, .66)); e.s(f([(-76, -34), (-64, -62), (-40, -66)]), 14 * f.s, mal(c, 1.5))
def anna(e, f, seite=1, augen="offen", mund="froh", blickx=0, kleid=KLEID, koerper=True, hut=False, schleier=False):
    """Anna Snitkina: Mittelscheitel, Haarknoten, hoher Kragen mit Brosche"""
    s = f.s; h2 = mal(HAARA, .55)
    if schleier: p = e.f(f([(0, -290), (-130, -240), (-190, -60), (-250, 300), (-300, 900), (300, 900), (250, 300), (190, -60), (130, -240)]), (246, 238, 240)); e.in_(p, f([(seite * 120, -300), (seite * 150, 900), (seite * 500, 900), (seite * 500, -300)]), (190, 172, 200)); [e.s(f([(v * 150, -60), (v * 190, 300), (v * 230, 860)]), 6 * s, (206, 192, 212)) for v in (-1, 1)]
    e.f(f(kreis(0, -238, 78, 62)), HAARA); [e.s(f([(-60, -236 + i * 16), (0, -262 + i * 16), (60, -236 + i * 16)]), 6 * s, h2) for i in range(3)]
    if koerper:
        hals(e, f, HA); q = e.f(f([(-60, 180), (-140, 226), (-236, 290), (-290, 450), (-250, 700), (-330, 1900), (330, 1900), (250, 700), (290, 450), (236, 290), (140, 226), (60, 180)]), kleid); e.in_(q, f([(seite * 80, 100), (seite * 110, 500), (seite * 70, 1900), (seite * 600, 1900), (seite * 600, 100)]), mal(kleid, .56)); e.in_(q, f([(seite * 200, 100), (seite * 196, 500), (seite * 180, 1900), (seite * 600, 1900), (seite * 600, 100)]), mal(kleid, .3)); e.rillen(q, .2, 30 * s, 8 * s, mal(kleid, .4), 1 if seite > 0 else 0, .5)
        e.f(f([(-64, 164), (0, 186), (64, 164), (84, 236), (0, 270), (-84, 236)]), FELLW); [e.f(f(kreis(x, 246 + 18 * math.cos(x / 50), 15)), FELLW) for x in range(-78, 90, 26)]; e.f(f(kreis(0, 226, 22, 26)), GOLDG); e.f(f(kreis(0, 226, 13, 16)), ZINN); [e.f(f(kreis(0, y, 11)), mal(kleid, 1.7)) for y in range(330, 700, 70)]
    kopf(e, f, HA, seite, augen, mund, blickx, .9)
    for v in (-1, 1):
        if augen not in ("zu",): [e.s(f([(v * (64 + i * 9), -34 + i * 5), (v * (78 + i * 12), -46 + i * 7)]), 6 * s, SCHWARZ) for i in range(2)]
        e.f(f(kreis(v * 66, 58, 24, 14)), mal((236, 140, 136), 1 if v != seite else .66))
        c = HAARA if v != seite else h2; p = e.f(f([(0, -206), (v * 70, -200), (v * 124, -140), (v * 140, -40), (v * 128, 44), (v * 104, 40), (v * 106, -40), (v * 84, -100), (v * 40, -138), (0, -152)]), c); [e.s(f([(v * 6, -190 + i * 12), (v * (60 + i * 6), -176 + i * 14), (v * (112 + i * 3), -90 + i * 16)]), 5 * s, mal(c, 1.5 if v != seite else .6)) for i in range(3)]
        e.f(f([(v * 118, 52), (v * 126, 52), (v * 130, 84), (v * 114, 84)]), GOLDG)
    if hut: e.f(f([(-170, -170), (0, -214), (170, -170), (120, -150), (0, -176), (-120, -150)]), (52, 38, 66)); e.f(f([(-112, -190), (-96, -290), (0, -320), (96, -290), (112, -190), (0, -214)]), (72, 52, 92)); e.s(f([(-108, -204), (0, -230), (108, -204)]), 28 * s, ZINN, True, False); e.f(f([(70, -230), (110, -330), (190, -370), (170, -290), (100, -210)]), FELLW)
    if schleier: [(e.f(f(kreis(x, -204 - 22 * math.cos(x / 80), 25)), (250, 236, 236) if i % 2 else ROSE), e.f(f(kreis(x, -204 - 22 * math.cos(x / 80), 9)), GOLDG)) for i, x in enumerate(range(-120, 121, 40))]
def verleger(e, f, seite=1, augen="eng", mund="froh", blickx=0, koerper=True):
    """Stellowski: Zylinder, Kneifer, Backenbart, Pelzkragen"""
    s = f.s; k = (34, 78, 70)
    if koerper: hals(e, f, HR); gewand(e, f, k, seite, FELLW); [e.f(f(kreis(v * (70 + i * 26), 236 + i * 56, 62, 54)), (110, 70, 50) if v != seite else (62, 38, 34)) for v in (-1, 1) for i in range(5)]; e.s(f([(-60, 560), (0, 610), (70, 560)]), 10 * s, GOLDG)
    kopf(e, f, HR, seite, augen, mund, blickx, 1.16)
    for v in (-1, 1): c = (62, 40, 38) if v != seite else (36, 24, 28); e.f(f([(v * 122, -110), (v * 150, -60), (v * 166, 60), (v * 150, 170), (v * 96, 190), (v * 100, 110), (v * 120, 40)]), c); [e.s(f([(v * 128, y), (v * 154, y + 22)]), 6 * s, mal(c, 1.8)) for y in (-30, 10, 50, 90, 130)]; e.s(f([(v * 4, 84), (v * 50, 86), (v * 88, 62)]), 24 * s, c)
    e.s(f([(58 + 48 * math.cos(a), -14 + 44 * math.sin(a)) for a in np.linspace(0, 6.4, 20)]), 9 * s, GOLDG, True, False); e.s(f([(100, 10), (130, 120), (120, 260)]), 5 * s, GOLDG)
    p = e.f(f([(-116, -110), (-126, -400), (126, -400), (116, -110), (0, -130)]), (34, 28, 40), False); e.in_(p, f([(seite * 40, -420), (seite * 40, 0), (seite * 300, 0), (seite * 300, -420)]), (16, 13, 22), False); e.f(f([(-116, -200), (116, -200), (116, -146), (-116, -146)]), ZINN, False); e.f(f([(-196, -126), (0, -160), (196, -126), (0, -84)]), (40, 34, 48)); e.s(f([(-90, -380), (-84, -220)]), 14 * s, (92, 84, 108))
def muenzstapel(e, x, y, n, b=52):
    for i in range(n): yy = y - i * 22; e.f([(x - b, yy), (x + b, yy), (x + b, yy - 22), (x - b, yy - 22)], mal(GOLDG, .55), False); e.f(kreis(x, yy, b, 15), mal(GOLDG, .55)); e.f(kreis(x, yy - 20, b, 15), mal(GOLDG, 1.0 if i % 2 else .85))
    e.f(kreis(x, y - n * 22 + 2, b * .66, 9), (255, 222, 140))
def papiermeer(e, y, seed=1, h=700, col=PAPIER, s=1.0):
    r = np.random.default_rng(seed)
    for j in range(7):
        for x in np.arange(-60, 1180, 150): f = form(x + r.uniform(-40, 40), y + j * 90 + r.uniform(-24, 24), s, dreh=r.uniform(-.6, .6)); e.f(f([(-108, -74), (112, -74), (112, 78), (-108, 78)]), (70, 52, 62), False); e.f(f([(-105, -78), (105, -78), (105, 72), (-105, 72)]), mal(col, r.uniform(.78, 1.02)), False); [e.s(f([(-78, k), (r.uniform(20, 80), k)]), 6, (128, 108, 116), False, False) for k in (-44, -14, 16, 46)]
def hand_offen(e, x, y, v=1, C=HE, aermel=ROCK, von=(0, 500), s=1.0):
    """Greifende Hand, Handmitte (x, y), Finger nach oben, Arm kommt von (x+von)"""
    arm(e, [(x + von[0], y + von[1]), (x + von[0] * .45, y + von[1] * .5), (x, y + 60 * s)], 120 * s, aermel); e.f(kreis(x, y + 26 * s, 66 * s, 70 * s), SCHWARZ); [finger(e, [(x + (i - 1.5) * 32 * s, y), (x + (i - 1.5) * 48 * s, y - (124 - abs(i - 1.4) * 18) * s)], 34 * s, C["h"]) for i in range(4)]; finger(e, [(x + v * 40 * s, y + 40 * s), (x + v * 116 * s, y - 20 * s)], 36 * s, C["h"]); e.f(kreis(x, y + 26 * s, 60 * s, 64 * s), C["h"])
def tuerrahmen(L, offen=(255, 214, 140), x=540, y=1140, b=230, h=800):
    b_ = E(.4); kasten(b_, x - b - 50, y - h - 50, x + b + 50, y, (92, 54, 44)); kasten(b_, x - b - 34, y - h - 34, x + b + 34, y, (128, 78, 54)); kasten(b_, x - b, y - h, x + b, y, offen); L.append(b_)
def kurzschrift(e, x0, y0, n, z, col=(70, 60, 120), seed=2, w=9):
    """erfundene Stenozeichen"""
    r = np.random.default_rng(seed)
    for j in range(z):
        x = x0
        while x < x0 + n: a = r.uniform(24, 46); k = r.integers(0, 4); y = y0 + j * 86; e.s([[(x, y), (x + a * .5, y - a), (x + a, y), (x + a * .6, y + 20)], [(x, y - 20), (x + a * .4, y + 24), (x + a, y - 34)], [(x, y + 10), (x + a * .3, y - 30), (x + a * .7, y + 14), (x + a, y - 26)], [(x, y - 30), (x + a, y - 24), (x + a * .3, y + 22)]][k], w, col); x += a + r.uniform(16, 30)


# ── Einstellungen ──
def s01():
    L = [grund((244, 178, 74), (150, 66, 48), 3, .28)]; L.append(licht(540, 480, 900, (255, 232, 160), .6)); u = E(.6); uhr(u, 540, 520, 440, False); L.append(u); zeiger(L, 540, 520, 440, -.1, 1.5, -.5, .62)
    e = E(1.0, mitte=(540, 1100), weg=wipp(.014, 5)); dosto(e, form(540, 660, 1.06), 1, "gross", "ernst"); L.append(e); v = E(1.12); [v.f([(120 + d, y), (960 + d, y), (960 + d, y - 14), (120 + d, y - 14)], PAPIER if i % 2 else (204, 188, 172), False) for i in range(12) for y, d in ((1240 - i * 16, (i * 7 % 5 - 2) * 7),)]; L.append(v)
    for v_ in (-1, 1): h = E(1.15, mitte=(540, 900), weg=lambda t, v_=v_: (0, 5 * math.sin(t * 13 + v_), 1, 0, 1)); arm(h, [(540 + v_ * 420, 1160), (540 + v_ * 330, 900), (540 + v_ * 190, 640)], 120, ROCK); [finger(h, [(540 + v_ * 180, 620 - i * 36), (540 + v_ * 96, 560 - i * 40)], 38, HE["h"]) for i in range(4)]; L.append(h)
    return L
def s02():
    L = [smaragd(1.1, 5)]; L.append(licht(540, 540, 760, (255, 214, 130), .6)); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); dosto(e, form(540, 660, 1.25), 1, "offen", "ernst"); L.append(e); return L
def s03():
    L = [grund((206, 84, 66), (90, 30, 46), 7, .34)]; L.append(licht(540, 460, 800, (255, 200, 160), .5)); m = E(.8); [soldat(m, x, 1250, 1.0, (52, 20, 36), (255, 150, 100)) for x in (120, 960)]; L.append(m); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 3)); dosto(e, form(540, 560, 1.12), 1, "zu", "ernst", 0, "hemd", False, True); L.append(e)
    for v in (-1, 1):
        c = E(1.05 + .01 * v, mitte=(540, 0), weg=lambda t, v=v: (v * 560 * (1 - weich((t - seit('Im ersten Teil', 'die nur gespielt')) / .6)), 0, 1, 0, 1)); X_ = lambda x: 540 + v * x; c.f([(X_(0), -40), (X_(1100), -40), (X_(1100), 1960), (X_(0), 1960)], ZINN, False); [c.f([(X_(x), -40), (X_(x + 44), -40), (X_(x + 60), 1960), (X_(x + 6), 1960)], ZINN2, False) for x in range(20, 1080, 96)]; c.s([(X_(3), -40), (X_(3), 1960)], 18, GOLDG, False, False); c.s([(X_(0), 1110), (X_(1100), 1110)], 26, GOLDG, False, False); L.append(c)
    q = E(1.12); [q.f([(x - 100, -40), (x + 100, -40), (x + 96, 130), (x, 200), (x - 96, 130)], mal(ZINN, .85)) for x in range(0, 1200, 180)]; [q.s([(x - 96, 130), (x, 200), (x + 96, 130)], 14, GOLDG) for x in range(0, 1200, 180)]; L.append(q); return L
def s05():      # in der Klemme: Schraubstock
    L = [petrol(1.0, 11)]; L.append(licht(540, 560, 800, (255, 220, 160), .5)); ST, S2 = (156, 166, 178), (84, 92, 108); b = E(.9); kasten(b, 60, 1010, 1020, 1100, S2); kasten(b, 60, 1010, 1020, 1030, ST); L.append(b)
    e = E(1.0, mitte=(540, 700), weg=lambda t: (4 * math.sin(t * 22) * (t > .8), 0, 1, 0, 1)); dosto(e, form(540, 560, 1.0), 1, "gross", "schmerz"); L.append(e)
    for v in (-1, 1):
        c = E(1.08 + .01 * v, weg=lambda t, v=v: (v * (110 - 190 * weich(t / .9)), 0, 1, 0, 1)); X_ = lambda x: 540 + v * x; c.f([(X_(262), 250), (X_(410), 290), (X_(440), 1100), (X_(262), 1100)], TINTE, False); c.f([(X_(274), 266), (X_(400), 304), (X_(428), 1090), (X_(274), 1090)], ST if v < 0 else mal(ST, .75), False); c.f([(X_(350), 292), (X_(400), 304), (X_(428), 1090), (X_(360), 1090)], S2, False); c.f([(X_(232), 330), (X_(286), 330), (X_(286), 820), (X_(232), 820)], S2, False); [c.s([(X_(234), y), (X_(284), y + 18)], 7, TINTE, False, False) for y in range(350, 810, 32)]
        if v > 0: c.f([(950, 640), (1140, 640), (1140, 730), (950, 730)], S2, False); [c.s([(x, 640), (x + 16, 730)], 9, TINTE, False, False) for x in range(960, 1140, 30)]
        L.append(c)
    return L
def s06():      # Spiegel
    L = [pflaume(1.1, 13)]; L.append(licht(640, 480, 700, (255, 214, 150), .6)); e = E(.6); e.f(kreis(600, 540, 390, 480, 40), (120, 74, 40)); e.f(kreis(600, 540, 366, 456, 40), GOLDG); e.f(kreis(600, 540, 326, 416, 40), (96, 130, 146)); [e.f(kreis(600 + 378 * math.cos(a), 540 + 468 * math.sin(a), 20), mal(GOLDG, 1.15)) for a in np.arange(0, 6.28, .3927)]; L.append(e)
    m = E(.7, mitte=(600, 900), weg=wipp(.006, 2)); dosto(m, form(610, 520, .84), 1, "offen", "ernst", -8); mk = Image.new("L", m.im.size); ImageDraw.Draw(mk).polygon(m._x(kreis(600, 540, 326, 416, 60)), fill=255); m.im.putalpha(ImageChops.multiply(m.im.getchannel("A"), mk)); L.append(m); g = E(.8); [g.s([(400 + i * 60, 330 - i * 20), (330 + i * 60, 470 - i * 20)], 16 - i * 5, (214, 232, 236)) for i in range(2)]; L.append(g)
    h = E(1.1, mitte=(100, 1200), weg=lambda t: (-120 * (1 - weich(t / .4)), 60 * (1 - weich(t / .4)), 1, .02 * math.sin(t * 6), 1)); arm(h, [(-60, 1330), (90, 1130), (230, 950)], 150, ROCK); h.s([(196, 996), (226, 958)], 156, FELLW, False, False); h.f(kreis(276, 890, 74, 66), HE["h"]); [finger(h, [(250 + i * 30, 930), (300 + i * 24, 900 + i * 6)], 40, HE["s"]) for i in range(3)]; finger(h, [(250, 850), (236, 770)], 42, HE["h"]); finger(h, [(300, 862), (450, 822)], 46, HE["h"]); L.append(h); return L
def s07():      # Augen als Rouletteräder
    L = [smaragd(1.0, 15)]; L.append(licht(540, 520, 760, (255, 214, 130), .5)); e = E(1.0); f = form(540, 640, 2.1); dosto(e, f, 1, "offen", "ernst"); [e.f(f(kreis(v * 48, -14, 48)), TINTE) for v in (-1, 1)]; L.append(e)
    for v in (-1, 1):
        x, y = f([(v * 48, -14)])[0]; w = E(1.02 + .001 * v, mitte=(x, y), weg=lambda t: (0, 0, 1, t * 4.2, 1)); r = 88
        for i in range(12): a, b = i * math.pi / 6, (i + 1) * math.pi / 6; w.f([(x, y), (x + r * math.cos(a), y + r * math.sin(a)), (x + r * math.cos((a + b) / 2) * 1.03, y + r * math.sin((a + b) / 2) * 1.03), (x + r * math.cos(b), y + r * math.sin(b))], (244, 236, 220) if i == 0 else (ZINN if i % 2 else TINTE), False)
        w.f(kreis(x, y, 38), GOLDG); w.f(kreis(x, y, 18), TINTE); w.s([(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 6.3, 40)], 12, GOLDG, False, False); L.append(w)
    return L
def s08():      # Kurhaus mit Kasino
    L = [grund((38, 58, 98), (120, 92, 120), 17, .34)]; r = np.random.default_rng(4); s = E(.1); [stern(s, r.uniform(20, 1060), r.uniform(20, 420), r.uniform(5, 14)) for _ in range(26)]; L.append(s); L.append(licht(540, 760, 800, (255, 206, 120), .7)); e = E(.7); K = (226, 204, 170)
    kasten(e, 60, 560, 1020, 960, mal(K, .8)); kasten(e, 40, 530, 1040, 566, K); [(kasten(e, x, 640, x + 70, 860, (255, 214, 124)), kasten(e, x + 31, 640, x + 39, 860, (150, 100, 60)), kasten(e, x, 740, x + 70, 748, (150, 100, 60))) for x in (100, 210, 800, 910)]
    kasten(e, 300, 560, 780, 960, mal(K, .92)); e.f([(270, 540), (540, 380), (810, 540)], K, False); e.f([(330, 526), (540, 404), (750, 526)], mal(K, .7), False); kasten(e, 450, 720, 630, 960, (255, 226, 150)); [(kasten(e, x - 21, 640, x + 21, 960, K), kasten(e, x + 6, 640, x + 21, 960, mal(K, .6)), kasten(e, x - 30, 620, x + 30, 646, K)) for x in (330, 430, 650, 750)]; kasten(e, 300, 548, 780, 622, (112, 34, 44)); e.text((540, 582), "CASINO", FB(74), GOLDG); L.append(e)
    v = E(1.0); v.f([(-60, 950), (1140, 950), (1140, 2000), (-60, 2000)], (54, 60, 70), False); v.f([(420, 960), (660, 960), (860, 1300), (220, 1300)], (190, 160, 118), False); [(v.s([(x, 1130), (x, 760)], 16, TINTE, False, False), v.f(kreis(x, 730, 34, 40), (255, 236, 170))) for x in (150, 930)]; L.append(v); li = E(1.0, True, flacker=.15).schein(150, 730, 240, (255, 200, 110), .6).schein(930, 730, 240, (255, 200, 110), .6); L.append(li)
    m = E(1.05, mitte=(540, 1180), weg=lambda t: (0, -40 * t, 1 - .06 * t, .01 * math.sin(t * 7), 1)); f = form(540, 1180, .42); m.f(f([(-70, -640), (-140, -580), (-150, -100), (-90, -80), (-90, 0), (-10, 0), (0, -100), (10, 0), (90, 0), (90, -80), (150, -100), (140, -580), (70, -640)]), RISS); m.f(f(kreis(0, -710, 66, 76)), RISS); m.f(f([(-70, -750), (-66, -900), (66, -900), (70, -750)]), RISS, False); m.f(f([(-110, -770), (110, -770), (110, -745), (-110, -745)]), RISS, False); L.append(m); return L
def tisch(L, h=1.0):
    e = E(.5); e.f([(-60, 330), (1140, 250), (1140, 2000), (-60, 2000)], mal((28, 116, 82), h), False); e.s([(-60, 330), (1140, 250)], 34, (110, 62, 42), False, False)
    for x0, c in ((120, ZINN), (560, TINTE)): e.f([(x0 + 200, 420), (x0 + 330, 560), (x0 + 200, 700), (x0 + 70, 560)], c, False)
    e.s([(40, 380), (1040, 330), (1060, 1040), (20, 1060), (40, 380)], 9, (236, 218, 170), False, False); e.s([(540, 360), (540, 1050)], 9, (236, 218, 170), False, False); e.s([(30, 760), (1050, 740)], 9, (236, 218, 170), False, False); L.append(e)
def s09():
    L = [smaragd(.8, 19)]; tisch(L); L.append(licht(400, 560, 760, (255, 224, 150), .6)); m = E(1.0, weg=lambda t: (-330 * (1 - weich((t - .1) / 1.3)), 260 * (1 - weich((t - .1) / 1.3)), 1, 0, 1)); [muenzstapel(m, x, y, n) for x, y, n in ((250, 610, 8), (370, 600, 10), (490, 612, 7), (310, 690, 9), (430, 694, 8))]
    arm(m, [(60, 1250), (190, 1000), (330, 830)], 160, ROCK); m.s([(290, 880), (324, 836)], 168, FELLW, False, False); m.f(kreis(372, 780, 80, 70), HE["h"]); [finger(m, [(316 + i * 44, 780), (270 + i * 62, 690 - (i in (1, 2)) * 14)], 42, HE["h"]) for i in range(4)]; L.append(m); return L
def s10():
    L = [smaragd(.55, 21)]; tisch(L, .7); L.append(licht(640, 420, 700, (255, 150, 110), .45)); m = E(1.0, weg=lambda t: (320 * weich((t - .15) / 1.3), -560 * weich((t - .15) / 1.3), 1, 0, 1)); [muenzstapel(m, x, y, n) for x, y, n in ((330, 730, 8), (450, 720, 10), (570, 732, 7), (390, 800, 9), (510, 804, 8))]
    m.s([(480, 860), (1000, -500)], 24, (150, 92, 56), False, False); m.f([(270, 820), (640, 850), (636, 900), (264, 870)], (110, 62, 42), False); L.append(m)
    for v in (-1, 1): h = E(1.1, weg=lambda t: (0, 8 * math.sin(t * 9), 1, 0, 1)); hand_offen(h, 540 + v * 260, 1010, -v, von=(v * 160, 420)); L.append(h)
    return L
def s11():      # leere Geldbörse mit Motte
    L = [lampe(.75, 23)]; L.append(licht(540, 620, 760, (255, 220, 150), .5)); e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, 1, .06 * math.sin(t * 5), 1)); f = form(540, 740, 1.15); c = (130, 62, 48); hand = [finger(e, [(540 + v * 420, 780 + i * 44), (540 + v * 250, 720 + i * 44)], 48, HE["h"]) for v in (-1, 1) for i in range(3)]
    p = e.f(f([(-190, -100), (-250, 60), (-220, 230), (0, 290), (220, 230), (250, 60), (190, -100)]), c); e.in_(p, f([(60, -120), (90, 300), (300, 300), (300, -120)]), mal(c, .55)); e.f(f(kreis(0, -104, 200, 60)), GOLDG); e.f(f(kreis(0, -104, 178, 44)), (34, 18, 24)); e.rillen(p, 1.3, 36, 9, mal(c, .5), 0, .7, 3); L.append(e)
    m = E(1.1, mitte=(540, 480), weg=lambda t: (70 * math.sin(t * 2.6), 120 - 150 * t, .9 + .16 * math.sin(t * 24), .2 * math.sin(t * 5), 1)); g = form(540, 480, .9); [(m.f(g([(v * 8, -10), (v * 120, -110), (v * 170, -40), (v * 120, 30), (v * 90, 90), (v * 20, 40)]), (226, 206, 170)), m.f(g(kreis(v * 104, -36, 22)), (140, 100, 80)), m.s(g([(v * 6, -50), (v * 30, -110)]), 7, TINTE)) for v in (-1, 1)]; m.f(g(kreis(0, 0, 18, 62)), (110, 80, 66)); L.append(m); return L
def s12():
    L = [petrol(.8, 25)]; L.append(licht(400, 420, 800, (255, 206, 130), .6)); e = E(1.0, mitte=(420, 1100), weg=wipp(.008, 2)); verleger(e, form(440, 600, 1.02), 1, "eng", "froh", 10); L.append(e)
    b = E(1.1, mitte=(760, 900), weg=lambda t: (160 * (1 - weich(t / .5)), 60 * (1 - weich(t / .5)), 1, .01 * math.sin(t * 3), 1)); f = form(770, 860, .8, dreh=.08); brief(b, f, 230, 290, 5, "Vertrag"); b.f(f(kreis(130, 210, 44)), ZINN); [finger(b, [(520, 960 + i * 40), (620, 950 + i * 38)], 44, HR["h"]) for i in range(3)]; b.s([(380, 1120), (510, 1000)], 120, (34, 78, 70), False, False); L.append(b); return L
def kalender(L, oben, zahl, unten, x=540, y=640, c=ZINN, s=1.0, gr=390):
    e = E(1.0, mitte=(x, y - 340), weg=wipp(.014, 2.6)); f = form(x, y, s); [e.f(f([(-330 + i * 7, -350 + i * 7), (330 + i * 7, -350 + i * 7), (330 + i * 7, 360 + i * 7), (-330 + i * 7, 360 + i * 7)]), mal(PAPIER, .5 + .08 * (i % 2)), False) for i in (3, 2, 1)]; e.f(f([(-330, -360), (330, -360), (330, 360), (-330, 360)]), PAPIER, False); e.f(f([(-330, -360), (330, -360), (330, -210), (-330, -210)]), c, False); ft(e, f, 0, -288, oben, 100, PAPIER); ft(e, f, 0, 20, zahl, gr, TINTE); ft(e, f, 0, 278, unten, 84, c); [e.s(f([(q, -400), (q, -330)]), 20 * s, (170, 172, 184), False, False) for q in (-180, 180)]; L.append(e)
def s13():
    L = [lampe(1.0, 27)]; L.append(licht(540, 560, 800, (255, 230, 170), .6)); kalender(L, "NOVEMBER", "1", "Abgabe!"); return L
def s14():      # Druckerpresse
    L = [petrol(.75, 29)]; L.append(licht(540, 560, 800, (255, 196, 110), .6)); G_, G2 = (74, 80, 92), (40, 42, 54); b = E(.9); [(kasten(b, x, 300, x + 80, 1130, G_), kasten(b, x + 50, 300, x + 80, 1130, G2)) for x in (170, 830)]; kasten(b, 130, 240, 950, 340, G_); kasten(b, 130, 310, 950, 340, G2); b.f([(440, 240), (640, 240), (600, 170), (480, 170)], GOLDG, False); kasten(b, 170, 900, 910, 980, G_); kasten(b, 170, 950, 910, 980, G2); b.text((540, 288), "9 JAHRE", FB(76), GOLDG); L.append(b)
    p = E(1.0, weg=lambda t: (0, 190 * abs(math.sin(t * 3.2)) ** 3, 1, 0, 1)); kasten(p, 510, 330, 570, 640, GOLDG); [p.s([(508, y), (572, y + 18)], 8, mal(GOLDG, .5), False, False) for y in range(340, 630, 30)]; kasten(p, 270, 610, 810, 700, G2); kasten(p, 270, 610, 810, 630, (120, 126, 140)); L.append(p); q = E(.95); [kasten(q, 300 + i % 2 * 8, 886 - i * 9, 780 + i % 2 * 8, 894 - i * 9, PAPIER if i % 2 else (200, 184, 166)) for i in range(5)]; L.append(q)
    for j in range(4): s = E(1.1 + .01 * j, mitte=(540, 860), weg=lambda t, j=j: ((-1) ** j * 620 * ((t * .75 + j * .25) % 1), -260 * math.sin(math.pi * ((t * .75 + j * .25) % 1)) + 260 * ((t * .75 + j * .25) % 1) ** 2, .8, (-1) ** j * 1.6 * ((t * .75 + j * .25) % 1), 1)); brief(s, form(540, 860, .34), 260, 330, 7); L.append(s)
    return L
def s15():      # Schriftsteller im Vogelkäfig
    L = [pflaume(1.05, 31)]; L.append(licht(540, 560, 800, (255, 206, 130), .6)); w = lambda t: (0, 0, 1, .035 * math.sin(t * 1.9), 1); e = E(1.0, mitte=(540, 100), weg=w); f = form(540, 620, .72); dosto(e, f, 1, "offen", "ernst", 0); e.d.rectangle((0, 1970, W * 2, H * 2), fill=(0, 0, 0, 0)); L.append(e)
    c = E(1.02, mitte=(540, 100), weg=w); G_ = GOLDG; [c.s([(540 + x, 990), (540 + x, 440), (540 + x * .72, 300), (540, 222)], 13, G_ if x < 100 else mal(G_, .65), True, False) for x in (-330, -220, -110, 110, 220, 330)]; [c.s([(210, y), (540, y + 22), (870, y)], 15, mal(G_, .9), True, False) for y in (440,)]; c.f([(180, 980), (900, 980), (870, 1056), (210, 1056)], (120, 74, 44), False); c.f([(180, 980), (900, 980), (900, 1000), (180, 1000)], G_, False); c.s([(540 + 38 * math.cos(a), 190 + 38 * math.sin(a)) for a in np.linspace(0, 6.4, 20)], 13, G_, True, False)
    arm(c, [(960, -120), (780, 10), (600, 120)], 130, (34, 78, 70)); [finger(c, [(620, 110 + i * 26), (530, 140 + i * 26)], 34, HR["h"]) for i in range(3)]; L.append(c); return L
def s16():      # vor sich her schieben
    L = [lampe(.9, 33)]; L.append(licht(600, 540, 800, (255, 230, 170), .55)); b = E(.5); kasten(b, -60, 960, 1140, 2000, (112, 64, 46)); kasten(b, -60, 960, 1140, 984, (170, 106, 68)); L.append(b)
    e = E(1.0, weg=lambda t: (-130 + 150 * t, 5 * abs(math.sin(t * 6)), 1, 0, 1)); [e.f([(400 + d, y), (860 + d, y), (860 + d, y - 26), (400 + d, y - 26)], PAPIER if i % 2 else (196, 178, 160), False) for i in range(18) for y, d in ((960 - i * 27, (i * 7 % 5 - 2) * 8),)]; f = form(630, 700, 1, dreh=-.06); e.f(f([(-170, -110), (170, -110), (170, 110), (-170, 110)]), (250, 214, 90), False); ft(e, f, 0, -6, "Später!", 108, ZINN2, 0, FK)
    for y in (640, 830): arm(e, [(-120, y + 230), (110, y + 130), (300, y + 20)], 120, ROCK); [finger(e, [(330, y - 40 + i * 34), (402, y - 60 + i * 36)], 38, HE["h"]) for i in range(4)]; e.f(kreis(326, y + 10, 52, 66), HE["h"])
    L.append(e); return L
def s17():
    L = [pflaume(.9, 35)]; L.append(licht(540, 600, 800, (255, 170, 120), .6)); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 40 * (1 - weich(t / .4)), 1, -.05 + .01 * math.sin(t * 2), 1)); f = form(540, 640); buch(e, f, 310, 410, (122, 34, 40), ["Schuld", "und", "Sühne"], 124); L.append(e)
    a = E(1.08, mitte=(860, 900), weg=lambda t: (120 * (1 - weich((t - .3) / .4)), 0, 1, .5 * (1 - weich((t - .3) / .4)), weich((t - .3) / .15))); g = form(860, 700, 1, dreh=.28); a.f(g([(-17, -260), (17, -260), (21, 420), (-21, 420)]), (150, 92, 56), False); q = a.f(g([(-26, -290), (-120, -330), (-190, -300), (-176, -210), (-190, -110), (-110, -140), (-26, -170), (36, -176), (36, -284)]), (168, 176, 188)); a.in_(q, g([(-150, -360), (-140, -90), (-260, -90), (-260, -360)]), (228, 234, 240)); L.append(a); return L
def s18():
    L = [grund((226, 138, 66), (118, 54, 48), 37, .32)]; L.append(licht(540, 560, 800, (255, 226, 160), .55)); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 0, 1, -.03 + .006 * t, 1)); f = form(540, 620); blatt(e, f, 340, 440); ft(e, f, -90, -330, "Kapitel 1", 110, TINTE, 0, FK); [e.s(f([(-250, y), (250, y)]), 4, (206, 190, 170), False, False) for y in range(-200, 380, 80)]; L.append(e)
    r = np.random.default_rng(6)
    for i in range(9): x, y, c = [70, 1000, 130, 960][i % 4] + r.uniform(-40, 40), r.uniform(80, 760), [(206, 76, 40), (236, 168, 60), (164, 56, 44)][i % 3]; b = E(1.1 + .01 * i, mitte=(x, y), weg=lambda t, i=i, v=r.uniform(130, 220): (60 * math.sin(t * 1.7 + i), v * t - 260, 1, .8 * math.sin(t * 1.3 + i), 1)); g = form(x, y, r.uniform(.5, .8), dreh=i); b.f(g([(0, -90), (24, -40), (76, -50), (50, 0), (70, 44), (16, 36), (0, 80), (-16, 36), (-70, 44), (-50, 0), (-76, -50), (-24, -40)]), c, False); b.s(g([(0, -70), (0, 120)]), 7, mal(c, .5)); L.append(b)
    s = E(1.05, mitte=(700, 180), weg=lambda t: (0, 120 * weich(t / 2.4), 1, 0, 1)); s.s([(700, -300), (700, 560)], 4, (120, 100, 100), False, False); s.f(kreis(700, 590, 34, 40), TINTE); [s.s([(700, 590), (700 + v * 60, 560 + k * 26), (700 + v * 84, 610 + k * 26)], 8, TINTE) for v in (-1, 1) for k in range(3)]; L.append(s); return L
def s19():
    L = [grund((214, 82, 54), (92, 28, 42), 39, .32)]; L.append(licht(540, 600, 760, (255, 214, 150), .6)); e = E(1.0, mitte=(540, 900), weg=lambda t: (6 * math.sin(t * 30), 0, 1, 0, 1)); hand_offen(e, 540, 700, 1, von=(60, 560), s=1.75); [e.f(kreis(x, y, r), (36, 34, 84)) for x, y, r in ((470, 560, 20), (600, 700, 30), (560, 790, 16), (450, 480, 14))]
    e.s([(540, 772), (420, 810)], 0.1, TINTE); L.append(e); [L.append(E(1.05, mitte=(540, 600), weg=lambda t: (0, 0, 1 + .05 * math.sin(t * 16), 0, 1)))]; k = L[-1]; [k.f([(540 + 330 * math.cos(a) - 20 * math.sin(a), 640 + 360 * math.sin(a) + 20 * math.cos(a)), (540 + 460 * math.cos(a), 640 + 490 * math.sin(a)), (540 + 330 * math.cos(a) + 20 * math.sin(a), 640 + 360 * math.sin(a) - 20 * math.cos(a))], (255, 214, 96), False) for a in np.linspace(-2.9, -.24, 9)]; return L
def s20():      # Hand im Papiermeer, Rettungsring
    L = [petrol(1.25, 41)]; L.append(licht(620, 380, 760, (255, 236, 190), .6)); b = E(.7, weg=lambda t: (20 * math.sin(t * 1.5), 8 * math.sin(t * 2), 1, 0, 1)); papiermeer(b, 800, 4, s=.8, col=(196, 190, 190)); L.append(b)
    h = E(.95, mitte=(400, 1000), weg=lambda t: (0, 14 * math.sin(t * 4), 1, .06 * math.sin(t * 5), 1)); hand_offen(h, 380, 640, 1, von=(0, 420), s=1.15); L.append(h); r = E(1.0, mitte=(700, 560), weg=lambda t: (420 * (1 - weich(t / .7)), -420 * (1 - weich(t / .7)) + 10 * math.sin(t * 4), 1, .7 * (1 - weich(t / .7)), 1)); x, y = 740, 640
    r.s([(x + 120, y - 120), (900, 260), (1140, 60)], 16, (214, 180, 120), True, False); [r.s([(x + 150 * math.cos(a), y + 130 * math.sin(a)) for a in np.linspace(q, q + math.pi / 4 + .03, 9)], 84, ZINN if i % 2 else (250, 244, 236), False, False) for i, q in enumerate(np.arange(8) * math.pi / 4)]; L.append(r); v = E(1.1, weg=lambda t: (-20 * math.sin(t * 1.7), 10 * math.sin(t * 2.2), 1, 0, 1)); papiermeer(v, 950, 9); L.append(v); return L
def s21():      # Anna in der Tür
    L = [pflaume(1.15, 43)]; tuerrahmen(L, (255, 222, 150), 540, 1150, 260, 900); L.append(licht(540, 640, 760, (255, 214, 140), .6)); e = E(1.0, mitte=(540, 1150), weg=lambda t: (0, 0, .97 + .01 * t, .004 * math.sin(t * 3), 1)); f = form(540, 480, .62); p = e.f(f([(-120, 480), (120, 480), (300, 1080), (-300, 1080)]), KLEID); anna(e, f, 1, "offen", "froh", 0, hut=True); e.d.rectangle((0, 2280, W * 2, H * 2), fill=(0, 0, 0, 0))
    q = f([(250, 700)])[0]; e.s([(q[0] - 60, 640), (q[0] + 26, 780), (q[0] + 6, 860)], 58, mal(KLEID, .62), True, False); e.f(kreis(q[0] + 4, 880, 30), HA["h"]); kasten(e, q[0] - 86, 906, q[0] + 96, 1040, (120, 62, 44)); kasten(e, q[0] - 86, 906, q[0] + 96, 924, (170, 96, 62)); e.s([(q[0] - 30, 908), (q[0] - 20, 880), (q[0] + 30, 880), (q[0] + 40, 908)], 10, TINTE); kasten(e, q[0] - 8, 950, q[0] + 18, 976, GOLDG); L.append(e); return L
def s22():
    L = [flieder(1.1, 45)]; L.append(licht(540, 460, 800, (255, 230, 190), .6)); e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 2)); anna(e, form(540, 560, 1.12), 1, "offen", "froh"); arm(e, [(330, 1300), (170, 1090), (190, 940)], 100, mal(KLEID, .85)); e.s([(170, 1010), (220, 640)], 28, TINTE, False, False); e.s([(171, 1006), (219, 646)], 20, (236, 168, 60), False, False); e.f([(206, 650), (234, 652), (224, 604)], (244, 220, 180), False); [finger(e, [(240, 910 + i * 34), (146, 900 + i * 32)], 34, HA["h"]) for i in range(4)]; L.append(e); return L
def s23():      # Sprechblase wird Kurzschrift
    L = [petrol(1.1, 47)]; L.append(licht(540, 520, 800, (255, 236, 190), .5)); b = E(.9, mitte=(320, 240), weg=lambda t: (0, 0, 1 + .02 * math.sin(t * 9), 0, 1)); b.f([(130, 110), (950, 110), (990, 230), (950, 350), (420, 356), (320, 450), (330, 352), (130, 350), (90, 230)], (252, 246, 232)); b.text((540, 228), "Bla bla bla bla", FB(116), TINTE); L.append(b)
    e = E(1.0); f = form(540, 780, 1, dreh=-.02); blatt(e, f, 400, 300); L.append(e); k = E(1.02); kurzschrift(k, 200, 590, 640, 5); L.append(k);
    h = E(1.1, mitte=(700, 900), weg=lambda t: (-380 + 500 * ((t * .8) % 1), 86 * math.floor(t * .8) - 100 + 12 * math.sin(t * 26), 1, 0, 1)); h.s([(620, 730), (800, 560)], 32, TINTE, False, False); h.s([(626, 724), (798, 562)], 23, (236, 168, 60), False, False); h.f([(606, 744), (640, 726), (626, 708)], (244, 220, 180), False); arm(h, [(1300, 1250), (1000, 960), (840, 770)], 110, KLEID); h.f(kreis(780, 720, 72, 62), HA["h"]); [finger(h, [(770, 690 + i * 34), (680, 676 + i * 30)], 34, HA["h"]) for i in range(3)]; L.append(h); return L
def s24():      # Diktat
    L = [lampe(.8, 49)]; b = E(.4); [kasten(b, x, -40, x + 24, 1100, (196, 128, 74)) for x in range(20, 1100, 120)]; kasten(b, 700, 180, 960, 520, (92, 54, 44)); kasten(b, 722, 202, 938, 498, (60, 82, 120)); kasten(b, 822, 202, 838, 498, (92, 54, 44)); kasten(b, 722, 344, 938, 358, (92, 54, 44)); L.append(b); L.append(licht(640, 640, 760, (255, 222, 150), .6))
    e = E(.95, mitte=(280, 1100), weg=lambda t: (26 * math.sin(t * 1.5), -8 * abs(math.sin(t * 4)), 1, .012 * math.sin(t * 3), 1)); dosto(e, form(300, 470, .82), 1, "offen", "ernst", 12); q = form(300, 470, .82); e.f(q(kreis(0, 126, 26, 24)), (36, 8, 14)); hand_offen(e, 520, 420, -1, von=(-40, 420), s=.8); L.append(e)
    a = E(1.0, mitte=(800, 1000), weg=wipp(.01, 4)); anna(a, form(800, 680, .66), 1, "offen", "ernst", -8); L.append(a); t_ = E(1.1); t_.f([(440, 990), (1140, 990), (1140, 2000), (440, 2000)], (106, 58, 44), False); t_.f([(420, 976), (1140, 976), (1140, 1010), (420, 1010)], (168, 102, 66), False); t_.f([(620, 930), (860, 930), (900, 986), (580, 986)], PAPIER, False); L.append(t_)
    h = E(1.12, weg=lambda t: (26 * math.sin(t * 8), 5 * math.sin(t * 17), 1, 0, 1)); h.s([(740, 950), (806, 856)], 16, (236, 168, 60), False, False); arm(h, [(1010, 1050), (920, 960), (820, 926)], 62, KLEID); h.f(kreis(790, 916, 36, 32), HA["h"]); L.append(h); return L
def wolke(L, x=720, y=330, von=(470, 560)): w = E(.7, mitte=(x, y), weg=lambda t: (0, 6 * math.sin(t * 1.6), .94 + .06 * weich(t / .4), 0, weich(t / .25))); [w.f(kreis(a, b, r), (252, 232, 200)) for a, b, r in ((x, y, 220), (x - 170, y + 30, 130), (x + 170, y + 30, 130), (x - 80, y - 130, 130), (x + 90, y - 120, 130), (x, y + 140, 130), (x + (von[0] - x) * .72, y + (von[1] - y) * .85, 36), (von[0], von[1], 22))]; L.append(w)
def s25():
    L = [pflaume(1.2, 51)]; L.append(licht(720, 340, 600, (255, 220, 150), .6)); wolke(L, 720, 330, (490, 600)); roulette(L, 720, 330, 170, 2.0, .75); e = E(1.0, mitte=(380, 1100), weg=wipp(.008, 2)); dosto(e, form(330, 800, .92), 1, "offen", "ernst", 14); L.append(e); return L
def s26():
    L = [smaragd(1.2, 53)]; L.append(licht(540, 600, 820, (255, 224, 150), .6)); strahlen(L, 540, 620, (44, 150, 112)); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 0, .8 + .2 * weich(t / .3), -.04 + .015 * math.sin(t * 2), 1)); f = form(540, 630); buch(e, f, 310, 420, (112, 26, 44)); ft(e, f, 20, -290, "F. Dostojewski", 58, GOLDG); ft(e, f, 20, -150, "Der", 120, PAPIER); ft(e, f, 20, -10, "Spieler", 150, PAPIER); [e.f(f(kreis(20, 220, r, n=30)), c) for r, c in ((112, GOLDG), (100, TINTE))]
    x, y = f([(20, 220)])[0]; [e.f([(x, y), (x + 98 * math.cos(a), y + 98 * math.sin(a)), (x + 98 * math.cos(a + .39), y + 98 * math.sin(a + .39))], ZINN, False) for a in np.arange(0, 6.28, .785)]; e.f(kreis(x, y, 40), GOLDG); L.append(e); return L
def paar(L, m1="froh", m2="froh", a1="offen", a2="offen", huepf=0.0, y=620, **k):
    e = E(.95, mitte=(300, 1100), weg=lambda t: (0, -huepf * abs(math.sin(t * 6)), 1, .008 * math.sin(t * 2.2), 1)); dosto(e, form(320, y, .94), -1, a1, m1, 12); L.append(e); a = E(1.0, mitte=(780, 1100), weg=lambda t: (0, -huepf * abs(math.sin(t * 6 + .8)), 1, .008 * math.sin(t * 2.2 + 1), 1)); anna(a, form(770, y + 50, .86), 1, a2, m2, -12, **k); L.append(a)
def s27():
    L = [lampe(1.25, 55)]; L.append(licht(540, 460, 860, (255, 240, 180), .7)); strahlen(L, 540, 560, (255, 206, 116), .25); paar(L, "froh", "lach", "offen", "zu", 30); r = np.random.default_rng(3)
    for i in range(8): x, y = r.uniform(60, 1020), r.uniform(90, 270); b = E(1.1 + .01 * i, mitte=(x, y), weg=lambda t, i=i: (20 * math.sin(t * 3 + i), -120 * math.sin(min(3.1, t * 1.7)) + 60, 1, .9 * math.sin(t * 2.2 + i), 1)); brief(b, form(x, y, .26), 260, 330, 6); L.append(b)
    return L
def s28():      # Manuskript, Strichliste
    L = [grund((70, 116, 116), (30, 48, 62), 57, .34)]; L.append(licht(540, 620, 800, (255, 226, 150), .6)); w = E(.5)
    for k in range(26):
        g, i = divmod(k, 5); x, y = 170 + (g % 3) * 270, 190 + (g // 3) * 190
        if i < 4: w.s([(x + i * 40, y - 60), (x + i * 40 + 5, y + 60)], 16, FELLW, False)
        else: w.s([(x - 26, y + 40), (x + 146, y - 44)], 16, ZINN, False)
    L.append(w); e = E(1.0, mitte=(540, 900), weg=lambda t: (0, -40 * (1 - weich(t / .3)), 1, 0, 1)); [e.f([(210 + d, y), (870 + d, y), (870 + d, y - 17), (210 + d, y - 17)], PAPIER if i % 2 else (198, 180, 162), False) for i in range(23) for y, d in ((1090 - i * 18, (i * 7 % 5 - 2) * 5),)]
    e.f([(210, 676), (870, 676), (910, 640), (250, 640)], PAPIER, False) if 0 else None; f = form(540, 850, 1); kasten(e, 330, 770, 750, 990, (112, 26, 44)); ft(e, f, 0, -30, "Der Spieler", 78, PAPIER); ft(e, f, 0, 60, "ENDE", 78, GOLDG); L.append(e); return L
def s30():      # Anna geht
    L = [lampe(.75, 61)]; tuerrahmen(L, (120, 150, 190), 700, 1150, 220, 880); L.append(licht(360, 560, 760, (255, 220, 150), .5)); e = E(1.0, mitte=(480, 1100), weg=lambda t: (-120 + 60 * t, -8 * abs(math.sin(t * 5)), 1, .01 * math.sin(t * 5), 1)); anna(e, form(580, 520, .84), 1, "offen", "ernst", 14, hut=True); arm(e, [(400, 800), (300, 880), (262, 950)], 84, mal(KLEID, .85)); e.s([(200, 1010), (214, 962), (306, 962), (320, 1010)], 16, TINTE); [finger(e, [(228 + i * 22, 950), (228 + i * 22, 984)], 24, HA["h"]) for i in range(4)]; kasten(e, 120, 1004, 400, 1160, (120, 62, 44)); kasten(e, 120, 1004, 400, 1026, (170, 96, 62)); kasten(e, 246, 1050, 276, 1080, GOLDG); L.append(e); return L
def s31():
    L = [pflaume(1.0, 63)]; tuerrahmen(L, (255, 214, 140), 850, 900, 120, 520); L.append(licht(800, 620, 620, (255, 206, 130), .6)); g = E(.5); f = form(850, 900, .46); g.f(f([(-60, -640), (-96, -600), (-70, -430), (-220, -20), (-226, 0), (226, 0), (220, -20), (70, -430), (96, -600), (60, -640)]), (84, 48, 100)); g.f(f(kreis(0, -730, 62, 76)), HAARA); g.f(f(kreis(0, -820, 46, 40)), HAARA); L.append(g)
    b = E(.6); kasten(b, -60, 900, 1140, 2000, (62, 40, 58)); L.append(b); e = E(1.0, mitte=(330, 1100), weg=wipp(.008, 2)); dosto(e, form(340, 600, 1.0), -1, "gross", "schmerz" if 0 else "ernst", 15); L.append(e); h = E(1.1, mitte=(500, 1100), weg=lambda t: (30 * weich(t / 1.2) + 5 * math.sin(t * 5), -20 * weich(t / 1.2), 1, 0, 1)); arm(h, [(420, 1260), (560, 1090), (680, 920)], 110, ROCK); h.s([(652, 960), (676, 926)], 116, FELLW, False, False); h.f(kreis(710, 876, 56, 52), HE["h"]); [finger(h, [(690 + i * 22, 860), (712 + i * 34, 776 + i * 16)], 32, HE["h"]) for i in range(4)]; L.append(h); return L
def s32():      # Herz hinter dem Rücken: von hinten gesehen als Herz in der Hand neben dem verlegenen Gesicht
    L = [flieder(.85, 65)]; L.append(licht(540, 460, 800, (255, 214, 190), .55)); e = E(1.0, mitte=(540, 1100), weg=wipp(.012, 3)); f = form(540, 520, 1.05); dosto(e, f, 1, "offen", "ernst", -14); [e.f(f(kreis(v * 74, 50, 28, 17)), (226, 104, 96)) for v in (-1, 1)]; L.append(e)
    s = E(1.03, weg=lambda t: (0, 90 * ((t * .8) % 1), 1, 0, 1)); [s.f([(x, y - 34), (x + 16, y + 6), (x, y + 24), (x - 16, y + 6)], (170, 214, 236)) for x, y in ((420, 430), (672, 400))]; L.append(s); h = E(1.1, mitte=(540, 960), weg=lambda t: (0, 0, 1 + .07 * abs(math.sin(t * 6)), 0, 1)); herzchen(h, 540, 960, 130); L.append(h); g = E(1.12)
    for v in (-1, 1): arm(g, [(540 + v * 420, 1290), (540 + v * 330, 1120), (540 + v * 190, 1010)], 110, ROCK); [finger(g, [(540 + v * 170, 930 + i * 40), (540 + v * 56, 930 + i * 38)], 40, HE["h"]) for i in range(4)]; g.f(kreis(540 + v * 172, 990, 50, 76), HE["h"])
    L.append(g); return L
def s33():
    L = [smaragd(1.05, 67)]; L.append(licht(540, 520, 800, (255, 226, 170), .5))
    for v, z, i in ((-1, "45", 0), (1, "20", 1)):
        x = 540 + v * 250; e = E(.9 + .01 * i, mitte=(x, 200), weg=lambda t, i=i: (0, 0, 1, .02 * math.sin(t * 2 + i), 1)); e.f(kreis(x, 480, 236, 310, 40), (110, 66, 40)); e.f(kreis(x, 480, 224, 298, 40), GOLDG); e.f(kreis(x, 480, 198, 270, 40), (120, 150, 156) if v < 0 else (214, 160, 200)); L.append(e); m = E(.95 + .01 * i, mitte=(x, 200), weg=lambda t, i=i: (0, 0, 1, .02 * math.sin(t * 2 + i), 1)); (dosto if v < 0 else anna)(m, form(x, 450, .62), 1, "offen", "ernst" if v < 0 else "froh"); mk = Image.new("L", m.im.size); ImageDraw.Draw(mk).polygon(m._x(kreis(x, 480, 198, 270, 60)), fill=255); m.im.putalpha(ImageChops.multiply(m.im.getchannel("A"), mk)); L.append(m)
        q = E(1.05 + .01 * i, mitte=(x, 960), weg=lambda t, i=i: (0, 0, .5 + .5 * weich((t - .2 - i * .5) / .25), 0, weich((t - .2 - i * .5) / .15))); q.f([(x - 170, 850), (x + 170, 850), (x + 170, 1070), (x - 170, 1070)], PAPIER, False); q.text((x, 954), z, FB(230), ZINN2 if v < 0 else KLEID); L.append(q)
    return L
def s34():      # die Maske
    L = [petrol(1.0, 69)]; L.append(licht(540, 480, 800, (255, 226, 170), .55)); e = E(1.0, mitte=(400, 1100), weg=wipp(.01, 2)); f = form(400, 600, 1.05); dosto(e, f, 1, "offen", "ernst", 16); L.append(e)
    m = E(1.1, mitte=(800, 1200), weg=lambda t: (60 - 60 * weich(t / .6), 0, 1, .1 - .1 * weich(t / .6) + .02 * math.sin(t * 3), 1)); g = form(800, 620, .95); m.s([(800, 760), (800, 1180)], 22, GOLDG, False, False); p = m.f(g(sp([(0, -190), (110, -170), (150, -60), (136, 70), (70, 180), (0, 214)])), (250, 244, 232)); m.in_(p, g([(40, -220), (60, 240), (260, 240), (260, -220)]), (198, 190, 196))
    for v in (-1, 1): m.f(g([(v * 24, -10), (v * 60, -50), (v * 100, -14), (v * 60, 4)]), TINTE); m.s(g([(v * 20, -76), (v * 64, -110), (v * 112, -78)]), 14, TINTE); m.f(g(kreis(v * 82, 50, 26, 18)), ROSE)
    m.s(g([(-60, 104), (0, 140), (60, 104)]), 22, ZINN); arm(m, [(960, 1330), (900, 1200), (810, 1090)], 110, ROCK); [finger(m, [(850, 1010 + i * 40), (770, 1010 + i * 40)], 40, HE["h"]) for i in range(4)]; L.append(m); return L
def barett(e, f, c=ZINN): s = f.s; p = e.f(f([(-150, -120), (-210, -200), (-130, -290), (40, -310), (180, -260), (190, -180), (130, -130), (0, -150)]), c); e.in_(p, f([(50, -330), (80, -100), (260, -100), (260, -330)]), mal(c, .55)); e.s(f([(-140, -126), (0, -156), (134, -134)]), 26 * s, mal(c, .7), True, False); e.s(f([(10, -300), (20, -346)]), 14 * s, c)
def maler(e, f, seite=1, augen="offen", mund="ernst", blickx=0): gewand(e, f, (120, 134, 150), seite, ZINN); kopf(e, f, HR, seite, augen, mund, blickx, .94, alt=True); g = (206, 200, 200); b = e.f(f([(-104, 40), (-60, 86), (0, 78), (60, 86), (104, 40), (100, 170), (50, 280), (0, 330), (-50, 280), (-100, 170)]), g); e.in_(b, f([(seite * 30, 0), (seite * 30, 360), (seite * 300, 360), (seite * 300, 0)]), mal(g, .6)); [e.s(f([(x, 130), (x * .7, 270)]), 6 * f.s, mal(g, .5)) for x in (-60, -30, 30, 60)]; e.s(f([(-36, 120), (0, 114), (36, 120)]), 12 * f.s, HR["l"]); [e.f(f([(v * 110, -110), (v * 146, -60), (v * 140, 30), (v * 108, 20)]), g if v != seite else mal(g, .6)) for v in (-1, 1)]; barett(e, f)
def s35():
    L = [lampe(.95, 71)]; L.append(licht(640, 460, 760, (255, 230, 170), .55)); s = E(.8); [s.s(p, 26, (120, 72, 48), False, False) for p in ([(560, 1220), (700, 120)], [(1060, 1220), (880, 120)])]; kasten(s, 560, 840, 1050, 872, (150, 92, 58)); kasten(s, 580, 210, 1030, 842, (110, 66, 46)); kasten(s, 594, 224, 1016, 828, (206, 220, 214)); anna(s, form(805, 490, .60), 1, "offen", "froh", 0, (226, 130, 130)); s.d.rectangle((0, 1656, W * 2, 1679), fill=(110, 66, 46, 255)); [kasten(s, a, 840, a + 0, 840, TINTE) for a in ()]; kasten(s, 560, 840, 1050, 872, (150, 92, 58)); s.d.rectangle((1100, 1744, W * 2, H * 2), fill=(0, 0, 0, 0)); [s.s(p, 26, (120, 72, 48), False, False) for p in ([(596, 872), (550, 1220)], [(1010, 872), (1060, 1220)])]; L.append(s)
    e = E(1.0, mitte=(280, 1100), weg=wipp(.01, 2)); maler(e, form(270, 560, .86), -1, "offen", "ernst", 14); L.append(e); h = E(1.1, weg=lambda t: (12 * math.sin(t * 4), 26 * math.sin(t * 3), 1, 0, 1)); h.s([(700, 660), (520, 860)], 18, (150, 92, 58), False, False); h.f([(690, 640), (724, 634), (730, 668), (700, 680)], ZINN); arm(h, [(260, 1230), (380, 1050), (500, 900)], 96, (120, 134, 150)); h.f(kreis(528, 866, 46), HR["h"]); [finger(h, [(520 + i * 12, 880 - i * 26), (580, 850 - i * 22)], 30, HR["h"]) for i in range(3)]; L.append(h); return L
def s36():      # Gänseblümchen
    L = [flieder(1.15, 73)]; L.append(licht(540, 460, 800, (255, 240, 200), .6)); e = E(1.0, mitte=(540, 900), weg=wipp(.03, 2)); e.s([(540, 520), (552, 760), (540, 1100)], 24, (76, 130, 70), True, False); [e.f(form(540, 460, 1, dreh=a)([(-6, -60), (-44, -170), (0, -250), (44, -170), (6, -60)]), (252, 248, 244) if i % 2 else (226, 214, 232)) for i, a in enumerate(np.arange(0, 6.28, .571)) if i not in (2, 5, 6)]; e.f(kreis(540, 460, 76), (244, 186, 60)); [e.f(kreis(540 + q * math.cos(q), 460 + q * math.sin(q), 6), (190, 120, 40)) for q in range(8, 62, 6)]
    [finger(e, [(690, 930 + i * 46), (530, 930 + i * 46)], 48, HE["h"]) for i in range(4)]; arm(e, [(960, 1330), (840, 1130), (740, 1010)], 140, ROCK); e.f(kreis(712, 1000, 66, 90), HE["h"]); L.append(e)
    for i, (x, y) in enumerate(((330, 330), (300, 700), (790, 560))): b = E(1.1 + .01 * i, mitte=(x, y), weg=lambda t, i=i: (40 * math.sin(t * 1.6 + i), 100 * max(0, t - i * .5), 1, .7 * math.sin(t * 1.4 + i), 1)); b.f(form(x, y, .9, dreh=1 + i * 2)([(-6, 90), (-44, -20), (0, -100), (44, -20), (6, 90)]), (252, 248, 244)); L.append(b)
    q = E(1.2); [q.text((x, y), "?", FB(g), KLEID, dreh=d) for x, y, g, d in ((190, 330, 220, 14), (900, 300, 260, -12))]; L.append(q); return L
def s37():      # Dostojewski mit dem Barett des Malers
    L = [grund((120, 54, 76), (40, 22, 44), 75, .36)]; L.append(licht(540, 420, 700, (255, 210, 140), .75)); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 1.8)); f = form(540, 470, 1.0); dosto(e, f, 1, "offen", "ernst"); L.append(e); b = E(1.05, mitte=(540, 300), weg=lambda t: (0, -150 * (1 - weich(t / .5)), 1, -.05, 1)); barett(b, f); L.append(b); return L
def s38():
    L = [flieder(1.0, 77)]; L.append(licht(540, 420, 760, (255, 224, 190), .7)); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, 1 + .02 * t, 0, 1)); anna(e, form(540, 480, 1.12), 1, "gross", "auf" if 0 else "ernst"); L.append(e); return L
def s39():
    L = [grund((250, 176, 140), (180, 78, 110), 79, .26)]; L.append(licht(540, 420, 860, (255, 236, 190), .7)); strahlen(L, 540, 420, (255, 190, 150), .1); paar(L, "froh", "froh", "offen", "zu", 0, 440); L.append(E(1.05)); h = L.pop()
    for i, (x, y, r) in enumerate(((540, 190, 60), (430, 110, 34), (660, 100, 40))): h = E(1.1 + .01 * i, mitte=(x, y), weg=lambda t, i=i: (12 * math.sin(t * 2 + i), 70 - 60 * weich((t - i * .3) / .8) - 12 * t, weich((t - i * .3) / .5) or .01, 0, 1)); herzchen(h, x, y, r); L.append(h)
    return L
def s40():      # Hände
    L = [grund((214, 96, 112), (92, 36, 74), 81, .3)]; L.append(licht(540, 460, 800, (255, 226, 180), .7)); h = E(.7, mitte=(540, 420), weg=lambda t: (0, 0, 1 + .06 * abs(math.sin(t * 4)), 0, 1)); herzchen(h, 540, 420, 330, (232, 72, 74)); L.append(h); e = E(1.0, mitte=(540, 640), weg=lambda t: (0, 0, 1, .01 * math.sin(t * 2), 1))
    arm(e, [(-80, 860), (170, 690), (360, 560)], 170, ROCK); e.s([(330, 580), (372, 552)], 178, FELLW, False, False); arm(e, [(1160, 860), (910, 690), (720, 560)], 140, KLEID); e.s([(750, 580), (712, 552)], 146, FELLW, False, False); e.f(kreis(470, 500, 104, 76), HE["h"]); [finger(e, [(690, 440 + i * 42), (520 - i * 6, 420 + i * 44)], 46, HA["h"]) for i in range(4)]; e.f(kreis(660, 510, 70, 84), HA["h"]); finger(e, [(440, 440), (580, 380)], 50, HE["h"]); L.append(e); return L
def s41():      # Hochzeit
    L = [grund((96, 128, 176), (214, 180, 206), 83, .3)]; L.append(licht(540, 420, 820, (255, 236, 200), .6)); b = E(.4); [(kasten(b, x - w, 760 - h, x + w, 1000, (232, 216, 206)), b.f(form(x, 760 - h, w / 100)([(-104, 4), (-120, -60), (-60, -130), (0, -230), (60, -130), (120, -60), (104, 4)]), c), b.s([(x, 760 - h - w * 2.2), (x, 760 - h - w * 3.1)], 9, GOLDG, False, False), b.s([(x - 20, 760 - h - w * 2.8), (x + 20, 760 - h - w * 2.8)], 9, GOLDG, False, False)) for x, w, h, c in ((180, 70, 200, (70, 128, 176)), (900, 70, 200, (70, 128, 176)), (540, 110, 420, GOLDG))]; feld(b, 960); L.append(b); paar(L, "froh", "froh", "offen", "offen", 8, 600, kleid=(246, 236, 240), schleier=True); return L
def s42():      # Märchenbuch bekommt Risse
    L = [pflaume(1.0, 85)]; L.append(licht(540, 520, 760, (255, 214, 160), .6)); e = E(1.0, mitte=(540, 700), weg=lambda t: (7 * math.sin(t * 34) * (.5 < t < .95), 0, 1, 0, 1)); c = (92, 40, 60); e.f([(70, 330), (1010, 330), (1010, 1020), (70, 1020)], c, False)
    for v in (-1, 1): e.f([(540, 380), (540 + v * 220, 330), (540 + v * 440, 350), (540 + v * 440, 970), (540 + v * 220, 960), (540, 1000)], PAPIER if v < 0 else mal(PAPIER, .86), False)
    f = form(320, 860, .8); K = (150, 120, 180); [(kasten(e, 320 + x - w, 860 - h, 320 + x + w, 860, mal(K, d)), e.f([(320 + x - w - 12, 860 - h), (320 + x, 860 - h - w * 2.6), (320 + x + w + 12, 860 - h)], ZINN, False)) for x, w, h, d in ((-110, 34, 230, .9), (110, 34, 230, .75), (0, 52, 310, 1.0))]; e.f(kreis(320, 860, 26, 60), TINTE); e.text((760, 480), "Es war", FK(92), TINTE); e.text((760, 580), "einmal …", FK(92), TINTE); boegen(e, 620, 700, 280, 60, 4, (120, 100, 110), 3, 6); L.append(e)
    r = E(1.05, weg=lambda t: (0, 0, 1, 0, 1 if t > .5 else 0)); r.s([(560, 300), (500, 440), (590, 560), (470, 700), (560, 840), (500, 1050)], 40, TINTE, False); [r.s(p, 20, TINTE, False) for p in ([(590, 560), (720, 640), (790, 620)], [(470, 700), (340, 660), (260, 730)], [(500, 440), (390, 400), (330, 440)])]; L.append(r); return L
def s43():
    L = [grund((150, 40, 44), (46, 16, 32), 87, .36)]; L.append(licht(540, 560, 800, (255, 190, 110), .5)); roulette(L, 540, 580, 400, 3.0); muenzfall(L, 120, 960, 9, 2, 1300); return L
def s44():      # verpfändetes Kleid
    L = [petrol(.85, 89)]; L.append(licht(540, 560, 780, (255, 220, 170), .6)); b = E(.5); b.s([(-60, 250), (1140, 250)], 20, (150, 92, 58), False, False); L.append(b); e = E(1.0, mitte=(540, 250), weg=wipp(.05, 3)); e.s([(540, 330), (540, 270), (560, 236), (530, 214)], 13, (180, 184, 196)); e.s([(370, 420), (540, 330), (710, 420)], 20, (150, 92, 58), True, False)
    p = e.f([(450, 380), (380, 420), (250, 640), (330, 700), (410, 580), (440, 720), (270, 1090), (810, 1090), (640, 720), (670, 580), (750, 700), (830, 640), (700, 420), (630, 380), (540, 440)], KLEID, False); e.in_(p, [(580, 300), (600, 720), (640, 1100), (900, 1100), (900, 300)], mal(KLEID, .58), False); [e.s([(540 + x * .3, 740), (540 + x, 1080)], 12, mal(KLEID, .45)) for x in (-170, -80, 20, 110, 190)]; e.s([(440, 716), (540, 734), (640, 716)], 28, FELLW, True, False); [e.f(kreis(540 + x, 430 + 16 * math.cos(x / 40), 18), FELLW) for x in range(-84, 90, 28)]; L.append(e)
    k = E(1.1, mitte=(700, 560), weg=wipp(.12, 4)); k.s([(690, 480), (740, 590)], 6, FELLW, False, False); f = form(770, 720, 1, dreh=.1); k.f(f([(-130, -80), (-90, -130), (130, -130), (130, 110), (-130, 110)]), (250, 214, 90), False); ft(k, f, 6, -40, "Zu", 84, ZINN2); ft(k, f, 6, 46, "verkaufen", 58, ZINN2); L.append(k); return L
def s45():      # Rouletterad wird vernagelt
    L = [smaragd(.7, 91)]; L.append(licht(540, 560, 760, (255, 220, 160), .45)); roulette(L, 540, 580, 380, .12)
    for i, (d, y, t0) in enumerate(((-.42, 0, .5), (.42, 0, 1.0), (0, 0, 1.6))):
        b = E(1.1 + .01 * i, mitte=(540, 580), weg=lambda t, t0=t0: (0, 0, 1 + 1.2 * (1 - weich((t - t0) / .2)), 0, weich((t - t0) / .1))); f = form(540, 580, 1, dreh=d); b.f(f([(-520, -58), (520, -58), (520, 62), (-520, 62)]), TINTE, False); p = b.f(f([(-512, -50), (512, -50), (512, 50), (-512, 50)]), (176, 116, 70), False); [b.s(f([(-480, k), (0, k + 8), (480, k)]), 6, (120, 74, 46)) for k in (-22, 14)]; [b.f(f(kreis(v * 460, 0, 16)), (90, 92, 104)) for v in (-1, 1)]
        if i == 2: ft(b, f, 0, -4, "SCHLUSS", 88, ZINN2)
        L.append(b)
    return L
def s46():      # Anna mit Rechnungsbuch
    L = [lampe(.9, 93)]; L.append(licht(540, 420, 780, (255, 232, 170), .55)); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 2)); anna(e, form(540, 440, .92), 1, "eng", "froh"); L.append(e); b = E(1.1, weg=lambda t: (0, 5 * math.sin(t * 3), 1, 0, 1)); [b.f([(540, 770), (540 + v * 330, 740), (540 + v * 350, 1080), (540, 1110)], c, False) for v, c in ((-1, PAPIER), (1, mal(PAPIER, .85)))]; b.s([(540, 768), (540, 1110)], 8, (120, 90, 90), False, False)
    [(b.s([(240, 810 + i * 56), (360, 814 + i * 56)], 8, TINTE), b.text((460, 812 + i * 56), z, FB(54), ZINN2)) for i, z in enumerate(("-300", "-120", "-80", "-45"))]; [(b.s([(580, 816 + i * 56), (640, 812 + i * 56)], 8, TINTE), b.text((735, 812 + i * 56), z, FB(54), (24, 110, 74))) for i, z in enumerate(("+90", "+150", "+260", "+400"))]; [finger(b, [(540 + v * 390, 920 + i * 42), (540 + v * 306, 910 + i * 42)], 42, HA["h"]) for v in (-1, 1) for i in range(3)]; L.append(b); return L
def s47():      # Buchverkauf
    L = [grund((112, 158, 178), (190, 150, 140), 95, .3)]; L.append(licht(540, 480, 780, (255, 232, 180), .55)); e = E(.95, mitte=(540, 1100), weg=wipp(.01, 3)); anna(e, form(540, 560, .8), 1, "offen", "lach"); L.append(e); m = E(1.05); [m.f([(60 + i * 160, 130), (220 + i * 160, 130), (220 + i * 160, 270), (140 + i * 160, 320), (60 + i * 160, 270)], ZINN if i % 2 else FELLW, False) for i in range(6)]; [kasten(m, x, 130, x + 28, 1200, (120, 72, 48)) for x in (60, 992)]
    kasten(m, 20, 900, 1060, 2000, (140, 84, 54)); kasten(m, 20, 900, 1060, 930, (190, 122, 78)); r = [(150, (122, 34, 40)), (250, (44, 98, 82)), (350, (52, 54, 84)), (730, (150, 92, 44)), (830, (112, 26, 44)), (930, (60, 84, 96))]; [stehbuch(m, x, 900, 150 + i % 3 * 16, c) for i, (x, c) in enumerate(r)]; m.text((540, 1010), "Dostojewski", FB(104), (255, 226, 150)); L.append(m); return L
def s48():      # aus dem Schuldenmeer gezogen
    L = [petrol(1.35, 97)]; L.append(licht(640, 300, 800, (255, 240, 190), .7)); b = E(.6); papiermeer(b, 760, 4, s=.8, col=(190, 184, 188)); L.append(b); e = E(.95, mitte=(420, 1000), weg=lambda t: (0, 150 * (1 - weich(t / 1.4)), 1, .02 * math.sin(t * 4), 1)); dosto(e, form(390, 620, .86), -1, "offen", "ernst", 14); arm(e, [(560, 960), (700, 760), (690, 520)], 100, ROCK); e.f(kreis(690, 460, 52, 58), HE["h"]); arm(e, [(1160, -60), (980, 170), (770, 380)], 100, KLEID); [finger(e, [(760, 400 + i * 34), (660, 430 + i * 32)], 38, HA["h"]) for i in range(4)]; e.f(kreis(752, 440, 44, 62), HA["h"]); L.append(e)
    v = E(1.1); papiermeer(v, 960, 9); [(brief(v, form(x, y, .62, dreh=d), 260, 170, 2), ft(v, form(x, y, .62, dreh=d), 0, 100, "Rechnung", 104, ZINN2)) for x, y, d in ((210, 1000, -.14), (800, 1020, .1))]; L.append(v); return L
def s49():      # heute: kurz vor Mitternacht am Laptop
    L = [grund((44, 52, 96), (22, 22, 44), 99, .36)]; L.append(licht(540, 700, 700, (150, 210, 255), .7)); b = E(.5); kasten(b, 330, 130, 750, 300, (20, 20, 30)); b.text((540, 210), "23:59", FB(150), (255, 92, 70)); L.append(b); e = E(1.0, mitte=(540, 1100), weg=lambda t: (4 * math.sin(t * 19), 0, 1, 0, 1)); f = form(540, 600, .94); hals(e, f, HE); gewand(e, f, (230, 150, 60), 1, (200, 120, 44)); kopf(e, f, HE, 1, "gross", "schmerz", 0, 1.0); e.f(f([(-120, -60), (-160, -170), (-110, -210), (-90, -260), (-30, -220), (20, -280), (50, -220), (120, -250), (120, -190), (166, -150), (120, -60), (90, -120), (0, -140), (-90, -120)]), (56, 40, 50), False); L.append(e)
    v = E(1.1); v.f([(-60, 1080), (1140, 1080), (1140, 2000), (-60, 2000)], (70, 50, 66), False); v.f([(270, 830), (810, 830), (850, 1090), (230, 1090)], (150, 158, 176), False); v.f(kreis(540, 960, 30), (220, 230, 240)); v.f([(200, 1086), (880, 1086), (900, 1114), (180, 1114)], (190, 198, 212), False); [(v.f([(x, 990), (x + 90, 990), (x + 80, 1090), (x + 10, 1090)], FELLW, False), v.s([(x + 86, 1010), (x + 122, 1034), (x + 80, 1064)], 13, FELLW)) for x in (60, 930)]; L.append(v); return L
def s50():
    L = [smaragd(1.15, 101)]; L.append(licht(540, 620, 860, (255, 224, 150), .65)); e = E(1.0, mitte=(540, 740), weg=wipp(.01, 2)); e.f([(270, 380), (810, 380), (810, 1160), (270, 1160)], TINTE, False); kasten(e, 294, 420, 786, 1120, (250, 196, 130)); L.append(e); m = E(1.02, mitte=(540, 740), weg=wipp(.01, 2)); dosto(m, form(420, 690, .56), -1, "offen", "ernst", 8); anna(m, form(664, 730, .52), 1, "offen", "froh", -8); a = np.zeros((H * 2, W * 2), np.uint8); a[840:2240, 588:1572] = 255; m.im.putalpha(ImageChops.multiply(m.im.getchannel("A"), Image.fromarray(a))); herzchen(m, 545, 490, 42); L.append(m)
    p = E(1.15, mitte=(800, 700), weg=lambda t: (-260 + 210 * t, 200 - 130 * t + 18 * math.sin(t * 4), 1, -.1, 1)); p.f([(660, 760), (960, 620), (800, 800)], (252, 248, 240), False); p.f([(800, 800), (960, 620), (740, 770), (748, 850)], (190, 196, 204), False); p.f([(660, 760), (960, 620), (740, 770)], (228, 230, 234), False); L.append(p); return L


PLAN = [("s01", None, "", ""), ("s02", "Fjodor Dostojewski muss", "gold", "schlag"), ("s03", "Im ersten Teil", "schnee", "tinte"), ("s05", "Siebzehn Jahre", "", "hart"), ("s06", "und diesmal", "staub", "hart"), ("s07", "Er ist spielsüchtig", "", "schlag"), ("s08", "Von einer Reise", "", "blende"), ("s09", "Ich setzte alle", "gold", "tinte"), ("s10", "und ich verlor", "", "hart"),
        ("s11", "Weil er dringend", "staub", "hart"), ("s12", "unterschreibt er", "staub", "hart"), ("s13", "Bis zum ersten", "", "hart"), ("s14", "Wenn nicht", "staub", "schlag"), ("s15", "was Dostojewski", "gold", "hart"), ("s16", "Dostojewski schiebt", "staub", "tinte"), ("s17", "denn er arbeitet", "", "hart"), ("s18", "Anfang Oktober", "", "hart"), ("s19", "Mit der Hand", "", "hart"), ("s20", "Also holt", "", "hart"),
        ("s21", "Am vierten", "gold", "blende"), ("s22", "Sie ist zwanzig", "gold", "hart"), ("s23", "das ist eine", "", "hart"), ("s24", "Tagsüber", "staub", "hart"), ("s25", "Das Thema", "", "hart"), ("s26", "Der Roman heißt", "gold", "schlag"), ("s27", "Sie schaffen", "gold", "hart"), ("s28", "Nach sechsundzwanzig", "staub", "hart"),
        ("s30", "Eigentlich", "staub", "tinte"), ("s31", "Aber Dostojewski", "", "hart"), ("s32", "Er traut", "", "hart"), ("s33", "denn er ist fast", "gold", "hart"), ("s34", "Deshalb tut", "", "hart"), ("s35", "Darin liebt", "staub", "blende"), ("s36", "Ob so ein", "", "hart"), ("s37", "Stell dir vor", "gold", "tinte"), ("s38", "Was würdest", "gold", "hart"), ("s39", "Ich würde antworten", "gold", "tinte"), ("s40", "und immer lieben", "gold", "hart"),
        ("s41", "Wenige Monate", "schnee", "blende"), ("s42", "Ein Märchen", "", "hart"), ("s43", "Er verspielt", "", "schlag"), ("s44", "sogar ihre", "staub", "hart"), ("s45", "Erst nach vier", "staub", "hart"), ("s46", "Anna nimmt", "gold", "hart"), ("s47", "verkauft seine", "", "hart"), ("s48", "bringt ihn", "", "hart"), ("s49", "Kennst du", "", "tinte"), ("s50", "Dann schick", "gold", "hart")]
ZITATE = [("Ich setzte alle", "alle weil", "Fjodor Dostojewski", "in einem Brief über das Kasino"), ("Stell dir vor", "antworten", "Fjodor Dostojewski zu Anna Snitkina", "nach ihren Erinnerungen, 1866"), ("Ich würde antworten", "werde", "Anna Snitkina zu Dostojewski", "nach ihren Erinnerungen, 1866")]
TITEL = ("s02", [("DOSTOJEWSKI", 206, "GARABD.TTF", 104, 6, False), ("TEIL 2", 304, "GARABD.TTF", 54, 9, True)]); SCHLUSS = [("Der Spieler", 180, "GARAIT.TTF", 100, 0, False), ("EIN ROMAN IN 26 TAGEN", 286, "GARABD.TTF", 52, 5, True)]
ZEITEN = {}; STOESSE = [("SPIELER_", 0, 0)][:0]; ERSETZEN = {}; STICH = (1.0, 1.0, .98)
