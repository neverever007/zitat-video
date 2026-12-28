"""Einsteins Gehirn, eine Spurensuche: Kreidetafelgrün, Apfelrot und Fünfzigerjahre-Creme. Eigene Figuren: Albert Einstein, Thomas Harvey (jung und alt), Reporter, Sohn, Enkelin; Gehirn im Einmachglas, Apfelweinkarton, Straßenkreuzer, Museum, Glasscheiben."""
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
def strahlen(L, x, y, c, v=.12): s = E(.4, mitte=(x, y), weg=lambda t: (0, 0, 1, v * t, 1)); [s.f([(x, y), (x + 1500 * math.cos(a), y + 1500 * math.sin(a)), (x + 1500 * math.cos(a + .2), y + 1500 * math.sin(a + .2))], c, False) for a in np.arange(0, 6.28, .4488)]; L.append(s)
def hand_offen(e, x, y, v=1, C=HE, aermel=ROCK, von=(0, 500), s=1.0):
    """Greifende Hand, Handmitte (x, y), Finger nach oben, Arm kommt von (x+von)"""
    arm(e, [(x + von[0], y + von[1]), (x + von[0] * .45, y + von[1] * .5), (x, y + 60 * s)], 120 * s, aermel); e.f(kreis(x, y + 26 * s, 66 * s, 70 * s), SCHWARZ); [finger(e, [(x + (i - 1.5) * 32 * s, y), (x + (i - 1.5) * 48 * s, y - (124 - abs(i - 1.4) * 18) * s)], 34 * s, C["h"]) for i in range(4)]; finger(e, [(x + v * 40 * s, y + 40 * s), (x + v * 116 * s, y - 20 * s)], 36 * s, C["h"]); e.f(kreis(x, y + 26 * s, 60 * s, 64 * s), C["h"])

# ── Farben und Orte dieser Folge ──
def neu(oben, unten, s=3, h=1.0, x=540, y=560, r=820, c=(255, 226, 170), k=.55): return [grund(mal(oben, h), mal(unten, h), s, .34), licht(x, y, r, c, k)]
kreide = lambda s=3, h=1.0, **a: neu((52, 118, 106), (16, 46, 50), s, h, **a)
creme = lambda s=5, h=1.0, **a: neu((236, 210, 160), (150, 104, 78), s, h, **a)
apfel = lambda s=7, h=1.0, **a: neu((206, 66, 54), (84, 22, 34), s, h, **a)
eis = lambda s=9, h=1.0, **a: neu((126, 186, 182), (34, 82, 98), s, h, **a)
indigo = lambda s=11, h=1.0, **a: neu((58, 66, 112), (24, 24, 46), s, h, **a)
rosig = lambda s=13, h=1.0, **a: neu((228, 160, 146), (118, 64, 84), s, h, **a)
ROT_, KITTEL, METALL = (200, 54, 46), (226, 232, 226), (150, 160, 168)
HIRNF, HIRND, SAFT, KART = (232, 190, 176), (150, 92, 98), (236, 190, 96), (196, 142, 88)
HEI = dict(h=(238, 204, 178), s=(178, 126, 112), t=(66, 42, 52), l=(168, 86, 84), b=(206, 200, 194))      # Einstein
HHA = dict(h=(234, 194, 166), s=(168, 112, 98), t=(50, 32, 42), l=(166, 78, 74), b=(70, 48, 40)); HHB = dict(HHA, b=(196, 190, 186))
SWEAT = (92, 104, 128)


def gehirn(e, f, col=HIRNF, dunkel=None):
    """Gehirn von der Seite, stilisiert, rund 400 breit"""
    d = dunkel or mal(col, .56); s = f.s
    e.f(f([(30, 70), (92, 70), (84, 190), (52, 196)]), mal(col, .74)); p = e.f(f(kreis(118, 106, 84, 52)), mal(col, .8)); [e.s(f([(48, 92 + i * 17), (118, 84 + i * 20), (190, 92 + i * 14)]), 5 * s, d) for i in range(4)]
    P = [(-198, 30), (-206, -44), (-172, -120), (-98, -168), (-10, -186), (90, -174), (168, -120), (208, -40), (196, 38), (130, 74), (50, 66), (-10, 96), (-90, 108), (-160, 86)]; e.f(f([(x * 1.035, y * 1.05) for x, y in P]), mal(col, .34)); p = e.f(f(P), col)
    e.in_(p, f([(90, -220), (110, -60), (60, 40), (90, 160), (300, 160), (300, -220)]), mal(col, .86))
    for q in ([(-196, 16), (-120, 26), (-40, -6), (40, -26), (96, -70)], [(-176, -90), (-130, -66), (-150, -20), (-100, -4)], [(-120, -150), (-84, -110), (-112, -72), (-66, -40), (-86, -10)], [(-40, -178), (-10, -132), (-46, -100), (-14, -62), (-30, -22)], [(40, -180), (56, -134), (18, -108), (48, -70), (30, -34)], [(110, -160), (100, -118), (136, -92), (110, -56), (150, -30)], [(196, -60), (160, -50), (170, -4), (128, 10), (140, 60)], [(90, -30), (74, 6), (104, 34), (80, 60)], [(30, -4), (10, 30), (40, 56)], [(-140, 46), (-100, 62), (-120, 94)], [(-70, 30), (-40, 52), (-66, 96)]): e.s(f(q), 11 * s, d); e.s(f([(x + 7, y + 7) for x, y in q]), 5 * s, mal(col, 1.12))


def glasform(b, h): return [(-b * .74, -h), (b * .74, -h), (b * .8, -h * .9), (b * .98, -h * .8), (b, -h * .66), (b, h * .92), (b * .92, h), (-b * .92, h), (-b, h * .92), (-b, -h * .66), (-b * .98, -h * .8), (-b * .8, -h * .9)]
def einmach(e, f, b=210, h=290, saft=SAFT, deckel=ROT_, etikett=None, g=60, voll=True, leer=False):
    """Einmachglas mit Schraubdeckel; das Gehirn kommt in der Mitte hinein"""
    s = f.s; e.f(f([(x * 1.05, y * 1.03) for x, y in glasform(b, h)]), (34, 44, 50), False); p = e.f(f(glasform(b, h)), (206, 224, 216), False); w = e.f(f([(-b * .95, -h * .6), (b * .95, -h * .6), (b * .95, h * .92), (b * .88, h * .97), (-b * .88, h * .97), (-b * .95, h * .92)]), saft, False)
    e.in_(w, f([(b * .5, -h), (b * .56, h * 2), (b * 3, h * 2), (b * 3, -h)]), mal(saft, .78), False); e.f(f(kreis(0, -h * .6, b * .95, 16)), mal(saft, 1.18))
    if not leer: gehirn(e, form(*f([(0, h * .06)])[0], s * b / 236), HIRNF)
    e.s(f([(-b * .8, -h * .62), (-b * .82, 0), (-b * .8, h * .7)]), 20 * s, (255, 250, 232)); e.s(f([(-b * .62, -h * .5), (-b * .64, -h * .1)]), 9 * s, (255, 250, 232)); e.s(f([(b * .84, -h * .5), (b * .86, h * .6)]), 9 * s, (255, 240, 206))
    if deckel: d = e.f(f([(-b * .84, -h * 1.24), (b * .84, -h * 1.24), (b * .88, -h * 1.2), (b * .88, -h * .97), (-b * .88, -h * .97), (-b * .88, -h * 1.2)]), deckel, False); e.in_(d, f([(b * .3, -h * 2), (b * 2, -h * 2), (b * 2, 0), (b * .3, 0)]), mal(deckel, .6), False); [e.s(f([(x * b, -h * 1.18), (x * b, -h * 1.0)]), 5 * s, mal(deckel, .5), False, False) for x in np.linspace(-.76, .76, 13)]
    if etikett: e.f(f([(-b * .8, h * .46), (b * .8, h * .46), (b * .8, h * .84), (-b * .8, h * .84)]), PAPIER, False); e.s(f([(-b * .75, h * .49), (b * .75, h * .49), (b * .75, h * .81), (-b * .75, h * .81), (-b * .75, h * .49)]), 4 * s, ROT_, False, False); ft(e, f, 0, h * .64, etikett, g, TINTE)


def apfelbild(e, f, c=ROT_): p = e.f(f([(0, -44), (44, -66), (84, -36), (80, 30), (44, 78), (0, 70), (-44, 78), (-80, 30), (-84, -36), (-44, -66)]), c); e.in_(p, f([(30, -90), (40, 90), (120, 90), (120, -90)]), mal(c, .66)); e.s(f([(0, -44), (6, -80), (22, -100)]), 12 * f.s, (92, 58, 40)); e.f(f([(16, -84), (50, -112), (86, -100), (56, -76)]), (84, 140, 70)); e.s(f([(-52, -26), (-58, 6)]), 12 * f.s, mal(c, 1.6))
def karton_h(e, f, b=350, h=250):
    e.f(f([(-b, -h), (-b + 56, -h - 90), (b - 56, -h - 90), (b, -h), (b, -h + 80), (-b, -h + 80)]), mal(KART, .34), False)
    for v in (-1, 1): e.f(f([(v * b, -h), (v * (b + 120), -h - 50), (v * (b + 66), -h - 136), (v * (b - 56), -h - 90)]), mal(KART, .95 if v < 0 else .62), False)
    e.f(f([(-b + 56, -h - 90), (b - 56, -h - 90), (b - 76, -h - 160), (-b + 76, -h - 160)]), mal(KART, .72), False)
def karton_v(e, f, b=350, h=250, text="APFELWEIN", g=100, frucht=True):
    p = e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), KART, False); e.in_(p, f([(b * .62, -h), (b, -h), (b, h), (b * .5, h)]), mal(KART, .7), False); e.f(f([(-b, -h), (b, -h), (b - 14, -h + 46), (-b + 14, -h + 46)]), mal(KART, 1.16), False); e.rillen(p, 0, 26 * f.s, 4 * f.s, mal(KART, .8), 1, .6, 3)
    if text: ft(e, f, 0, h * (.52 if frucht else .1), text, g, (110, 30, 32)); e.s(f([(-b * .82, h * .8), (b * .82, h * .8)]), 7 * f.s, (110, 30, 32), False, False)
    if frucht: [apfelbild(e, form(*f([(x, -h * .12)])[0], f.s * .82)) for x in (-150, 0, 150)]


def einstein(e, f, seite=1, augen="offen", mund="ernst", blickx=0, koerper=True):
    """Weiße Mähne, Schnauzbart, Pullover"""
    s = f.s; r = np.random.default_rng(5); W1, W2 = (238, 234, 226), (160, 156, 166)
    P = []
    for i, a in enumerate(np.linspace(-2.25, 2.25, 47)): q = (r.uniform(236, 296) if i % 2 else r.uniform(186, 214)) * (1 + .10 * abs(math.sin(a))); P.append((q * math.sin(a), -34 - q * math.cos(a) * .92))
    p = e.f(f(P + [(96, 120), (-96, 120)]), W1, False); e.in_(p, f([(seite * 60, -400), (seite * 90, 200), (seite * 500, 200), (seite * 500, -400)]), W2, False)
    for a in np.linspace(-2.1, 2.1, 38): k = 1.55 if r.random() < .3 else 1; e.s(f([(130 * math.sin(a), -30 - 150 * math.cos(a)), (190 * math.sin(a + .06), -34 - 196 * math.cos(a + .06)), (250 * math.sin(a + r.uniform(-.1, .14)), -34 - 236 * math.cos(a))]), 6 * s, mal(W2, .72 if a * seite > .3 else .95))
    if koerper: hals(e, f, HEI); gewand(e, f, SWEAT, seite, (232, 226, 210)); [e.s(f([(-260 + i * 36, 420 + 6 * math.sin(i)), (-262 + i * 36, 900)]), 6 * s, mal(SWEAT, .66)) for i in range(15)]
    kopf(e, f, HEI, seite, augen, mund if mund in ("auf",) else "ernst", blickx, 1.02, alt=True)
    for v in (-1, 1): c = W1 if v != seite else W2; e.s(f([(v * 14, -66 if augen != "eng" else -46), (v * 54, -88), (v * 106, -62)]), 24 * s, c); e.s(f([(v * 62, 36), (v * 78, 46), (v * 92, 36)]), 6 * s, HEI["s"]); e.s(f([(v * 44, 62), (v * 78, 92), (v * 84, 128)]), 7 * s, HEI["s"] if v != seite else HEI["t"])
    b = e.f(f([(0, 72), (44, 76), (84, 102), (96, 134), (56, 128), (18, 122), (0, 116), (-18, 122), (-56, 128), (-96, 134), (-84, 102), (-44, 76)]), (222, 216, 208)); e.in_(b, f([(seite * 26, 0), (seite * 200, 0), (seite * 200, 200), (seite * 26, 200)]), W2, False); [e.s(f([(x * .5, 82), (x, 122)]), 5 * s, (140, 134, 144)) for x in (-72, -48, -24, 0, 24, 48, 72)]
    if mund == "froh": e.s(f([(-52, 134), (0, 152), (52, 134)]), 9 * s, HEI["l"])
    e.f(f([(-96, -128), (-70, -186), (0, -206), (70, -186), (96, -128), (50, -152), (0, -160), (-50, -152)]), W1)


def brille(e, f, dx=50, r=44, col=TINTE, y=-12): [e.s(f([(v * dx + r * math.cos(a), y + r * .86 * math.sin(a)) for a in np.linspace(0, 6.4, 22)]), 9 * f.s, col, True, False) for v in (-1, 1)]; e.s(f([(-dx + r, y - 4), (0, y - 14), (dx - r, y - 4)]), 9 * f.s, col); [e.s(f([(v * (dx + r), y - 6), (v * 122, y - 14)]), 8 * f.s, col) for v in (-1, 1)]
def harvey(e, f, seite=1, augen="offen", mund="ernst", blickx=0, alt=False, koerper=True):
    """Pathologe: jung mit Kittel und dunklem Scheitel, alt mit grauem Haar und Strickjacke"""
    s = f.s; C = HHB if alt else HHA; hr = (204, 200, 196) if alt else (84, 56, 44)
    if koerper:
        hals(e, f, C); k = (146, 84, 62) if alt else KITTEL; gewand(e, f, k, seite, FELLW); e.f(f([(-60, 214), (60, 214), (34, 560), (-34, 560)]), FELLW, False); e.f(f([(-24, 262), (24, 262), (32, 520), (0, 560), (-32, 520)]), ROT_ if not alt else (52, 98, 92), False); e.f(f([(-28, 240), (28, 240), (18, 286), (-18, 286)]), mal(ROT_, .7) if not alt else (34, 66, 64), False)
        for v in (-1, 1): e.f(f([(v * 62, 200), (v * 150, 214), (v * 200, 330), (v * 150, 370), (v * 164, 410), (v * 30, 640)]), mal(k, 1.06 if v != seite else .62), False); e.s(f([(v * 164, 410), (v * 30, 640)]), 6 * s, mal(k, .36), False)
        if not alt: e.f(f([(-262, 470), (-130, 470), (-130, 600), (-262, 600)]), mal(KITTEL, .8), False); e.s(f([(-262, 472), (-130, 472)]), 8 * s, mal(KITTEL, .5), False, False); [e.s(f([(x, 430), (x, 520)]), 13 * s, c, False, False) for x, c in ((-230, ROT_), (-200, (50, 90, 130)))]
    kopf(e, f, C, seite, augen, mund, blickx, .95, alt=alt)
    p = e.f(f([(-108, -40), (-134, -110), (-104, -190), (-20, -222), (84, -206), (134, -140), (114, -40), (100, -110), (40, -146), (-50, -150), (-60, -168), (-96, -110)]), hr); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), mal(hr, .6), False); [e.s(f([(-50 + i * 14, -160 - i * 2), (0 + i * 20, -204 + i * 2), (70 + i * 14, -180 + i * 12)]), 5 * s, mal(hr, 1.5 if not alt else .7)) for i in range(4)]
    brille(e, f)
def reporter(e, f, seite=1, augen="offen", mund="froh", blickx=0):
    s = f.s; k = (190, 150, 96); hals(e, f, HR); gewand(e, f, k, seite, FELLW); [e.f(f([(v * 60, 190), (v * 170, 200), (v * 220, 330), (v * 40, 470)]), mal(k, 1.12 if v != seite else .6), False) for v in (-1, 1)]; e.f(f([(-24, 250), (24, 250), (30, 420), (-30, 420)]), (46, 92, 96), False); kopf(e, f, HR, seite, augen, mund, blickx, 1.0)
    for v in (-1, 1): e.f(f([(v * 104, -130), (v * 130, -110), (v * 128, 0), (v * 108, 10), (v * 106, -60)]), (72, 46, 38))
    p = e.f(f([(-120, -120), (-128, -230), (-80, -286), (0, -262), (80, -286), (128, -230), (120, -120)]), (104, 78, 62)); e.in_(p, f([(seite * 40, -320), (seite * 200, -320), (seite * 200, 0), (seite * 40, 0)]), (62, 44, 40), False); e.f(f([(-122, -170), (122, -170), (122, -124), (-122, -124)]), TINTE, False); e.f(f([(-210, -120), (0, -146), (210, -120), (150, -92), (0, -104), (-150, -92)]), (104, 78, 62)); g = form(*f([(74, -196)])[0], s, dreh=.14); e.f(g([(-62, -34), (62, -34), (62, 34), (-62, 34)]), PAPIER, False); ft(e, g, 0, -2, "PRESSE", 36, ROT_)
def sohn(e, f, seite=1, augen="eng", mund="ernst", blickx=0):
    mann(e, f, seite, augen, mund, blickx, (64, 70, 92), (146, 138, 134), HR); brille(e, f); [e.s(f([(v * 4, 84), (v * 40, 84), (v * 66, 104)]), 22 * f.s, (120, 112, 110)) for v in (-1, 1)]; e.f(f([(-22, 270), (22, 270), (30, 520), (0, 556), (-30, 520)]), ROT_, False)
def enkelin(e, f, seite=1, augen="offen", mund="ernst", blickx=0): mann(e, f, seite, augen, mund, blickx, (60, 128, 122), (150, 108, 84), dict(HR, b=(110, 76, 60)), "frau"); [e.f(f(kreis(v * 122, 66, 13)), ROT_) for v in (-1, 1)]; [e.f(f(kreis(x, 262 + 50 * math.cos(x / 75), 14)), (250, 238, 214)) for x in range(-90, 100, 30)]
def figur(e, x, y, s, farbe, haar=(70, 48, 42), hut_=False, blume=False):
    """Mensch von hinten, Füße bei y, rund 520 hoch"""
    f = form(x, y, s); [e.f(f([(v * 12, -200), (v * 64, -200), (v * 56, 0), (v * 14, 0)]), (44, 38, 52), False) for v in (-1, 1)]; p = e.f(f([(-40, -410), (-92, -380), (-104, -150), (104, -150), (92, -380), (40, -410)]), farbe); e.in_(p, f([(30, -500), (30, 0), (200, 0), (200, -500)]), mal(farbe, .62), False); e.f(f(kreis(0, -462, 50, 58)), haar); e.f(f([(-24, -420), (24, -420), (28, -396), (-28, -396)]), HR["s"], False)
    if hut_: e.f(f([(-84, -478), (0, -490), (84, -478), (0, -462)]), mal(farbe, .5)); e.f(f([(-50, -482), (-44, -540), (44, -540), (50, -482)]), mal(farbe, .5))
    if blume: e.s(f([(100, -260), (128, -380)]), 9 * s, (70, 130, 80)); [e.f(f(kreis(128 + 22 * math.cos(a), -396 + 22 * math.sin(a), 16)), (244, 214, 110)) for a in np.arange(5) * 1.257]; e.f(f(kreis(128, -396, 13)), ROT_)
def kniend(e, x, y, s, farbe, flip=False): f = form(x, y, s, flip); p = e.f(f([(-150, 0), (-160, -90), (-90, -170), (20, -150), (70, -90), (90, 0)]), farbe); e.in_(p, f([(-200, -60), (200, -40), (200, 20), (-200, 20)]), mal(farbe, .6)); e.f(f(kreis(98, -92, 42, 46)), (84, 56, 46)); e.s(f([(40, -100), (120, -20), (210, -14)]), 34 * s, farbe, True, False); e.f(f(kreis(216, -14, 20)), HR["h"])
def auto(L, x, y, s=1.0, col=(74, 150, 146), ladung=None, tiefe=1.0, fahrer=True, w=9):
    """Straßenkreuzer, fährt nach rechts, Räder bei y"""
    ruck = lambda t: (0, 4 * math.sin(t * 15), 1, .004 * math.sin(t * 7), 1); e = E(tiefe, mitte=(x, y), weg=ruck); f = form(x, y, s)
    e.f(f([(-236, -210), (-170, -340), (90, -340), (190, -210)]), mal(col, .5), False); e.f(f([(-206, -214), (-156, -322), (-40, -322), (-40, -214)]), (246, 224, 170), False); e.f(f([(-14, -214), (-14, -322), (82, -322), (162, -214)]), (246, 224, 170), False)
    if fahrer: e.f(f(kreis(62, -262, 34, 38)), HHA["h"]); e.f(f([(28, -266), (30, -306), (66, -316), (96, -296), (80, -286), (44, -284)]), (204, 200, 196) if fahrer == "alt" else (84, 56, 44)); e.f(f([(20, -214), (30, -236), (92, -236), (104, -214)]), KITTEL if fahrer != "alt" else (146, 84, 62), False)
    p = e.f(f([(-430, -70), (-440, -190), (-400, -226), (-240, -214), (200, -214), (380, -196), (430, -150), (436, -70)]), col); e.in_(p, f([(-500, -120), (500, -116), (500, 0), (-500, 0)]), mal(col, .64), False); e.s(f([(-420, -140), (420, -136)]), 11 * s, (236, 232, 220), False, False); e.f(f([(-440, -190), (-470, -236), (-370, -222)]), mal(col, .8), False); e.f(f(kreis(414, -164, 22, 24)), (255, 240, 180)); e.f(f(kreis(-430, -168, 13, 20)), ROT_); e.s(f([(-452, -78), (450, -78)]), 22 * s, METALL, True, False)
    if ladung: ladung(e, f)
    L.append(e)
    for a in (-272, 276): c = f([(a, -48)])[0]; r = E(tiefe + .02, mitte=tuple(c), weg=lambda t: (0, 0, 1, t * w, 1)); r.f(kreis(c[0], c[1], 66 * s), TINTE); r.f(kreis(c[0], c[1], 42 * s), (236, 232, 220)); r.f(kreis(c[0], c[1], 30 * s), METALL); [r.s([(c[0], c[1]), (c[0] + 40 * s * math.cos(q), c[1] + 40 * s * math.sin(q))], 7 * s, (80, 86, 96), False, False) for q in np.arange(4) * 1.571]; L.append(r)
def strasse(L, y=940, col=(196, 140, 86), asph=(66, 62, 74), v=520):
    b = E(.5); b.f([(-80, y - 120), (400, y - 136), (1160, y - 116), (1160, 2000), (-80, 2000)], col); kasten(b, -80, y - 40, 1160, y + 150, asph); L.append(b); m = E(.6, weg=lambda t: (-(t * v) % 260, 0, 1, 0, 1)); [kasten(m, x, y + 60, x + 140, y + 74, (240, 214, 130)) for x in range(-400, 1500, 260)]; L.append(m)
def studie(e, f, t="STUDIE", n=5, b=250, h=330): blatt(e, f, b, h); ft(e, f, 0, -h + 90, t, 92, ROT_); q = f([(-b + 50, -h + 190)])[0]; boegen(e, q[0], q[1], (2 * b - 100) * f.s, 58 * f.s, n, (62, 54, 74), 4, 6 * f.s)
def griff(e, x, y, v, C, aermel, s=1.0, n=4): arm(e, [(x - v * 420 * s, y + 420 * s), (x - v * 230 * s, y + 190 * s), (x - v * 60 * s, y + 20 * s)], 118 * s, aermel); e.f(kreis(x - v * 44 * s, y, 62 * s, 74 * s), SCHWARZ); e.f(kreis(x - v * 44 * s, y, 56 * s, 68 * s), C["h"]); [finger(e, [(x - v * 40 * s, y - 44 * s + i * 32 * s), (x + v * 44 * s, y - 50 * s + i * 34 * s)], 32 * s, C["h"]) for i in range(n)]
def kreuz(e, x, y, r, c=ROT_, w=44): [e.s([(x - r, y - v * r), (x + r, y + v * r)], w, c, False, False) for v in (-1, 1)]
def tafel_(L, x=540, y=430, b=430, h=270, tiefe=.5, formel=True):
    e = E(tiefe); kasten(e, x - b - 24, y - h - 24, x + b + 24, y + h + 24, (120, 76, 52)); kasten(e, x - b, y - h, x + b, y + h, (30, 66, 62)); L.append(e); r = np.random.default_rng(4); K_ = (206, 222, 210)
    if formel: e.text((x - b * .32, y - h * .4), "E = mc²", FK(130), K_); [e.s([(x - b * .8 + q * 70, y + h * k + 10 * math.sin(q * 2)) for q in range(int(r.uniform(5, 10)))], 7, mal(K_, .6), True, False) for k in (.1, .36, .62)]; e.s([(x + b * .5 + 60 * math.cos(a), y - h * .3 + 60 * math.sin(a)) for a in np.linspace(0, 6.4, 16)], 7, K_, True, False)


# ── Einstellungen ──
schwimm = lambda t: (6 * math.sin(t * 1.3), 9 * math.sin(t * 2), 1, .03 * math.sin(t * 1.6), 1)
def jar(L, x, y, s=1.0, tiefe=1.0, weg=None, **k): e = E(tiefe, mitte=(x, y), weg=weg); einmach(e, form(x, y, s), **dict(k, leer=True)); L.append(e); return L
def s01():
    L = apfel(3, 1.05, k=.7); strahlen(L, 540, 560, (226, 96, 66)); e = E(1.0, mitte=(540, 900), weg=wipp(.012, 3)); einmach(e, form(540, 620, 1.42), etikett="EINSTEIN", g=74); L.append(e); return L
def s02():
    L = kreide(5, 1.1, k=.7); f = form(540, 840, 1.12); h = E(.95); karton_h(h, f); L.append(h); e = E(.98, mitte=(540, 900), weg=lambda t: (0, 170 * weich((t - .5) / 1.7), 1, .02 * math.sin(t * 3), 1)); einmach(e, form(540, 440, .9)); L.append(e); v = E(1.03); karton_v(v, f); L.append(v); return L
def s03():
    L = kreide(7, .9, y=600); tafel_(L, 540, 520, 500, 330, .4, False); e = E(1.0, mitte=(540, 1100), weg=wipp(.007, 2)); einstein(e, form(540, 720, 1.12), 1, "offen", "froh"); L.append(e); return L
def grabstein(e, f, namen=True):
    p = e.f(f([(-210, 330), (-210, -140), (-150, -280), (0, -330), (150, -280), (210, -140), (210, 330)]), (176, 182, 178)); e.in_(p, f([(110, -400), (130, 400), (400, 400), (400, -400)]), (112, 118, 126), False); e.f(f([(-270, 330), (270, 330), (290, 400), (-290, 400)]), (120, 126, 132), False)
    if namen: ft(e, f, 0, -120, "ALBERT", 84, (52, 54, 66)); ft(e, f, 0, -20, "EINSTEIN", 84, (52, 54, 66)); e.s(f([(-90, 60), (90, 60)]), 7 * f.s, (52, 54, 66), False, False)
def s04():
    L = eis(9, .9); b = E(.6); b.f([(-80, 960), (540, 910), (1160, 960), (1160, 2000), (-80, 2000)], (66, 108, 82)); L.append(b); e = E(1.0); grabstein(e, form(540, 620)); L.append(e); k = E(1.1, mitte=(540, 600), weg=lambda t: (0, 0, 1 + .8 * (1 - weich((t - .2) / .2)), 0, weich((t - .2) / .08))); kreuz(k, 540, 600, 290, ROT_, 60); L.append(k); return L
def s05():
    L = eis(9, 1.05); b = E(.4); b.f([(-80, 800), (540, 700), (1160, 800), (1160, 2000), (-80, 2000)], (84, 132, 92)); b.f([(430, 760), (650, 760), (1000, 2000), (80, 2000)], (222, 196, 146), False); L.append(b); g = E(.6); grabstein(g, form(540, 500, .72)); L.append(g)
    e = E(1.0, weg=lambda t: (0, -10 * abs(math.sin(t * 5)) - 8 * t, 1, 0, 1)); [figur(e, x, y, s, c, h, u, bl) for x, y, s, c, h, u, bl in ((400, 960, .56, (70, 90, 130), (70, 48, 42), True, False), (690, 960, .56, (160, 70, 74), (180, 130, 80), False, True), (270, 1080, .78, (214, 160, 80), (50, 38, 38), False, True), (820, 1090, .8, (60, 116, 108), (120, 80, 56), True, False), (540, 1160, .86, (120, 84, 120), (206, 200, 196), False, True), (90, 1180, .95, (170, 76, 66), (70, 48, 42), True, True), (1000, 1190, .95, (84, 92, 120), (90, 60, 46), False, True))]; L.append(e); return L
def s06():
    L = creme(15, .9); b = E(.5); [kasten(b, x, 180, x + 48, 560, c) for x, c in zip(range(60, 1020, 58), [(122, 48, 48), (48, 96, 92), (196, 140, 70), (72, 74, 108)] * 5)]; kasten(b, 0, 560, 1080, 590, (108, 68, 48)); L.append(b)
    e = E(.95, mitte=(330, 1100), weg=wipp(.008, 2)); einstein(e, form(330, 640, .86), -1, "offen", "auf", 13); L.append(e); m = E(1.0, mitte=(800, 1100), weg=wipp(.01, 2.4, 1)); f = form(800, 730, .78); mann(m, f, 1, "offen", "ernst", -13, (110, 74, 62), (52, 36, 36)); brille(m, f); g = form(760, 1000, .5, dreh=-.1); studie(m, g, "Notiz", 4); L.append(m); return L
def s07():      # Urne in Flammen
    L = indigo(17, 1.0, x=540, y=560, c=(255, 150, 70), k=.8)
    for j, (s, c) in enumerate(((1.35, (214, 78, 36)), (1.05, (248, 150, 50)), (.72, (255, 224, 130)))): e = E(.9 + .02 * j, mitte=(540, 860), weg=lambda t, j=j: (9 * math.sin(t * (6 + j)), 0, 1 + .05 * math.sin(t * (9 + 2 * j)), .03 * math.sin(t * (7 + j)), 1)); e.f(form(540, 860, s)([(-210, 0), (-250, -170), (-170, -300), (-150, -410), (-70, -330), (0, -540), (60, -360), (140, -450), (170, -290), (250, -180), (210, 0), (0, 60)]), c); L.append(e)
    return L
def s08():
    L = apfel(19, .95, k=.75, y=430); strahlen(L, 540, 400, (222, 96, 62)); e = E(1.0, mitte=(540, 260), weg=lambda t: (0, 10 * math.sin(t * 2.2), 1, .05 * math.sin(t * 1.6), 1)); [e.f(kreis(x, y, 66), c) for x, y, c in ((300, 210, KNOCHEN), (300, 310, KNOCHEN), (780, 210, KNOCHEN), (780, 310, KNOCHEN2))]; e.f([(300, 222), (780, 222), (780, 298), (300, 298)], KNOCHEN, False); e.f([(300, 272), (780, 272), (780, 298), (300, 298)], KNOCHEN2, False); L.append(e)
    b = E(.8); kasten(b, -80, 690, 1160, 2000, (112, 40, 42)); b.f([(420, 400), (660, 400), (690, 720), (390, 720)], (238, 206, 140), False); b.f([(590, 400), (660, 400), (690, 720), (600, 720)], (170, 120, 80), False); kasten(b, 390, 380, 690, 420, (250, 224, 170)); L.append(b)
    for v, x, c in ((False, 200, (70, 100, 150)), (True, 880, (84, 150, 120))): k = E(1.05, mitte=(x, 900), weg=lambda t, x=x: (0, 14 * math.sin(t * 3 + x), 1, 0, 1)); kniend(k, x, 715, 1.0, c, v); L.append(k)
    return L
def s09():
    L = creme(21, .85); e = E(1.0, mitte=(540, 300), weg=wipp(.014, 2.6)); f = form(540, 620); [e.f(f([(-330 + i * 8, -350 + i * 8), (330 + i * 8, -350 + i * 8), (330 + i * 8, 360 + i * 8), (-330 + i * 8, 360 + i * 8)]), mal(PAPIER, .5 + .08 * (i % 2)), False) for i in (3, 2, 1)]; kasten(e, 210, 260, 870, 980, PAPIER); kasten(e, 210, 260, 870, 420, (52, 98, 92)); e.text((540, 338), "APRIL", FB(116), PAPIER); e.text((540, 630), "18", FB(380), TINTE); e.text((540, 890), "1955", FB(100), ROT_); L.append(e); return L
def s10():      # leerer Stuhl vor der Tafel, Geige
    L = indigo(23, 1.15, x=540, y=460, c=(255, 214, 150)); tafel_(L, 540, 400, 440, 240, .5); b = E(.7); kasten(b, -80, 1010, 1160, 2000, (74, 48, 48)); L.append(b)
    e = E(1.0); H_ = (150, 92, 58); e.f([(370, 560), (560, 560), (560, 800), (370, 800)], H_, False); e.f([(394, 584), (536, 584), (536, 780), (394, 780)], (170, 60, 54), False); e.f([(350, 800), (610, 800), (630, 850), (340, 850)], (190, 76, 62), False); [kasten(e, x, 850, x + 26, 1060, H_) for x in (356, 588)]
    e.f([(690, 1050), (680, 900), (712, 840), (690, 780), (740, 740), (800, 780), (778, 840), (812, 900), (800, 1050), (746, 1080)], (186, 98, 50)); e.s([(746, 770), (746, 470)], 24, TINTE, False, False); e.f(kreis(746, 470, 22), (120, 66, 44)); [e.s([(740 + i * 6, 490), (740 + i * 6, 1010)], 2.5, (240, 230, 210), False, False) for i in range(3)]; e.s([(716, 890), (722, 930), (714, 950)], 7, TINTE); e.s([(778, 890), (772, 930), (780, 950)], 7, TINTE); L.append(e); return L
def urne(e, f): p = e.f(f([(-90, -210), (90, -210), (80, -170), (170, -90), (160, 60), (80, 170), (90, 210), (-90, 210), (-80, 170), (-160, 60), (-170, -90), (-80, -170)]), (74, 150, 146)); e.in_(p, f([(50, -300), (70, 300), (300, 300), (300, -300)]), (36, 82, 88), False); e.s(f([(-160, -60), (0, -40), (160, -60)]), 16 * f.s, GOLDG, True, False); e.s(f([(-156, 40), (0, 62), (156, 40)]), 16 * f.s, GOLDG, True, False)
def s11():
    L = indigo(25, 1.0, c=(255, 190, 110), k=.7); b = E(.6); kasten(b, -80, 940, 1160, 2000, (92, 54, 50)); kasten(b, -80, 940, 1160, 962, (150, 90, 66)); L.append(b); e = E(1.0); f = form(540, 690, 1.15); urne(e, f); e.f(f([(-104, -236), (104, -236), (96, -206), (-96, -206)]), GOLDG, False); e.f(f([(-70, -236), (0, -290), (70, -236)]), (74, 150, 146)); e.f(f(kreis(0, -292, 18)), GOLDG); L.append(e)
    for x in (190, 890): k = E(1.05); li = E(1.1, True, flacker=.3); kerze(k, li, x, 740, 200, 40, .5, 420); L += [k, li]
    return L
def s12():      # Asche in den Wind
    L = rosig(27, 1.0, x=740, y=420, k=.7); s = E(.3); s.f(kreis(780, 440, 120, n=36), (255, 226, 160)); L.append(s); w = E(.5, weg=lambda t: (24 * math.sin(t), 0, 1, 0, 1)); w.f([(-120, 860), (1200, 850), (1200, 2000), (-120, 2000)], (62, 88, 122)); [w.s([(x, y), (x + 60, y - 8), (x + 130, y)], 9, (240, 180, 160)) for x, y in ((620, 890), (760, 930), (680, 980), (120, 940), (300, 1000), (880, 1010))]; L.append(w)
    r = np.random.default_rng(3)
    for j in range(3):
        a = E(1.0 + j * .02, mitte=(420, 560), weg=lambda t, j=j: ((t * 260 + j * 230) % 700, 50 * math.sin(t * 2 + j) + .18 * ((t * 260 + j * 230) % 700), 1 + .0012 * ((t * 260 + j * 230) % 700), 0, min(1, (700 - (t * 260 + j * 230) % 700) / 200)))
        [a.f(kreis(400 + r.normal(0, 80), 580 + r.normal(0, 60), r.uniform(4, 15)), mal((110, 102, 116), r.uniform(.7, 1.6))) for _ in range(60)]; L.append(a)
    e = E(1.05, mitte=(200, 560), weg=wipp(.03, 3)); urne(e, form(270, 540, .95, dreh=1.75)); arm(e, [(-160, 940), (40, 800), (190, 640)], 130, (52, 50, 72)); [finger(e, [(170 + i * 38, 660 - i * 4), (190 + i * 38, 560 - i * 4)], 36, HR["h"]) for i in range(4)]; L.append(e); q = E(1.1, mitte=(860, 200), weg=wipp(.06, 3)); q.text((860, 210), "?", FB(240), TINTE); L.append(q); return L
def s13():      # Umriss mit fehlendem Gehirn
    L = apfel(29, .9, k=.75); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); f = form(540, 640, 1.5); r = np.random.default_rng(5); P = []
    for i, a in enumerate(np.linspace(-2.25, 2.25, 47)): q = (r.uniform(226, 272) if i % 2 else r.uniform(186, 214)); P.append((q * math.sin(a), -34 - q * math.cos(a) * .92))
    e.f(f([(-300, 600), (-290, 330), (-150, 240), (-60, 200), (-70, 100), (70, 100), (60, 200), (150, 240), (290, 330), (300, 600)]), RISS); e.f(f(P + [(110, 110), (0, 190), (-110, 110)]), RISS, False); L.append(e)
    d = E(1.02, mitte=(540, 560), weg=lambda t: (0, 0, 1 + .03 * math.sin(t * 5), 0, 1)); K_ = kurve([(-198, 30), (-206, -44), (-172, -120), (-98, -168), (-10, -186), (90, -174), (168, -120), (208, -40), (196, 38), (130, 74), (50, 76), (-10, 96), (-90, 108), (-160, 86)]); g = form(540, 580, 1.08); [d.s(g(K_[i:i + 7]), 13, (255, 236, 180), False, False) for i in range(0, len(K_) - 4, 12)]; d.text((540, 540), "?", FB(230), (255, 236, 180)); L.append(d); return L
def flur(L):
    b = E(.4); kasten(b, 0, 960, 1080, 2000, (110, 142, 136)); [b.f([(x, 960), (x + 90, 960), (x * 1.5 - 270 + 130, 2000), (x * 1.5 - 270, 2000)], (76, 104, 104), False) for x in range(0, 1080, 180)]; kasten(b, 0, 640, 1080, 664, (76, 128, 122)); [(kasten(b, x, 330, x + 230, 960, (222, 214, 190)), kasten(b, x + 14, 344, x + 216, 960, (178, 116, 78)), kasten(b, x + 56, 400, x + 174, 540, (238, 236, 210))) for x in (50, 800)]; b.f(kreis(540, 210, 60), FELLW); kasten(b, 522, 168, 558, 252, ROT_); kasten(b, 498, 192, 582, 228, ROT_); L.append(b)
def s14():
    L = eis(31, 1.1); flur(L); e = E(1.0, mitte=(540, 1100), weg=wipp(.007, 2)); harvey(e, form(540, 640, 1.12), 1, "offen", "ernst"); g = form(700, 1040, .46, dreh=.06); studie(e, g, "Akte", 5); L.append(e); return L
def s15():      # Tuch und Zettel am Zeh
    L = kreide(33, .95, y=420, k=.75); l = E(.6); l.s([(540, -40), (540, 170)], 14, TINTE, False, False); l.f([(420, 260), (470, 170), (610, 170), (660, 260)], METALL, False); l.f(kreis(540, 262, 120, 24), (255, 246, 200)); L.append(l); s_ = E(.7, True); s_.strahl([(440, 260), (640, 260), (960, 1000), (120, 1000)], (255, 236, 180), .45); L.append(s_)
    e = E(1.0); p = e.f([(130, 940), (150, 780), (270, 640), (420, 620), (480, 800), (600, 800), (660, 620), (810, 640), (930, 780), (950, 940)], (232, 232, 222)); e.in_(p, [(700, 560), (760, 980), (1000, 980), (1000, 560)], (168, 176, 178), False); [e.s([(x, 760), (x + 14, 860), (x - 6, 930)], 9, (176, 182, 182)) for x in (240, 340, 480, 610, 760, 860)]
    for v in (-1, 1):
        x = 540 + v * 170; S_ = (232, 204, 184); p = e.f([(x + v * a, y) for a, y in ((-70, 480), (0, 458), (74, 490), (88, 570), (70, 680), (58, 800), (-52, 800), (-62, 680), (-84, 570))], TINTE); p = e.f([(x + v * a, y) for a, y in ((-62, 488), (0, 468), (66, 498), (78, 570), (60, 680), (50, 800), (-44, 800), (-52, 680), (-74, 570))], S_); e.s([(x - v * 40, 590), (x, 612), (x + v * 48, 594)], 9, mal(S_, .72)); e.s([(x + v * 30, 640), (x + v * 22, 700), (x + v * 30, 750)], 8, mal(S_, .72))
        for i, (a, y, q) in enumerate(((-58, 424, 36), (-6, 418, 25), (32, 430, 22), (62, 448, 19), (86, 472, 17))): e.f(kreis(x + v * a, y, q + 5, q * 1.25 + 5), TINTE); e.f(kreis(x + v * a, y, q, q * 1.25), S_)
        e.f([(x - 118, 800), (x - 96, 730), (x, 706), (x + 96, 730), (x + 118, 800)], (232, 232, 222))
    kasten(e, 90, 930, 990, 990, METALL); kasten(e, 90, 970, 990, 990, (90, 98, 108)); L.append(e); z = E(1.08, mitte=(470, 540), weg=wipp(.07, 2.6)); z.s([(428, 460), (500, 500), (540, 560)], 8, TINTE); z.f([(480, 560), (600, 560), (600, 740), (480, 740)], TINTE, False); z.f([(486, 566), (594, 566), (594, 734), (486, 734)], PAPIER, False); z.text((540, 640), "?", FB(120), ROT_); L.append(z); return L
def s16():
    L = creme(35, .95); e = E(1.0); f = form(500, 640, 1, dreh=-.03); blatt(e, f, 370, 440); ft(e, f, 0, -330, "Todesursache", 112, TINTE); [e.s(f([(-290, y), (290, y)]), 6, (120, 108, 116), False, False) for y in (-160, -60, 40, 140, 240)]; e.s(f([(-280, -186), (-200, -200), (-120, -180), (-40, -200), (60, -184)]), 9, (50, 70, 130), True, False); L.append(e)
    g = E(1.1, mitte=(640, 640), weg=lambda t: (120 * math.sin(t * 1.6) - 60, 50 * math.cos(t * 1.6), 1, 0, 1)); g.s([(720, 740), (880, 940)], 54, (120, 60, 46), False, False); g.s([(640 + 130 * math.cos(a), 640 + 130 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 34, METALL, True, False); g.s([(570, 590), (600, 556), (640, 546)], 14, (255, 255, 250)); finger(g, [(900, 860), (800, 820)], 44, HHA["h"]); finger(g, [(930, 910), (830, 880)], 44, HHA["h"]); arm(g, [(1200, 1180), (1060, 1040), (920, 920)], 130, KITTEL); L.append(g); return L
def s17():
    L = kreide(37, 1.05, y=480, k=.8); strahlen(L, 540, 480, (70, 146, 126)); e = E(1.0, mitte=(540, 480), weg=lambda t: (0, 60 * (1 - weich(t / 1.4)), 1, 0, 1)); gehirn(e, form(540, 480, 1.5)); GU = dict(h=(238, 226, 178)); [griff(e, 540 + v * 235, 640, -v, GU, KITTEL, 1.2) for v in (-1, 1)]; L.append(e); return L
def s18():
    L = indigo(39, 1.1); e = E(1.0, mitte=(540, 1100), weg=lambda t: (10 * math.sin(t * 2), 0, 1, 0, 1)); harvey(e, form(540, 500, 1.1), 1, "offen", "froh", 15); L.append(e); g = E(1.05); einmach(g, form(540, 960, .62)); [griff(g, 540 + v * 110, 990, -v, HHA, KITTEL, 1.0) for v in (-1, 1)]; L.append(g); return L
def s19():
    L = apfel(41, .9); e = E(1.0, mitte=(540, 620), weg=wipp(.008, 2)); f = form(540, 620); blatt(e, f, 370, 430); ft(e, f, 0, -310, "Erlaubnis", 130, TINTE, 0, FK); q = f([(-290, -200)])[0]; boegen(e, q[0], q[1], 580, 70, 4, (150, 138, 140), 4, 6); ft(e, f, -250, 236, "×", 100, ROT_); e.s(f([(-210, 262), (290, 262)]), 8, TINTE, False, False); ft(e, f, 40, 330, "Unterschrift", 64, (120, 108, 116)); L.append(e); k = E(1.05, mitte=(600, 800), weg=lambda t: (0, 0, 1, 0, .5 + .5 * math.sin(t * 7))); k.text((600, 800), "?", FB(180), ROT_); L.append(k); return L
def s20():
    L = eis(43, .95); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -16 * weich(math.sin(t * 3)), 1, 0, 1)); harvey(e, form(540, 560, 1.12), 1, "offen", "ernst"); [hand_offen(e, 540 + v * 370, 800, -v, HHA, KITTEL, (-v * 120, 430), 1.0) for v in (-1, 1)]; L.append(e); return L
def s21():
    L = eis(45, .8, y=460); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); harvey(e, form(540, 470, 1.35), 1, "offen", "ernst"); L.append(e); return L
def mikroskop(e, f, c=(52, 56, 70)):
    s = f.s; e.f(f([(-200, 330), (200, 330), (180, 270), (-150, 270)]), c, False); e.s(f([(120, 280), (190, 100), (130, -150), (-50, -170)]), 74 * s, c, True, False); e.f(f([(-190, 110), (110, 110), (110, 150), (-190, 150)]), mal(c, 1.5), False); g = form(*f([(-60, -120)])[0], s, dreh=-.32); e.f(g([(-52, -200), (52, -200), (52, 120), (-52, 120)]), METALL, False); e.f(g([(14, -200), (52, -200), (52, 120), (14, 120)]), mal(METALL, .6), False); e.f(g([(-66, -260), (66, -260), (58, -196), (-58, -196)]), c, False); e.f(g([(-34, 120), (34, 120), (22, 190), (-22, 190)]), GOLDG, False); e.f(f(kreis(168, 60, 44)), GOLDG); e.f(f(kreis(168, 60, 26)), mal(GOLDG, .6))
def s22():
    L = kreide(47, .95, x=420, y=460, k=.8); e = E(1.0); mikroskop(e, form(600, 540, 1.05)); w = form(480, 640, 1); e.f(w([(-60, -4), (90, -4), (90, 10), (-60, 10)]), (214, 240, 236), False); kasten(e, 470, 606, 520, 640, HIRNF); L.append(e)
    b = E(1.05, mitte=(250, 330), weg=schwimm); gehirn(b, form(270, 330, .8)); L.append(b); return L
def s23():      # Zeitung, darüber erschrockene Augen
    L = rosig(49, .95); a = E(.9, mitte=(540, 700), weg=lambda t: (4 * math.sin(t * 22) * (t < 1), 0, 1, 0, 1)); mann(a, form(330, 430, .82), -1, "gross", "auf", 0, (74, 90, 120), (146, 138, 134)); mann(a, form(750, 440, .8), 1, "gross", "auf", 0, (150, 70, 80), (130, 82, 56), HR, "frau"); L.append(a)
    e = E(1.05, mitte=(540, 1000), weg=wipp(.012, 5)); f = form(540, 900, .98, dreh=-.02); e.f(f([(-370, -200), (0, -180), (370, -200), (370, 420), (-370, 420)]), (232, 222, 200), False); e.s(f([(0, -180), (0, 400)]), 6, (170, 156, 140), False, False); ft(e, f, -186, -128, "Einsteins", 78); ft(e, f, 186, -128, "Gehirn", 78); gehirn(e, form(*f([(-186, 40)])[0], .62), (190, 180, 172)); [e.s(f([(50, y), (320, y)]), 9, (130, 120, 116), False, False) for y in range(-50, 160, 34)]
    for v in (-1, 1): [finger(e, [f([(v * 420, -20 + i * 40)])[0], f([(v * 330, -30 + i * 40)])[0]], 36, HR["h"]) for i in range(4)]
    L.append(e); return L
def s24():
    L = kreide(51, .95); e = E(1.0, mitte=(540, 1100), weg=wipp(.007, 2)); sohn(e, form(480, 600, 1.14), 1, "eng", "ernst"); L.append(e); h = E(1.08, mitte=(860, 1000), weg=lambda t: (0, 0, 1, .07 * math.sin(t * 6), 1)); arm(h, [(1000, 1500), (930, 1200), (870, 960)], 130, (64, 70, 92)); h.f(kreis(868, 880, 84, 88), SCHWARZ); finger(h, [(812, 870), (806, 740), (802, 610)], 40, HR["h"]); h.f(kreis(868, 884, 76, 80), HR["h"]); [finger(h, [(860 + i * 36, 820 + i * 8), (858 + i * 36, 880 + i * 6)], 34, HR["h"]) for i in range(3)]; finger(h, [(800, 920), (850, 912), (900, 900)], 34, HR["h"]); L.append(h); return L
def s25():
    L = eis(53, 1.0, y=420, k=.75); b = E(.7); kasten(b, 200, 800, 880, 870, (120, 74, 52)); kasten(b, 250, 870, 830, 2000, (92, 56, 46)); L.append(b); g = E(.95, mitte=(540, 520), weg=schwimm); gehirn(g, form(540, 560, 1.1)); L.append(g); e = E(1.0); e.s([(270, 800), (270, 420), (340, 250), (540, 180), (740, 250), (810, 420), (810, 800)], 16, (236, 250, 244), True, False); e.f(kreis(540, 170, 26), GOLDG); e.s([(320, 700), (322, 440), (380, 310)], 18, (250, 255, 250)); L.append(e)
    s_ = E(1.05, mitte=(540, 930), weg=lambda t: (0, 0, 1 + .3 * (1 - weich((t - .5) / .25)), 0, weich((t - .5) / .1))); kasten(s_, 214, 860, 866, 1080, TINTE); kasten(s_, 224, 870, 856, 1070, PAPIER); s_.text((540, 924), "NUR FÜR DIE", FB(74), TINTE); s_.text((540, 1012), "WISSENSCHAFT", FB(80), ROT_); L.append(s_); return L
def wuerfel(e, x, y, a, c): e.f([(x - a, y - a), (x + a, y - a), (x + a, y + a), (x - a, y + a)], c, False); e.f([(x - a, y - a), (x - a * .4, y - a * 1.6), (x + a * 1.6, y - a * 1.6), (x + a, y - a)], mal(c, 1.12), False); e.f([(x + a, y - a), (x + a * 1.6, y - a * 1.6), (x + a * 1.6, y + a * .4), (x + a, y + a)], mal(c, .6), False); e.s([(x - a * .7, y - a * .3), (x - a * .2, y - a * .5), (x, y + a * .1), (x + a * .3, y + a * .3), (x + a * .7, y)], a * .2, mal(c, .62)); e.s([(x - a * .6, y + a * .5), (x - a * .3, y + a * .4), (x - a * .1, y + a * .75)], a * .17, mal(c, .62))
def s26():
    L = apfel(55, .95, y=520, k=.7); P = kurve([(-198, 30), (-206, -44), (-172, -120), (-98, -168), (-10, -186), (90, -174), (168, -120), (208, -40), (196, 38), (150, 130), (50, 120), (-10, 96), (-90, 108), (-160, 86)]).astype(np.float32); r = np.random.default_rng(2); Q = [(x, y) for y in range(-170, 130, 40) for x in range(-190, 200, 40) if cv2.pointPolygonTest(P.reshape(-1, 1, 2), (float(x), float(y)), False) > 0]
    for j in range(4):
        e = E(1.0 + .01 * j, mitte=(540, 560), weg=lambda t, j=j: (0, 0, .78 + (.42 + .05 * j) * weich((t - .3) / 1.4), 0, 1))
        for i, (x, y) in enumerate(Q):
            if i % 4 == j: wuerfel(e, 530 + x * 1.75, 590 + y * 1.75, 24, mal(HIRNF, r.uniform(.84, 1.04)))
        L.append(e)
    z = E(1.1, mitte=(540, 990), weg=lambda t: (0, 0, 1, 0, weich((t - 1.4) / .3))); z.text((540, 1010), "rund 240 Würfel", FB(108), (255, 236, 180)); L.append(z); return L
def s27():      # Päckchen fliegen
    L = eis(57, 1.05)
    for i, (x, y, s) in enumerate(((300, 420, .9), (780, 560, .8), (420, 860, 1.0))):
        e = E(1.0 + .03 * i, mitte=(x, y), weg=lambda t, i=i: (-160 + 190 * t, 70 - 60 * t + 12 * math.sin(t * 5 + i), 1, -.1 + .05 * math.sin(t * 4 + i), 1)); f = form(x, y, s); p = e.f(f([(-190, -120), (190, -120), (190, 130), (-190, 130)]), KART, False); e.in_(p, f([(90, -200), (300, -200), (300, 200), (70, 200)]), mal(KART, .74), False); e.s(f([(0, -120), (0, 130)]), 13 * s, (236, 226, 200), False, False); e.s(f([(-190, 0), (190, 0)]), 13 * s, (236, 226, 200), False, False); e.f(f([(-160, 30), (-20, 30), (-20, 110), (-160, 110)]), PAPIER, False); ft(e, f, -90, 68, "Labor", 48); e.f(f([(90, -104), (174, -104), (174, -20), (90, -20)]), PAPIER, False); gehirn(e, form(*f([(132, -62)])[0], .17 * s)); [e.s(f([(-240 - k * 14, -50 + k * 50), (-340 - k * 30, -50 + k * 50)]), 9 * s, (240, 250, 246)) for k in range(3)]; L.append(e)
    return L
def s28():
    L = indigo(59, 1.1); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 2)); harvey(e, form(540, 480, 1.0), 1, "zu", "froh"); L.append(e); g = E(1.05, mitte=(540, 960), weg=wipp(.01, 2)); [einmach(g, form(540 + v * 135, 930, .56)) for v in (-1, 1)]; [arm(g, [(540 + v * 420, 1400), (540 + v * 400, 1080), (540 + v * 200, 1010), (540 + v * 20, 1000 + 20 * v)], 104, KITTEL) for v in (-1, 1)]; [[finger(g, [(540 + v * 20, 975 + i * 26 + 20 * v), (540 - v * 60, 975 + i * 26 + 20 * v)], 28, HHA["h"]) for i in range(4)] for v in (-1, 1)]; L.append(g); return L
def s29():      # Spinnweben
    L = indigo(61, .75, x=540, y=560, c=(150, 190, 210), k=.5); b = E(.7); kasten(b, -80, 930, 1160, 980, (110, 74, 58)); kasten(b, -80, 980, 1160, 2000, (44, 34, 44)); L.append(b); e = E(1.0); einmach(e, form(540, 640), saft=(190, 160, 100), deckel=(130, 58, 56)); L.append(e); w = E(1.05); K_ = (214, 220, 226)
    for cx, cy, v in ((0, 160, 1), (1080, 160, -1)):
        A = [(cx + v * 620 * math.cos(a), cy + 620 * math.sin(a)) for a in np.linspace(-.1, 1.6, 6)]; [w.s([(cx, cy), p], 5, K_, False, False) for p in A]
        for k in (.25, .45, .65, .85): [w.s([(cx + (a[0] - cx) * k, cy + (a[1] - cy) * k), (cx + ((a[0] + b_[0]) / 2 - cx) * k * .88, cy + ((a[1] + b_[1]) / 2 - cy) * k * .88), (cx + (b_[0] - cx) * k, cy + (b_[1] - cy) * k)], 4, K_, True, False) for a, b_ in zip(A, A[1:])]
    L.append(w); s = E(1.1, mitte=(780, 100), weg=lambda t: (0, 60 * math.sin(t * 1.4), 1, 0, 1)); s.s([(790, -200), (790, 470)], 4, K_, False, False); s.f(kreis(790, 500, 34, 40), TINTE); [s.s([(790, 500), (790 + v * 58, 470 + k * 26), (790 + v * 80, 520 + k * 26)], 8, TINTE) for v in (-1, 1) for k in range(3)]; L.append(s); return L
def s30():
    L = eis(63, .9); flur(L); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 8 * abs(math.sin(t * 6)), 1, 0, 1)); harvey(e, form(540, 560, 1.05), 1, "zu", "schmerz"); L.append(e); k = E(1.05, weg=lambda t: (0, 8 * abs(math.sin(t * 6)), 1, 0, 1)); f = form(540, 1040, .72); karton_h(k, f); gehirnglas = form(540, 860, .42); einmach(k, gehirnglas); k.f([(330, 850), (400, 740), (440, 760), (420, 870)], (84, 130, 80)); karton_v(k, f, text=None, frucht=False); [finger(k, [(540 + v * 250, 990 + i * 34), (540 + v * 170, 990 + i * 34)], 34, HHA["h"]) for v in (-1, 1) for i in range(4)]; L.append(k); return L
def haeuser(L, y, col, tiefe, v, seed=1):
    r = np.random.default_rng(seed); e = E(tiefe, weg=lambda t: (-t * v, 0, 1, 0, 1))
    for x in range(-60, 1900, 230): h = r.uniform(120, 220); c = mal(col, r.uniform(.8, 1.15)); kasten(e, x, y - h, x + 170, y, c); e.f([(x - 20, y - h), (x + 85, y - h - 90), (x + 190, y - h)], mal(c, .55), False); kasten(e, x + 30, y - h + 40, x + 70, y - h + 90, (255, 224, 150)); kasten(e, x + 104, y - 90, x + 142, y, mal(c, .45))
    L.append(e)
def s31():
    L = creme(65, 1.0); haeuser(L, 800, (190, 116, 92), .4, 150); strasse(L, 900, (120, 140, 86))
    def last(e, f): [e.f(f([(x, y), (x + b, y), (x + b, y - h), (x, y - h)]), c, False) for x, y, b, h, c in ((-220, -340, 150, 110, KART), (-66, -340, 140, 80, (160, 70, 62)), (-180, -450, 120, 84, (92, 110, 128)))]; einmach(e, form(*f([(2, -496)])[0], .3 * f.s))
    auto(L, 540, 930, 1.0, (190, 66, 56), last); return L
def s32():      # angeschnallt auf dem Beifahrersitz
    L = creme(67, .95); b = E(.4); kasten(b, 0, 0, 1080, 2000, (62, 110, 108)); b.f([(110, 200), (970, 200), (1010, 620), (70, 620)], (160, 206, 210), False); L.append(b); w = E(.5, weg=lambda t: (-(t * 420) % 900, 0, 1, 0, 1)); [w.f([(x, 620), (x + 30, 420), (x + 80, 330), (x + 130, 420), (x + 160, 620)], (76, 130, 84)) for x in (300, 700, 1200, 1600)]; L.append(w); r = E(.6); [kasten(r, a, 0, c, 2000, (44, 84, 84)) for a, c in ((-60, 90), (990, 1140))]; kasten(r, -60, 620, 1140, 2000, (52, 94, 92)); kasten(r, -60, 100, 1140, 200, (44, 84, 84)); L.append(r)
    s = E(.9); p = s.f([(250, 1150), (240, 420), (320, 330), (760, 330), (840, 420), (830, 1150)], (176, 70, 58)); s.in_(p, [(660, 200), (690, 1200), (900, 1200), (900, 200)], (112, 40, 42), False); [s.s([(x, 370), (x, 1100)], 9, (124, 46, 46), False, False) for x in (400, 540, 680)]; L.append(s); e = E(1.0, mitte=(540, 1000), weg=lambda t: (7 * math.sin(t * 9), 5 * abs(math.sin(t * 12)), 1, .02 * math.sin(t * 8), 1)); einmach(e, form(540, 740, 1.0)); e.s([(300, 420), (500, 700), (800, 1060)], 52, (44, 40, 52), False, False); e.s([(300, 440), (500, 720), (800, 1080)], 6, (120, 116, 126), False, False); e.f([(700, 930), (780, 980), (740, 1050), (664, 990)], METALL, False); L.append(e); return L
def s33():
    L = kreide(69, 1.0, y=520); r = np.random.default_rng(4)
    for i, j in enumerate((1978, 1974, 1969, 1963, 1959, 1955)):
        T0 = (5 - i) * .24; e = E(1.0 + .02 * i, mitte=(540, 560), weg=None if i == 0 else (lambda t, T0=T0, i=i: ((-1) ** i * 900 * weich((t - T0 - .1) / .5), -500 * weich((t - T0 - .1) / .5), 1, (-1) ** i * 1.2 * weich((t - T0 - .1) / .5), 1))); f = form(540, 580, 1, dreh=0 if i == 0 else r.uniform(-.05, .05)); blatt(e, f, 340, 300); e.f(f([(-340, -300), (340, -300), (340, -190), (-340, -190)]), ROT_ if i == 0 else (52, 98, 92), False); ft(e, f, 0, 40, str(j), 270, TINTE); L.append(e)
    return L
def s34():
    L = indigo(71, 1.2); e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 3)); reporter(e, form(500, 640, 1.12), 1, "offen", "froh", 8); L.append(e); g = E(1.08, mitte=(800, 800), weg=lambda t: (30 * math.sin(t * 3), 14 * math.cos(t * 3), 1, 0, 1)); g.s([(800, 850), (800, 1010)], 44, (120, 60, 46), False, False); g.f(kreis(800, 720, 116), (196, 226, 226)); g.s([(800 + 118 * math.cos(a), 720 + 118 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 28, METALL, True, False); g.s([(740, 690), (764, 650), (800, 640)], 14, (255, 255, 250)); gehirn(g, form(800, 725, .36), (150, 176, 178)); arm(g, [(980, 1500), (900, 1200), (810, 1040)], 120, (190, 150, 96)); [finger(g, [(750, 940 + i * 32), (840, 940 + i * 34)], 34, HR["h"]) for i in range(4)]; L.append(g); return L
def s35():
    L = creme(73, 1.08, x=300, y=300, k=.7); b = E(.4); b.f(kreis(260, 330, 100, n=36), (255, 240, 180)); b.f([(-80, 760), (1160, 740), (1160, 2000), (-80, 2000)], (214, 162, 70)); b.f([(480, 750), (560, 750), (900, 2000), (160, 2000)], (92, 84, 92), False); [b.f([(520 - k * 7, 780 + k * k * 34), (524 + k * 7, 780 + k * k * 34), (526 + k * 8, 800 + k * k * 40), (518 - k * 8, 800 + k * k * 40)], (246, 220, 140), False) for k in range(1, 4)]; L.append(b); m = E(.5); [m.s([(890, 750), (890, 500)], 22, (120, 72, 56), False, False), [m.f([(890, 470), (890 + 120 * math.cos(a) - 18 * math.sin(a), 470 + 120 * math.sin(a) + 18 * math.cos(a)), (890 + 120 * math.cos(a) + 18 * math.sin(a), 470 + 120 * math.sin(a) - 18 * math.cos(a))], (234, 226, 206), False) for a in np.arange(8) * math.pi / 4]]; L.append(m)
    e = E(1.0, mitte=(540, 1000), weg=wipp(.01, 2)); [kasten(e, x, 560, x + 26, 1150, (124, 84, 62)) for x in (330, 724)]; kasten(e, 236, 420, 844, 680, FELLW); kasten(e, 250, 434, 830, 666, (40, 110, 92)); e.text((540, 550), "KANSAS", FB(142), FELLW); L.append(e)
    for x, y, s in ((110, 900, 1.0), (980, 930, 1.1), (230, 1060, .9), (860, 1080, .9)): q = E(1.1, mitte=(x, y + 300), weg=wipp(.03, 2, x)); q.s([(x, y), (x + 6, y + 500)], 20, (72, 120, 66), True, False); [q.f(form(x, y, s, dreh=a)([(0, -40), (26, -84), (0, -124), (-26, -84)]), (246, 188, 56)) for a in np.arange(12) * math.pi / 6]; q.f(kreis(x, y, 52 * s), (96, 58, 42)); L.append(q)
    return L
def s36():
    L = rosig(75, .9); e = E(1.0, mitte=(540, 1100), weg=lambda t: (12 * math.sin(t * 3), 0, 1, .012 * math.sin(t * 3), 1)); f = form(540, 620, 1.18); harvey(e, f, 1, "offen", "schmerz", -15, True); [e.f(f([(x, y - 26), (x + 14, y + 6), (x, y + 20), (x - 14, y + 6)]), (160, 214, 230)) for x, y in ((-146, -90), (150, -60), (-160, 10))]; L.append(e)
    h = E(1.05, mitte=(850, 700), weg=lambda t: (0, 10 * math.sin(t * 16), 1, 0, 1)); arm(h, [(1010, 1400), (1020, 900), (850, 560)], 120, (146, 84, 62)); [finger(h, [(800, 480 + i * 34), (716, 440 + i * 30)], 34, HHA["h"]) for i in range(4)]; h.f(kreis(822, 530, 56, 66), HHA["h"]); L.append(h); return L
def s37():      # Karton unter der Kühlbox
    L = kreide(77, .95, x=480, y=700, k=.7); b = E(.6); kasten(b, -80, 1010, 1160, 2000, (92, 62, 54)); L.append(b); e = E(1.0); kasten(e, 230, 260, 850, 560, (74, 150, 170)); kasten(e, 700, 260, 850, 560, (46, 100, 122)); kasten(e, 210, 210, 870, 280, (238, 236, 226)); e.s([(420, 210), (430, 160), (650, 160), (660, 210)], 20, (238, 236, 226)); e.text((470, 420), "KÜHLBOX", FB(84), FELLW); f = form(540, 790, 1.0); karton_v(e, f, 350, 226); L.append(e)
    a = E(1.1, mitte=(980, 1100), weg=lambda t: (320 * (1 - weich((t - .4) / .9)), 0, 1, 0, 1)); griff(a, 880, 760, -1, HHA, (146, 84, 62), 1.1); L.append(a); return L
def s38():
    L = kreide(79, 1.1, y=460, k=.8); strahlen(L, 540, 480, (74, 148, 128)); f = form(540, 1040, 1.1); h = E(.92); karton_h(h, f); L.append(h)
    for v in (-1, 1): e = E(1.0, mitte=(540, 600), weg=lambda t, v=v: (0, 330 * (1 - weich((t - .05 * v) / 1.1)), 1, .015 * v * math.sin(t * 3), 1)); x = 540 + v * 185; griff(e, x + v * 150, 560, -v, HHA, (146, 84, 62), 1.0, 3); einmach(e, form(x, 500, .74)); [finger(e, [(x + v * 190, 500 + i * 34), (x + v * 100, 500 + i * 34)], 32, HHA["h"]) for i in range(4)]; L.append(e)
    k = E(1.05); karton_v(k, f, frucht=False, g=112); L.append(k); return L
def s39():      # Würfel im Glas, ganz nah
    L = [grund((246, 204, 112), (150, 90, 50), 81, .3)]; L.append(licht(540, 480, 900, (255, 246, 200), .6)); r = np.random.default_rng(8)
    for i, (x, y, a) in enumerate(((300, 380, 74), (720, 300, 60), (560, 620, 88), (240, 800, 62), (830, 660, 76), (480, 960, 56), (880, 960, 50), (420, 200, 46))): e = E(.8 + .05 * i, mitte=(x, y), weg=lambda t, i=i: (20 * math.sin(t * .9 + i), 26 * math.sin(t * 1.2 + i * 2), 1, .22 * math.sin(t * .8 + i), 1)); wuerfel(e, x, y, a, mal(HIRNF, r.uniform(.9, 1.04))); L.append(e)
    for i in range(6): x = r.uniform(120, 960); e = E(1.2, weg=lambda t, i=i: (10 * math.sin(t * 4 + i), -((t * 210 + i * 260) % 1500), 1, 0, 1)); e.s([(x + 18 * math.cos(a), 1400 + 18 * math.sin(a)) for a in np.linspace(0, 6.4, 12)], 6, (255, 250, 224), True, False); L.append(e)
    g = E(1.3); g.s([(60, 80), (44, 700), (60, 1300)], 40, (255, 250, 230)); g.s([(130, 160), (120, 460)], 16, (255, 250, 230)); g.s([(1030, 80), (1046, 700), (1030, 1300)], 24, (200, 140, 70)); L.append(g); return L
def s40():      # Waage
    L = rosig(83, .95, y=460); b = E(.95); kasten(b, 524, 330, 556, 1010, GOLDG); b.f([(400, 1040), (440, 990), (640, 990), (680, 1040)], mal(GOLDG, .8), False); b.f(kreis(540, 330, 34), GOLDG); L.append(b); dr = lambda t: .16 * math.sin(t * 2.2)
    a = E(1.0, mitte=(540, 330), weg=lambda t: (0, 0, 1, dr(t), 1)); a.s([(220, 340), (540, 316), (860, 340)], 26, GOLDG, True, False); L.append(a)
    for v in (-1, 1):
        s = E(1.02, weg=lambda t, v=v: (0, v * 320 * math.sin(dr(t)), 1, 0, 1)); x = 540 + v * 320; [s.s([(x, 344), (x + q * 130, 700)], 6, GOLDG, False, False) for q in (-1, 1)]; s.f([(x - 150, 700), (x + 150, 700), (x + 100, 764), (x - 100, 764)], GOLDG)
        if v < 0: gehirn(s, form(x, 616, .56))
        else: s.text((x, 610), "?", FB(240), ROT_)
        L.append(s)
    return L
def s41():
    L = eis(85, 1.0); 
    for i in range(4): e = E(1.0 + .02 * i, mitte=(540, 600), weg=lambda t, i=i: (0, -900 * (1 - weich((t - i * .22) / .3)), 1, (-.18, .12, -.06, .04)[i], 1)); studie(e, form(540 + (-90, 100, -40, 20)[i], 600 + i * 16, 1.05), "STUDIE", 6); L.append(e)
    return L
def s42():      # Blick durchs Mikroskop: Nervenzellen
    L = [grund((40, 34, 60), (18, 16, 30), 87, .3)]; b = E(.4); b.f(kreis(540, 560, 450, n=60), (238, 206, 190)); b.f(kreis(540, 560, 430, n=60), (248, 224, 206)); L.append(b); r = np.random.default_rng(3); e = E(.8, mitte=(540, 560), weg=lambda t: (0, 0, 1, .03 * t, 1))
    for i, (x, y) in enumerate(((330, 380), (620, 330), (800, 560), (420, 640), (640, 780), (260, 620), (560, 540))):
        c = (150, 70, 110) if i != 6 else ROT_; k = 1.5 if i == 6 else 1
        for a in np.arange(6) * 1.047 + r.uniform(0, 1): l = r.uniform(70, 120) * k; e.s([(x, y), (x + l * .5 * math.cos(a + .2), y + l * .5 * math.sin(a + .2)), (x + l * math.cos(a), y + l * math.sin(a))], 15 * k, c, True, True); [e.s([(x + l * .7 * math.cos(a + .1), y + l * .7 * math.sin(a + .1)), (x + l * 1.05 * math.cos(a + q), y + l * 1.05 * math.sin(a + q))], 7, c) for q in (-.3, .35)]
        e.f(kreis(x, y, 30 * k), c); e.f(kreis(x, y, 12 * k), (250, 230, 214))
    L.append(e); z = E(1.1, mitte=(700, 420), weg=lambda t: (0, 0, 1 + .06 * math.sin(t * 6), 0, weich((t - .8) / .2))); z.s([(560 + 130 * math.cos(a), 540 + 130 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 13, (40, 110, 92), True, False); z.text((790, 390), "!", FB(220), (40, 110, 92)); L.append(z); return L
def s43():      # verschränkte Arme, Kopfschütteln
    L = apfel(89, .9); tafel_(L, 540, 430, 440, 280, .4, False); e = E(1.0, mitte=(540, 1100), weg=lambda t: (22 * math.sin(t * 5), 0, 1, 0, 1)); f = form(540, 580, 1.12); mann(e, f, 1, "eng", "ernst", 0, KITTEL, (60, 42, 40), HR, "frau"); brille(e, f, col=ROT_); L.append(e); a = E(1.05); a.s([(240, 1130), (520, 1030), (800, 1010)], 130, mal(KITTEL, .5), True, False); a.s([(240, 1120), (520, 1020), (800, 1000)], 116, KITTEL, True, False); a.s([(840, 1130), (560, 1040), (300, 1000)], 130, mal(KITTEL, .5), True, False); a.s([(840, 1120), (560, 1030), (300, 990)], 116, mal(KITTEL, .9), True, False); [finger(a, [(300, 950 + i * 30), (230, 930 + i * 30)], 30, HR["h"]) for i in range(4)]; L.append(a); return L
def s44():
    L = kreide(91, 1.05, k=.7); e = E(1.0, mitte=(540, 520), weg=schwimm); gehirn(e, form(540, 560, 1.35)); L.append(e); z = E(1.05, mitte=(540, 250), weg=lambda t: (0, 0, 1, 0, 1)); z.f(kreis(540, 250, 90), ROT_); z.text((540, 246), "1", FB(150), FELLW); L.append(z); g = E(1.1, mitte=(560, 560), weg=lambda t: (230 * math.sin(t * 2.2), 60 * math.cos(t * 2.2), 1, 0, 1)); g.s([(640, 660), (790, 850)], 50, (120, 60, 46), False, False); g.s([(560 + 130 * math.cos(a), 560 + 130 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 30, METALL, True, False); L.append(g); return L
def s45():      # Glühbirne
    L = indigo(93, 1.1, y=460, k=.85, r=900); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); einstein(e, form(540, 760, .95), 1, "gross", "froh"); L.append(e); b = E(1.05, mitte=(540, 300), weg=lambda t: (0, 0, 1 + .03 * math.sin(t * 6), 0, 1)); [b.s([(540 + 170 * math.cos(a), 270 + 170 * math.sin(a)), (540 + 230 * math.cos(a), 270 + 230 * math.sin(a))], 15, (255, 226, 120)) for a in np.linspace(-3.5, .36, 8)]; b.f([(470, 330), (430, 260), (450, 180), (540, 140), (630, 180), (650, 260), (610, 330), (590, 390), (490, 390)], (255, 230, 130)); kasten(b, 494, 390, 586, 440, METALL); [b.s([(494, y), (586, y + 6)], 6, (90, 96, 106), False, False) for y in (404, 420)]; b.s([(510, 380), (500, 290), (540, 320), (580, 290), (570, 380)], 9, (190, 110, 40)); L.append(b); return L
def s46():
    L = creme(95, 1.0); C = [(232, 160, 150), (120, 184, 170), (240, 200, 110), (150, 140, 196), (214, 96, 80), (160, 190, 120)]
    for i, c in enumerate(C): x, y = (290, 790)[i % 2], (300, 580, 860)[i // 2]; e = E(1.0, mitte=(x, y), weg=lambda t, i=i: (0, 8 * math.sin(t * 3 + i), weich((t - i * .12) / .25) * .999 + .001, .05 * math.sin(t * 2 + i), 1)); q = form(x, y, (.8, .84, .84, .78, .86, .82)[i], i in (1, 2, 5)); k = (1.0, .84, 1.14, 1.05, .9, 1.1)[i]; g = lambda P, q=q, k=k: q([(a / k, b * k) for a, b in np.asarray(P, float)]); g.s = q.s; gehirn(e, g, c); L.append(e)
    return L
def berge_(L, y, col, h, tiefe=.3, v=0): e = E(tiefe, weg=lambda t: (-t * v, 0, 1, 0, 1)); [e.f([(x, y), (x + 30, y - h), (x + 210, y - h - 16), (x + 250, y)], mal(col, k), False) for x, k in ((-40, 1), (420, .86), (760, 1.06), (1240, .9))]; L.append(e)
def s47():
    L = rosig(97, 1.1, x=800, y=330, k=.7); s = E(.2); s.f(kreis(800, 360, 110, n=36), (255, 232, 170)); L.append(s); berge_(L, 780, (178, 86, 70), 210, .3, 50); strasse(L, 890, (214, 140, 88), v=640); k = E(.8, weg=lambda t: (-(t * 330) % 1500, 0, 1, 0, 1)); [(k.s([(x, 860), (x, 660)], 40, (70, 130, 84), True, False), k.s([(x, 780), (x - 60, 770), (x - 62, 700)], 24, (70, 130, 84), True, False), k.s([(x, 750), (x + 60, 740), (x + 62, 680)], 24, (70, 130, 84), True, False)) for x in (500, 1300, 2000)]; L.append(k); auto(L, 540, 950, 1.0, (84, 156, 150), None, 1.0, "alt"); return L
def s48():
    L = rosig(99, .95); b = E(.5); kasten(b, -80, 980, 1160, 2000, (80, 70, 80)); L.append(b); e = E(.95); C_ = (84, 156, 150); p = e.f([(150, 420), (180, 160), (900, 160), (930, 420)], C_, False); e.in_(p, [(190, 380), (214, 190), (866, 190), (890, 380)], mal(C_, .5), False); kasten(e, 130, 420, 950, 760, (34, 32, 42)); L.append(e); g = E(1.0, mitte=(540, 700), weg=wipp(.01, 3)); einmach(g, form(540, 580, .82)); g.f([(210, 760), (240, 620), (370, 600), (400, 760)], (150, 88, 60)); g.s([(280, 612), (290, 570), (330, 570), (340, 606)], 13, TINTE); g.f([(690, 760), (700, 660), (850, 650), (870, 760)], (188, 70, 58)); L.append(g)
    v = E(1.05); p = v.f([(90, 740), (990, 740), (1010, 1060), (70, 1060)], C_, False); v.in_(p, [(70, 920), (1010, 920), (1010, 1060), (70, 1060)], mal(C_, .66), False); [(v.f(kreis(x, 830, 56, 46), FELLW), v.f(kreis(x, 830, 46, 36), ROT_)) for x in (190, 890)]; kasten(v, 420, 800, 660, 900, PAPIER); v.text((540, 848), "KANSAS", FB(56), (40, 110, 92)); v.s([(50, 1040), (1030, 1040)], 40, METALL, True, False); L.append(v); return L
def s49():
    L = creme(101, .95); b = E(.5); kasten(b, 560, 150, 1010, 1300, (120, 74, 56)); kasten(b, 600, 190, 970, 1300, (255, 226, 160)); L.append(b); m = E(.95, mitte=(790, 1100), weg=wipp(.008, 2)); enkelin(m, form(790, 580, .84), 1, "offen", "ernst", -13); L.append(m); e = E(1.0, mitte=(300, 1100), weg=lambda t: (-60 * (1 - weich(t / .8)), 0, 1, 0, 1)); harvey(e, form(290, 560, .92), -1, "offen", "froh", 13, True); einmach(e, form(450, 960, .52)); [finger(e, [(330, 960 + i * 32), (420, 960 + i * 32)], 32, HHA["h"]) for i in range(4)]; L.append(e); return L
def s50():
    L = apfel(103, .92); e = E(1.0, mitte=(540, 1100), weg=lambda t: (18 * math.sin(t * 5.5), 0, 1, 0, 1)); enkelin(e, form(540, 560, 1.12), 1, "eng", "ernst"); L.append(e); h = E(1.1, mitte=(540, 900), weg=lambda t: (0, 0, 1 + .06 * weich(math.sin(t * 4)), 0, 1)); [hand_offen(h, 540 + v * 280, 880, -v, HR, (60, 128, 122), (v * 90, 470), 1.35) for v in (-1, 1)]; L.append(h); return L
def s51():
    L = eis(105, 1.05); b = E(.6); b.f([(-80, 1000), (1160, 1000), (1160, 2000), (-80, 2000)], (96, 138, 100), False); L.append(b); e = E(1.0); S1, S2 = (238, 224, 190), (168, 142, 116); kasten(e, 130, 470, 950, 1000, S2); e.f([(90, 470), (540, 230), (990, 470)], S1, False); e.f([(210, 440), (540, 268), (870, 440)], S2, False); gehirn(e, form(540, 386, .4)); kasten(e, 90, 470, 990, 570, S1); e.text((540, 518), "MUSEUM", FB(92), (110, 30, 32)); kasten(e, 460, 700, 620, 1000, (92, 48, 46)); [(kasten(e, x, 570, x + 70, 960, S1), kasten(e, x + 46, 570, x + 70, 960, mal(S1, .7)), kasten(e, x - 12, 570, x + 82, 596, S1), kasten(e, x - 12, 940, x + 82, 966, S1)) for x in (170, 330, 680, 840)]; [kasten(e, 90 - i * 30, 966 + i * 34, 990 + i * 30, 1000 + i * 34, mal(S1, 1 - .12 * i)) for i in range(3)]; L.append(e); return L
def s52():      # hauchdünne Scheiben auf Glas
    L = [grund((36, 40, 60), (16, 18, 32), 107, .3)]; b = E(.6); kasten(b, 110, 200, 970, 1070, METALL); kasten(b, 136, 226, 944, 1044, (246, 244, 224)); L.append(b); L.append(E(.65, True, flacker=.08).schein(540, 620, 800, (255, 250, 220), .35))
    for i in range(6):
        x, y = (300, 540, 780)[i % 3], (430, 830)[i // 3]; e = E(1.0, mitte=(x, y), weg=lambda t, i=i: (0, -60 * (1 - weich((t - i * .25) / .4)), 1, 0, weich((t - i * .25) / .3))); kasten(e, x - 104, y - 176, x + 104, y + 176, (96, 150, 156)); kasten(e, x - 98, y - 170, x + 98, y + 170, (206, 232, 228)); kasten(e, x - 98, y - 170, x + 98, y - 112, FELLW); e.text((x, y - 142), f"Nr. {(12, 37, 58, 104, 163, 201)[i]}", FB(44), TINTE); k = (.8, .94, 1.0, 1.0, .92, .76)[i]; f = form(x, y + 34, k)
        c = (186, 96, 130); [(e.f(f([(v * a, b_) for a, b_ in ((6, -88), (50, -96), (80, -50), (84, 20), (60, 80), (20, 92), (6, 70))]), c), [e.s(f([(v * 78, q), (v * 52, q + 8), (v * 40, q - 10)]), 9 * k, (120, 50, 90)) for q in (-44, -6, 30, 60)], e.f(f([(v * a, b_) for a, b_ in ((14, -30), (34, -20), (30, 26), (16, 30))]), (238, 200, 214))) for v in (-1, 1)]; L.append(e)
    return L
def s53():      # Besucher vor der Vitrine
    L = kreide(109, 1.0, y=400, k=.85); strahlen(L, 540, 400, (74, 148, 128)); b = E(.7); b.f([(-80, 860), (1160, 860), (1160, 2000), (-80, 2000)], (96, 64, 60), False); kasten(b, 370, 610, 710, 900, (170, 60, 54)); kasten(b, 350, 590, 730, 630, GOLDG); L.append(b); g = E(.8, mitte=(540, 420), weg=schwimm); gehirn(g, form(540, 430, .74)); L.append(g); k = E(.85); k.s([(370, 590), (370, 230), (710, 230), (710, 590)], 11, (236, 250, 244), False, False); k.s([(400, 540), (400, 290)], 12, (250, 255, 250)); L.append(k)
    e = E(1.0, weg=lambda t: (0, -8 * abs(math.sin(t * 4)), 1, 0, 1)); [figur(e, x, y, s, c, h, u, bl) for x, y, s, c, h, u, bl in ((210, 1100, .8, (70, 100, 140), (70, 48, 42), True, False), (860, 1100, .8, (214, 160, 80), (180, 130, 80), False, True), (400, 1200, .95, (160, 76, 90), (50, 38, 38), False, True), (690, 1200, .95, (92, 92, 124), (206, 200, 196), False, False))]; L.append(e); return L
def s54():      # Einstein schlägt sich die Hand vors Gesicht
    L = apfel(111, .95); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 12 * weich((t - .3) / .2), 1, .03 * weich((t - .3) / .3) + .008 * math.sin(t * 3), 1)); einstein(e, form(540, 620, 1.2), 1, "zu", "ernst"); L.append(e)
    h = E(1.08, mitte=(700, 900), weg=lambda t: (260 * (1 - weich(t / .4)), 260 * (1 - weich(t / .4)), 1, .03 * weich((t - .3) / .3), 1)); arm(h, [(980, 1420), (930, 1060), (720, 720)], 150, SWEAT); [finger(h, [(650, 640 + i * 34), (500 + i * 14, 520 + i * 42)], 44, HEI["h"]) for i in range(4)]; h.f(kreis(690, 700, 82, 88), SCHWARZ); h.f(kreis(690, 700, 76, 82), HEI["h"]); L.append(h); return L
def s55():
    L = eis(113, 1.0); e = E(1.0, mitte=(540, 1100), weg=wipp(.012, 2.4)); f = form(540, 740, 1.05); mann(e, f, 1, "eng", "ernst", 10, (232, 176, 70), (56, 40, 40), HR); e.s(f([(24, -92), (60, -118), (104, -96)]), 17, (56, 40, 40)); L.append(e); b = E(1.08, mitte=(540, 420), weg=lambda t: (0, 0, .2 + .8 * weich((t - .7) / .25), 0, weich((t - .7) / .1))); b.f([(120, 180), (540, 150), (960, 180), (990, 290), (950, 400), (680, 424), (610, 500), (580, 426), (130, 400), (90, 290)], FELLW); b.text((540, 288), "Glaub ich nicht!", FB(118), TINTE); L.append(b); return L
def s56():
    L = kreide(115, 1.05, y=700, k=.75); strahlen(L, 540, 760, (66, 138, 120)); e = E(1.0, mitte=(540, 1000), weg=lambda t: (0, 9 * math.sin(t * 2), 1, .012 * math.sin(t * 2), 1)); f = form(540, 806, 1.0); e.f(f([(-245, -400), (245, -400), (270, -375), (270, 385), (245, 410), (-245, 410), (-270, 385), (-270, -375)]), TINTE, False); e.f(f([(-242, -372), (242, -372), (242, 372), (-242, 372)]), (196, 66, 56), False); einmach(e, form(540, 796, .82), etikett="EINSTEIN", g=74); L.append(e); return L


PLAN = [("s01", None, "", "hart"), ("s02", "in einer Kiste", "staub", "hart"), ("s03", "Albert Einstein wusste", "staub", "tinte"), ("s04", "Er wollte kein", "", "hart"), ("s05", "die Leute pilgern", "", "hart"), ("s06", "Seinem Biografen", "staub", "hart"), ("s07", "Ich möchte verbrannt", "glut", "hart"), ("s08", "damit niemand", "", "hart"),
        ("s09", "Im April", "", "tinte"), ("s10", "er in Princeton", "staub", "blende"), ("s11", "Sein Körper", "", "hart"), ("s12", "und die Asche", "staub", "hart"), ("s13", "Nur fehlt", "", "schlag"), ("s14", "In der Klinik", "", "tinte"), ("s15", "Er ist Pathologe", "staub", "hart"), ("s16", "um die Todesursache", "", "hart"), ("s17", "Dabei entnimmt", "gold", "hart"), ("s18", "und behält", "", "hart"), ("s19", "Gefragt hat", "", "schlag"), ("s20", "Später rechtfertigt", "", "hart"), ("s21", "Ich wusste", "", "hart"), ("s22", "und ich nahm", "staub", "hart"),
        ("s23", "Als die Familie", "", "tinte"), ("s24", "Einsteins Sohn", "", "hart"), ("s25", "Das Gehirn darf", "gold", "hart"), ("s26", "Harvey zerlegt", "", "schlag"), ("s27", "Einige verschickt", "", "hart"), ("s28", "den Rest", "", "hart"), ("s29", "hört man lange", "staub", "blende"), ("s30", "Er verliert", "", "hart"), ("s31", "zieht mehrmals", "", "hart"), ("s32", "das Gehirn zieht", "", "hart"),
        ("s33", "Mehr als zwanzig", "", "tinte"), ("s34", "ein Reporter", "", "hart"), ("s35", "Er findet", "staub", "hart"), ("s36", "Zuerst druckst", "", "hart"), ("s37", "Dann geht", "", "hart"), ("s38", "und holt zwei", "gold", "hart"), ("s39", "Darin schwimmt", "", "blende"), ("s40", "sich das alles", "", "tinte"), ("s41", "Es gibt einige", "", "hart"), ("s42", "manche Forscher", "", "hart"), ("s43", "Andere halten", "", "hart"), ("s44", "an einem einzigen", "", "hart"), ("s45", "was ein Genie", "gold", "hart"), ("s46", "Jedes Gehirn", "", "hart"),
        ("s47", "Als alter Mann", "", "tinte"), ("s48", "mit dem Gehirn", "", "hart"), ("s49", "Er will es", "", "hart"), ("s50", "Die möchte", "", "hart"), ("s51", "Heute gehören", "", "tinte"), ("s52", "Einige hauchdünne", "", "hart"), ("s53", "Es ist also", "gold", "hart"), ("s54", "was Einstein vermeiden", "", "hart"), ("s55", "Kennst du", "", "tinte"), ("s56", "Dann schick", "gold", "hart")]
ZITATE = [("Ich möchte verbrannt", "anzubeten", "Albert Einstein", "zu seinem Biografen Abraham Pais"), ("Ich wusste", "erforschen", "Thomas Harvey", "über seine Entscheidung von 1955")]
TITEL = ("s03", [("EINSTEINS", 206, "GARABD.TTF", 104, 6, False), ("GEHIRN", 304, "GARABD.TTF", 72, 9, True)]); SCHLUSS = [("Einsteins Gehirn", 180, "GARAIT.TTF", 100, 0, False), ("JAHRZEHNTE IM GLAS", 286, "GARABD.TTF", 52, 5, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"neunzehnhundertfünfundfünfzig": "1955", "zweihundertvierzig": "240"}; STICH = (1.0, 1.0, .97)
