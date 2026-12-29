"""Einsteins Brief an Marie Curie: Radiumgrün, Tintenblau und Kupfer. Eigene Figuren: Marie Curie, der junge Einstein, Paul Langevin, Svante Arrhenius, König, Töchter; Nobelmedaille, Institut de France, Stockholm, Bleikiste, Schutzanzug. Schriftstücke sind nachempfunden."""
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

def figur(e, x, y, s, farbe, haar=(70, 48, 42), hut_=False, blume=False):
    """Mensch von hinten, Füße bei y, rund 520 hoch"""
    f = form(x, y, s); [e.f(f([(v * 12, -200), (v * 64, -200), (v * 56, 0), (v * 14, 0)]), (44, 38, 52), False) for v in (-1, 1)]; p = e.f(f([(-40, -410), (-92, -380), (-104, -150), (104, -150), (92, -380), (40, -410)]), farbe); e.in_(p, f([(30, -500), (30, 0), (200, 0), (200, -500)]), mal(farbe, .62), False); e.f(f(kreis(0, -462, 50, 58)), haar); e.f(f([(-24, -420), (24, -420), (28, -396), (-28, -396)]), HR["s"], False)
    if hut_: e.f(f([(-84, -478), (0, -490), (84, -478), (0, -462)]), mal(farbe, .5)); e.f(f([(-50, -482), (-44, -540), (44, -540), (50, -482)]), mal(farbe, .5))
    if blume: e.s(f([(100, -260), (128, -380)]), 9 * s, (70, 130, 80)); [e.f(f(kreis(128 + 22 * math.cos(a), -396 + 22 * math.sin(a), 16)), (244, 214, 110)) for a in np.arange(5) * 1.257]; e.f(f(kreis(128, -396, 13)), ROT_)
def griff(e, x, y, v, C, aermel, s=1.0, n=4): arm(e, [(x - v * 420 * s, y + 420 * s), (x - v * 230 * s, y + 190 * s), (x - v * 60 * s, y + 20 * s)], 118 * s, aermel); e.f(kreis(x - v * 44 * s, y, 62 * s, 74 * s), SCHWARZ); e.f(kreis(x - v * 44 * s, y, 56 * s, 68 * s), C["h"]); [finger(e, [(x - v * 40 * s, y - 44 * s + i * 32 * s), (x + v * 44 * s, y - 50 * s + i * 34 * s)], 32 * s, C["h"]) for i in range(n)]
def kreuz(e, x, y, r, c=ZINN, w=44): [e.s([(x - r, y - v * r), (x + r, y + v * r)], w, c, False, False) for v in (-1, 1)]
schwimm = lambda t: (6 * math.sin(t * 1.3), 9 * math.sin(t * 2), 1, .03 * math.sin(t * 1.6), 1)

# ── Farben und Orte dieser Folge ──
def neu(oben, unten, s=3, h=1.0, x=540, y=560, r=820, c=(255, 226, 170), k=.55): return [grund(mal(oben, h), mal(unten, h), s, .34), licht(x, y, r, c, k)]
pflaume = lambda s=3, h=1.0, **a: neu((96, 62, 112), (38, 24, 54), s, h, **a)
absinth = lambda s=5, h=1.0, **a: neu((172, 192, 104), (66, 92, 62), s, h, **a)
messing = lambda s=7, h=1.0, **a: neu((234, 188, 104), (142, 88, 54), s, h, **a)
wein = lambda s=9, h=1.0, **a: neu((158, 48, 66), (66, 18, 38), s, h, **a)
nachtb = lambda s=11, h=1.0, **a: neu((52, 78, 132), (20, 26, 58), s, h, **a)
puder = lambda s=13, h=1.0, **a: neu((232, 178, 160), (138, 82, 98), s, h, **a)
MESS, MESS2, ABS, WEIN_, PFL = (224, 174, 82), (146, 96, 44), (150, 176, 84), (168, 44, 60), (84, 54, 100)
UNI, UNIP, STEINF, FLECK = (52, 92, 78), (44, 60, 108), (222, 206, 170), (206, 96, 98)
HKA = dict(h=(236, 208, 186), s=(170, 124, 118), t=(48, 32, 46), l=(156, 86, 84), b=(30, 24, 30))


def joconde(e, f, b=170, h=250):
    """Nur angedeutet: Umriss einer Frau mit gefalteten Händen, ohne Gesichtszüge"""
    s = f.s; p = e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), (138, 146, 104), False); e.in_(p, f([(-b, -h * .1), (-b * .4, -h * .28), (b * .3, -h * .12), (b, -h * .3), (b, h), (-b, h)]), (104, 98, 62)); e.in_(p, f([(-b, h * .12), (b, h * .02), (b, h), (-b, h)]), (84, 62, 44), False)
    e.s(f([(-b * .95, h * .06), (-b * .6, -h * .04), (-b * .8, -h * .14), (-b * .6, -h * .24)]), 11 * s, (190, 170, 110)); e.s(f([(b * .92, -h * .02), (b * .66, -h * .1), (b * .84, -h * .2)]), 11 * s, (170, 180, 140))
    e.in_(p, f([(-b * .34, -h * .1), (-b * .8, h * .2), (-b * .92, h * 1.1), (b * .92, h * 1.1), (b * .84, h * .24), (b * .36, -h * .1)]), (48, 36, 38)); e.in_(p, f(kreis(0, -h * .36, b * .44, h * .36)), (40, 28, 30)); e.in_(p, f([(-b * .44, -h * .36), (b * .44, -h * .36), (b * .5, h * .06), (-b * .5, h * .06)]), (40, 28, 30))
    e.f(f([(-b * .18, -h * .16), (b * .18, -h * .16), (b * .36, h * .08), (0, h * .18), (-b * .36, h * .08)]), (212, 168, 118)); e.f(f(kreis(0, -h * .37, b * .27, h * .235)), (232, 190, 138)); e.in_(np.asarray(f(kreis(0, -h * .37, b * .27, h * .235))), f([(b * .08, -h), (b * .12, 0), (b, 0), (b, -h)]), (190, 140, 96), False); e.s(f([(-b * .1, -h * .25), (0, -h * .235), (b * .12, -h * .262)]), 6 * s, (140, 70, 56))
    for v, c, yy in ((1, (196, 150, 104), .70), (-1, (226, 182, 130), .62)):      # Ärmel, darauf zwei übereinandergelegte Hände
        e.s(f([(v * b * .74, h * .46), (v * b * .62, h * (yy + .10)), (v * b * .30, h * (yy + .02))]), b * .30 * s, (92, 68, 44), True, False); e.f(f(kreis(v * b * .14, h * yy, b * .19, h * .06)), c); [e.s(f([(v * b * .06, h * (yy - .035 + k * .027)), (-v * b * .12, h * (yy - .02 + k * .03)), (-v * b * .30, h * (yy + .016 + k * .03))]), b * .058 * s, c, True, False) for k in range(4)]; [e.s(f([(-v * b * .02, h * (yy - .012 + k * .029)), (-v * b * .28, h * (yy + .032 + k * .03))]), 2.6 * s, (120, 76, 54), False) for k in range(3)]
def rahmen(e, f, b=170, h=250, w=52, bild=True, leer=None):
    """Breiter Goldrahmen; leer = Farbe der Öffnung"""
    s = f.s; B, H_ = b + w, h + w; e.f(f([(-B - 7, -H_ - 7), (B + 7, -H_ - 7), (B + 18, H_ + 20), (-B + 6, H_ + 20)]), (40, 20, 34), False)
    for q, c in (((-B, -H_, B, -h), MESS), ((-B, h, B, H_), mal(MESS, .62))): e.f(f([(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])]), c, False)
    e.f(f([(-B, -H_), (-b, -h), (-b, h), (-B, H_)]), mal(MESS, 1.12), False); e.f(f([(B, -H_), (b, -h), (b, h), (B, H_)]), mal(MESS, .72), False)
    for x in np.linspace(-B + w * .5, B - w * .5, 7): [e.f(f(kreis(x, v * (h + w * .5), w * .2)), MESS2) for v in (-1, 1)]
    for y in np.linspace(-h, h, 8)[1:-1]: [e.f(f(kreis(v * (b + w * .5), y, w * .2)), MESS2) for v in (-1, 1)]
    for v in (-1, 1):
        for u in (-1, 1): e.f(f(kreis(v * (b + w * .5), u * (h + w * .5), w * .56)), mal(MESS, 1.05 if v < 0 else .8)); e.f(f(kreis(v * (b + w * .5), u * (h + w * .5), w * .26)), MESS2)
    e.s(f([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 9 * s, MESS2, False, False)
    if leer: e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), leer, False)
    elif bild: joconde(e, f, b, h)
def wand(L, h=1.0, s=9, boden=True, fleck=False):
    """Rote Salonwand mit Zierleiste"""
    L += wein(s, h, y=480, k=.6); b = E(.4)
    for x in range(-20, 1140, 120): b.s([(x, 0), (x, 1020)], 4, mal((120, 34, 50), h), False, False)
    if boden: kasten(b, -80, 1020, 1160, 1060, MESS2); kasten(b, -80, 1060, 1160, 2000, (70, 42, 44))
    L.append(b)
def haken(e, x, y, s=1.0):
    e.f(kreis(x, y - 16 * s, 24 * s), (60, 30, 40)); e.f(kreis(x - 3, y - 20 * s, 20 * s), MESS); e.f(kreis(x - 6 * s, y - 24 * s, 8 * s), (255, 236, 180)); e.s([(x + 6 * s, y), (x + 8 * s, y + 66 * s), (x + 30 * s, y + 76 * s), (x + 46 * s, y + 40 * s)], 19 * s, (54, 24, 36), True, False); e.s([(x, y), (x, y + 60 * s), (x + 22 * s, y + 70 * s), (x + 38 * s, y + 34 * s)], 15 * s, MESS, True, False)
def leerstelle(e, x=540, y=560, b=230, h=320, s=1.0): kasten(e, x - b, y - h, x + b, y + h, FLECK); e.s([(x - b, y - h), (x + b, y - h), (x + b, y + h), (x - b, y + h), (x - b, y - h)], 7, (120, 34, 50), False, False); [haken(e, x + v * b * .55, y + u * h * .5, s) for v in (-1, 1) for u in (-1, 1)]


def kepi(e, f, c, band=MESS, seite=1):
    p = e.f(f([(-126, -112), (-114, -238), (-60, -262), (60, -262), (114, -238), (126, -112)]), c, False); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), mal(c, .55), False); e.f(f([(-125, -146), (125, -146), (128, -112), (-128, -112)]), band, False); e.f(f([(-134, -116), (0, -96), (134, -116), (112, -84), (0, -64), (-112, -84)]), TINTE); e.f(f(kreis(0, -194, 24)), band); e.f(f(kreis(0, -194, 12)), mal(band, .5))
def schnauz(e, f, c, w=100, h=1.0): e.f(f([(0, 80), (40, 76), (w * .8, 96), (w + 14, 74 * h), (w, 118), (50, 122), (0, 106), (-50, 122), (-w, 118), (-w - 14, 74 * h), (-w * .8, 96), (-40, 76)]), c); [e.s(f([(v * 14, 92), (v * 56, 104)]), 5 * f.s, mal(c, .6)) for v in (-1, 1)]
def bart(e, f, c, lang=0, seite=1, mund="ernst"):
    p = e.f(f([(-122, -10), (-100, 60), (-64, 84), (0, 74), (64, 84), (100, 60), (122, -10), (122, 110), (84, 200 + lang * .5), (0, 236 + lang), (-84, 200 + lang * .5), (-122, 110)]), c); e.in_(p, f([(seite * 40, -100), (seite * 40, 500), (seite * 300, 500), (seite * 300, -100)]), mal(c, .6), False); e.rillen(p, 1.5, 22 * f.s, 6 * f.s, mal(c, .5), .3, 1, 4)
    if mund == "lach": q = e.f(f([(-50, 112), (0, 118), (50, 112), (36, 146), (0, 158), (-36, 146)]), (40, 10, 16)); e.in_(q, f([(-60, 100), (60, 100), (40, 130), (-40, 130)]), (246, 240, 226), False)
    else: e.f(f([(-36, 122), (0, 116), (36, 122), (0, 138)]), (150, 66, 66))
    schnauz(e, f, mal(c, 1.18), 80, 1.2)
def knoepfe(e, f, c=MESS): [e.f(f(kreis(v * 70, y, 17)), c) for v in (-1, 1) for y in (380, 480, 580, 680)]
def zylinder(e, f, c=(46, 36, 54), seite=1, h=230): p = e.f(f([(-108, -110), (-116, -110 - h), (116, -110 - h), (108, -110)]), c, False); e.in_(p, f([(seite * 40, -500), (seite * 40, 0), (seite * 200, 0), (seite * 200, -500)]), mal(c, .55), False); e.f(f([(-110, -156), (110, -156), (108, -112), (-108, -112)]), WEIN_, False); e.f(f([(-190, -126), (0, -104), (190, -126), (150, -92), (0, -76), (-150, -92)]), c)
def melone(e, f, c=(40, 34, 48), seite=1): p = e.f(f([(-120, -100), (-122, -190), (-70, -264), (0, -278), (70, -264), (122, -190), (120, -100)]), c); e.in_(p, f([(seite * 40, -500), (seite * 40, 0), (seite * 200, 0), (seite * 200, -500)]), mal(c, .55), False); e.f(f([(-120, -146), (120, -146), (120, -106), (-120, -106)]), (92, 60, 78), False); e.f(f([(-180, -124), (0, -98), (180, -124), (140, -84), (0, -68), (-140, -84)]), c)
def waerter(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True): mann(e, f, seite, augen, mund, blickx, UNI, (176, 170, 172), dict(HR, b=(150, 144, 146)), koerper=koerper); koerper and knoepfe(e, f); schnauz(e, f, (206, 200, 196), 112, .8); kepi(e, f, mal(UNI, .9))
def polizist(e, f, augen="eng", mund="ernst", blickx=0, seite=1, koerper=True):
    mann(e, f, seite, augen, mund, blickx, UNIP, (60, 42, 40), HR, koerper=koerper)
    if koerper: e.f(f([(-120, 200), (0, 270), (120, 200), (330, 330), (380, 640), (0, 720), (-380, 640), (-330, 330)]), mal(UNIP, .82)); e.s(f([(0, 270), (0, 715)]), 8 * f.s, mal(UNIP, .4)); [e.f(f(kreis(-24, y, 14)), (214, 218, 224)) for y in (340, 440, 540)]
    schnauz(e, f, (70, 46, 42), 92, .9); kepi(e, f, UNIP, (214, 218, 224))
def direktor(e, f, augen="offen", mund="ernst", blickx=0): mann(e, f, 1, augen, "ernst", blickx, (62, 50, 72), (214, 210, 206), dict(HZ, b=(200, 196, 194))); bart(e, f, (226, 220, 214), 60, 1, mund); e.f(f([(-60, 330), (0, 360), (60, 330), (60, 390), (0, 368), (-60, 390)]), WEIN_, False); e.s(f([(50 + 42 * math.cos(a), -12 + 38 * math.sin(a)) for a in np.linspace(0, 6.4, 22)]), 8 * f.s, MESS, True, False); e.s(f([(92, -4), (120, 100), (130, 330)]), 5 * f.s, MESS); zylinder(e, f)
def beroud(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    mann(e, f, seite, augen, "ernst", blickx, (190, 124, 66), (96, 58, 40), HE); bart(e, f, (128, 78, 48), 10, seite, mund); q = e.f(f([(-30, 262), (-150, 210), (-160, 330), (-30, 310), (30, 310), (160, 330), (150, 210), (30, 262)]), (70, 110, 150)); e.f(f(kreis(0, 286, 34)), (48, 80, 118))
    c = (62, 44, 60); p = e.f(f([(-116, -104), (-112, -200), (-60, -244), (0, -222), (66, -246), (114, -200), (116, -104)]), c); e.in_(p, f([(seite * 30, -300), (seite * 200, -300), (seite * 200, 0), (seite * 30, 0)]), mal(c, .6), False); e.f(f([(-118, -146), (118, -146), (116, -108), (-116, -108)]), ABS, False); e.f(f([(-240, -140), (-120, -124), (0, -112), (120, -124), (240, -140), (170, -86), (0, -72), (-170, -86)]), c)
def apoll(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True): mann(e, f, seite, augen, mund, blickx, (96, 100, 72), (70, 44, 38), dict(HZ, b=(70, 44, 38)), br=1.16, koerper=koerper); koerper and (e.f(f([(-60, 280), (0, 306), (60, 280), (64, 350), (0, 322), (-64, 350)]), WEIN_, False), e.f(f(kreis(0, 310, 18)), mal(WEIN_, .6))); e.s(f([(-60, 180), (0, 206), (60, 180)]), 9 * f.s, HZ["s"])
def picasso(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    mann(e, f, seite, augen, mund, blickx, (72, 100, 146), (30, 24, 34), dict(HR, b=(26, 20, 28)), br=1.02, koerper=koerper); e.f(f([(-70, -196), (30, -204), (70, -150), (52, -92), (14, -58), (22, -104), (-20, -132)]), (22, 18, 28))
    if koerper: e.f(f([(-64, 230), (0, 270), (64, 230), (30, 420), (0, 520), (-30, 420)]), WEIN_, False)
def kafka(e, f, augen="gross", blickx=0): mann(e, f, 1, augen, "ernst", blickx, (56, 50, 66), (28, 22, 30), HKA, br=.88); [e.f(f([(v * 98, -46), (v * 138, -66), (v * 146, -6), (v * 122, 44), (v * 100, 34)]), HKA["h"] if v < 0 else HKA["s"]) for v in (-1, 1)]; e.f(f([(-22, 270), (22, 270), (28, 500), (0, 540), (-28, 500)]), (30, 26, 36), False); melone(e, f)
def dieb(e, f, frage=True, c=RISS, rand=(232, 196, 120)):
    """Unbekannter: nur ein Schattenriss"""
    P = [(-420, 1200), (-370, 440), (-280, 290), (-70, 210), (-76, 150), (-112, 70), (-122, -60), (122, -60), (112, 70), (76, 150), (70, 210), (280, 290), (370, 440), (420, 1200)]; Q = [(-128, -50), (-150, -110), (-110, -190), (0, -214), (110, -190), (156, -110), (130, -50)]
    s = f.s; e.s(f(P), 16 * s, rand, False, False); e.s(f(Q), 16 * s, rand); e.f(f(P), c, False); e.f(f(Q), c); e.f(f([(-150, -80), (40, -100), (180, -70), (170, -44), (0, -56), (-140, -48)]), mal(c, .6))
    if frage: ft(e, f, 0, 50, "?", 210, rand)
def handschuh(e, x, y, v, s=1.0, c=(236, 230, 220), aermel=RISS): griff(e, x, y, v, dict(h=c), aermel, s)


def louvre(e, f, tuer=(52, 34, 46), zu=True):
    """Museumsflügel mit Mansarddach, ohne Pyramide"""
    S1, S2, DA = STEINF, mal(STEINF, .66), (76, 92, 122); k = lambda x0, y0, x1, y1, c: e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), c, False)
    k(-520, -60, 520, 300, S2)
    for v in (-1, 1): k(v * 520 - 90, -110, v * 520 + 90, 300, S1); e.f(f([(v * 520 - 100, -110), (v * 520 - 60, -250), (v * 520 + 60, -250), (v * 520 + 100, -110)]), DA, False)
    e.f(f([(-430, -60), (-410, -140), (410, -140), (430, -60)]), DA, False); k(-170, -120, 170, 300, S1); e.f(f([(-190, -120), (-140, -330), (0, -380), (140, -330), (190, -120)]), DA); e.f(f([(-190, -110), (0, -200), (190, -110)]), S1, False); e.f(f([(-120, -122), (0, -176), (120, -122)]), S2, False); k(-6, -470, 6, -370, TINTE); e.f(f([(6, -470), (90, -452), (6, -424)]), WEIN_, False)
    for x in (-370, -290, -210, 210, 290, 370):
        for y in (-20, 130): k(x - 24, y, x + 24, y + 96, (255, 222, 140) if (x + y) % 3 else (62, 60, 88)); e.f(f(kreis(x, y, 24, 20)), (255, 222, 140) if (x + y) % 3 else (62, 60, 88))
    for x in (-136, -80, 80, 136): k(x - 14, -90, x + 14, 300, mal(STEINF, 1.1)); k(x + 4, -90, x + 14, 300, S2)
    k(-52, 90, 52, 300, tuer); e.f(f(kreis(0, 92, 52, 52)), tuer); k(-630, 290, 630, 330, mal(STEINF, .8))
def notredame(e, f, tuerme=(-1, 1), rumpf=True):
    S1, S2 = STEINF, mal(STEINF, .62); k = lambda x0, y0, x1, y1, c: e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), c, False)
    for v in tuerme:
        k(v * 170 - 95, -330, v * 170 + 95, -60, S1); k(v * 170 + 45, -330, v * 170 + 95, -60, S2); k(v * 170 - 106, -350, v * 170 + 106, -322, S1)
        for q in (-38, 38): k(v * 170 + q - 22, -250, v * 170 + q + 22, -70, (56, 40, 66)); e.f(f(kreis(v * 170 + q, -250, 22, 34)), (56, 40, 66))
    if rumpf:
        k(-265, -60, 265, 330, S1); k(215, -60, 265, 330, S2); k(-280, -70, 280, -44, mal(S1, 1.1)); e.f(f(kreis(0, 50, 74)), (56, 40, 66)); e.f(f(kreis(0, 50, 60)), (120, 150, 190)); [e.s(f([(0, 50), (62 * math.cos(a), 50 + 62 * math.sin(a))]), 7 * f.s, (56, 40, 66), False, False) for a in np.arange(12) * math.pi / 6]; e.f(f(kreis(0, 50, 17)), WEIN_); [e.f(f(kreis(x, 128, 9, 14)), S2) for x in range(-230, 240, 32)]; k(-265, 150, 265, 160, S2)
        for x in (-170, 0, 170): e.f(f([(x - 62, 330), (x - 62, 240), (x, 172), (x + 62, 240), (x + 62, 330)]), S2, False); e.f(f([(x - 42, 330), (x - 42, 250), (x, 200), (x + 42, 250), (x + 42, 330)]), (70, 40, 50), False)
def kamera(e, f, tuch=False):
    """Balgenkamera auf Holzstativ"""
    H_ = (142, 84, 56); [e.s(f([(x * .2, 120), (x, 560)]), 24 * f.s, mal(H_, .8), False, False) for x in (-170, 0, 170)]; p = e.f(f([(-150, -140), (150, -140), (150, 140), (-150, 140)]), H_, False); e.in_(p, f([(70, -200), (200, -200), (200, 200), (70, 200)]), mal(H_, .6), False); [e.s(f([(-122 + i * 12, -112 + i * 12), (122 - i * 12, -112 + i * 12), (122 - i * 12, 112 - i * 12), (-122 + i * 12, 112 - i * 12), (-122 + i * 12, -112 + i * 12)]), 6 * f.s, (44, 30, 40), False, False) for i in range(3)]; e.f(f(kreis(0, 0, 80)), MESS); e.f(f(kreis(0, 0, 62)), (34, 30, 46)); e.f(f(kreis(0, 0, 40)), (70, 100, 140)); e.f(f(kreis(-18, -20, 13)), (240, 250, 255))
def kopfchen(e, f, c=(196, 170, 128)):
    """Kleine alte Steinfigur"""
    e.f(f([(-70, 130), (70, 130), (84, 170), (-84, 170)]), mal(c, .5), False); p = e.f(f([(-34, 130), (-38, 74), (-66, 30), (-70, -50), (-40, -110), (0, -122), (40, -110), (70, -50), (66, 30), (38, 74), (34, 130)]), c); e.in_(p, f([(20, -200), (24, 200), (200, 200), (200, -200)]), mal(c, .66), False)
    for v in (-1, 1): e.f(f([(v * 12, -20), (v * 32, -36), (v * 54, -20), (v * 32, -6)]), TINTE); e.s(f([(v * 10, -46), (v * 34, -58), (v * 58, -42)]), 7 * f.s, mal(c, .4)); e.s(f([(v * 70, -30), (v * 88, -10), (v * 72, 16)]), 13 * f.s, mal(c, .8))
    e.s(f([(0, -36), (4, 14)]), 9 * f.s, mal(c, .5)); e.s(f([(-20, 40), (0, 44), (20, 40)]), 8 * f.s, mal(c, .35)); [e.s(f([(-50 + i * 20, -98 - 12 * math.sin(i * .63)), (-46 + i * 19, -66)]), 6 * f.s, mal(c, .5)) for i in range(6)]
def abdruck(e, f, c=(52, 36, 62)):
    """Daumenabdruck: ineinanderliegende Rillen"""
    for i in range(9):
        a, b = 30 + i * 24, 40 + i * 30; P = [(a * math.cos(q) * (1 + .05 * math.sin(3 * q + i)), -20 + b * math.sin(q)) for q in np.linspace(-math.pi - .55 + i * .03, .55 - i * .03 + (.3 if i % 2 else 0), 26)]; e.s(f(P), 13 * f.s, c, True, True)
    [e.s(f([(-150 + i * 8, 130 + i * 30), (0, 90 + i * 34), (150 - i * 8, 130 + i * 30)]), 13 * f.s, c) for i in range(5)]; e.s(f([(0, -30), (4, 10), (-4, 50)]), 13 * f.s, c)
def handschellen(e, f, offen=False):
    for v in (-1, 1): e.s(f([(v * 130 + 84 * math.cos(a), 84 * math.sin(a)) for a in np.linspace(*((.9, 5.2) if offen and v > 0 else (2.5, 7.0)) if offen else (0, 6.4), 26)]), 30 * f.s, (180, 188, 200), True, False); e.f(f([(v * 46 - 22, -26), (v * 46 + 22, -26), (v * 46 + 22, 26), (v * 46 - 22, 26)]), (130, 138, 154), False)
    [e.s(f([(x + 16 * math.cos(a), 11 * math.sin(a)) for a in np.linspace(0, 6.4, 12)]), 7 * f.s, (214, 220, 228), True, False) for x in (-18, 0, 18)]
def sprech(e, x0, y0, x1, y1, zx, zy, c=FELLW): e.f([(x0 + 30, y0), ((x0 + x1) / 2, y0 - 12), (x1 - 30, y0), (x1 + 6, (y0 + y1) / 2), (x1 - 30, y1), ((x0 + x1) / 2, y1 + 10), (x0 + 30, y1), (x0 - 6, (y0 + y1) / 2)], c); m = min(max(zx, x0 + 90), x1 - 90); e.f([(m - 46, y1 - 14), (m + 46, y1 - 14), (zx, zy)], c, False)
def strahler(L, x, y, r=300, k=.5): s = E(.7, True); s.strahl([(x - 60, -40), (x + 60, -40), (x + r, y), (x - r, y)], (255, 236, 180), k); L.append(s)
def zeige(e, x, y, v, C, aermel): arm(e, [(x + v * 60, y + 620), (x + v * 40, y + 330), (x, y + 90)], 124, aermel); e.f(kreis(x, y, 80, 84), SCHWARZ); finger(e, [(x - 50, y - 10), (x - 54, y - 140), (x - 56, y - 260)], 40, C["h"]); e.f(kreis(x, y + 2, 72, 76), C["h"]); [finger(e, [(x - 6 + i * 34, y - 52 + i * 8), (x - 8 + i * 34, y + 4 + i * 6)], 33, C["h"]) for i in range(3)]; finger(e, [(x - 62, y + 40), (x - 10, y + 32), (x + 34, y + 20)], 33, C["h"])
def daecher(L, y, c, tiefe=.3, seed=2):
    r = np.random.default_rng(seed); e = E(tiefe)
    for x in range(-60, 1140, 150): h = r.uniform(60, 190); k = mal(c, r.uniform(.8, 1.15)); kasten(e, x, y - h, x + 148, y + 700, k); e.f([(x - 6, y - h), (x + 20, y - h - 70), (x + 128, y - h - 70), (x + 154, y - h)], mal(k, .6), False); [kasten(e, x + a, y - h - 120, x + a + 18, y - h - 66, mal(k, .8)) for a in (36, 96)]; [kasten(e, x + a, y - h + 30, x + a + 26, y - h + 74, (255, 214, 130)) for a in (26, 92) if r.random() < .7]
    L.append(e)
def tuerf(e, x0, y0, x1, y1, c=(110, 66, 54)):
    kasten(e, x0 - 26, y0 - 26, x1 + 26, y1, mal(c, .5)); kasten(e, x0, y0, x1, y1, c); w = x1 - x0; hh = y1 - y0
    for a, b in ((.08, .45), (.52, .94)): kasten(e, x0 + w * .12, y0 + hh * a, x1 - w * .12, y0 + hh * b, mal(c, .7)); kasten(e, x0 + w * .16, y0 + hh * a + 14, x1 - w * .16, y0 + hh * b - 14, mal(c, 1.15))
    e.f(kreis(x1 - w * .07, y0 + hh * .5, 17), MESS)
def mal_(e, x, y, w, h, i):
    """Fremdes kleines Gemälde"""
    kasten(e, x - w - 18, y - h - 18, x + w + 18, y + h + 18, MESS); kasten(e, x - w - 6, y - h - 6, x + w + 6, y + h + 6, MESS2); c = ((92, 124, 150), (170, 150, 96), (74, 100, 84), (150, 92, 80))[i % 4]; kasten(e, x - w, y - h, x + w, y + h, c)
    if i % 2: e.f([(x - w, y + h), (x - w, y + h * .2), (x - w * .3, y - h * .3), (x + w * .2, y + h * .2), (x + w * .6, y - h * .1), (x + w, y + h * .3), (x + w, y + h)], mal(c, .5), False)
    else: e.f(kreis(x, y - h * .25, w * .34, h * .3), (226, 186, 146)); e.f([(x - w * .7, y + h), (x - w * .4, y + h * .2), (x + w * .4, y + h * .2), (x + w * .7, y + h)], mal(c, .4), False)



# ── Übernommen ──
terra = lambda s=3, h=1.0, **a: neu((214, 112, 74), (112, 50, 44), s, h, **a)
zypr = lambda s=5, h=1.0, **a: neu((112, 154, 104), (36, 68, 54), s, h, **a)
adria = lambda s=7, h=1.0, **a: neu((98, 176, 192), (34, 86, 116), s, h, **a)
ocker = lambda s=9, h=1.0, **a: neu((238, 190, 104), (156, 94, 52), s, h, **a)
kalk = lambda s=11, h=1.0, **a: neu((222, 206, 182), (140, 118, 114), s, h, **a)
paris = lambda s=13, h=1.0, **a: neu((112, 130, 166), (46, 56, 88), s, h, **a)
KITTEL, TERR, ZYP, ADR = (232, 226, 212), (196, 92, 58), (46, 92, 66), (52, 124, 150)
SHAAR = (34, 26, 30)
HP = dict(h=(222, 166, 128), s=(154, 92, 74), t=(52, 28, 38), l=(156, 70, 64), b=(30, 22, 26))
GELB, BLECH = (250, 208, 112), (178, 188, 200)


def zwirbel(e, f, c=SHAAR, k=1.0):
    """Gezwirbelter Schnurrbart"""
    e.f(f([(0, 78), (36, 72), (84, 92), (122, 84), (142, 54), (150, 70), (136, 108), (92, 122), (44, 116), (0, 100), (-44, 116), (-92, 122), (-136, 108), (-150, 70), (-142, 54), (-122, 84), (-84, 92), (-36, 72)]), c)
def peruggia(e, f, augen="offen", mund="ernst", blickx=0, seite=1, farbe=KITTEL, tuch=True, koerper=True):
    mann(e, f, seite, augen, mund, blickx, farbe, SHAAR, HP, koerper=koerper)
    if koerper and tuch: e.f(f([(-92, 186), (0, 236), (92, 186), (104, 236), (0, 300), (-104, 236)]), TERR); e.f(f([(-20, 280), (22, 280), (54, 380), (6, 350), (-40, 384)]), mal(TERR, .8), False)
    e.s(f([(-20, -206), (10, -160), (60, -132)]), 7 * f.s, (96, 80, 92)); zwirbel(e, f)
def klempner(e, f, augen="offen", mund="froh", blickx=0, seite=1, koerper=True):
    C = dict(HR, b=(150, 84, 44)); mann(e, f, seite, augen, "ernst", blickx, (70, 108, 150), (190, 104, 54), C, koerper=koerper, br=1.12)
    if koerper: [e.f(f([(v * 110, 240), (v * 180, 280), (v * 170, 560), (v * 120, 560)]), (44, 70, 104), False) for v in (-1, 1)]; e.f(f([(-180, 520), (180, 520), (200, 1300), (-200, 1300)]), (44, 70, 104), False); [e.f(f(kreis(v * 146, 548, 19)), MESS) for v in (-1, 1)]
    bart(e, f, (200, 112, 58), 0, seite, mund); e.f(f([(-136, -92), (-152, -170), (-70, -236), (60, -240), (152, -170), (136, -92)]), (96, 70, 60)); e.f(f([(-150, -100), (0, -78), (150, -100), (120, -64), (0, -50), (-120, -64)]), (56, 40, 40))
def brille(e, f, c=MESS): [e.s(f([(v * 50 + 40 * math.cos(a), -12 + 36 * math.sin(a)) for a in np.linspace(0, 6.4, 22)]), 8 * f.s, c, True, False) for v in (-1, 1)]; e.s(f([(-12, -16), (0, -24), (12, -16)]), 8 * f.s, c)
def geri(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    """Kunsthändler: rund, Fliege, Kneifer, Spitzbart"""
    c = (150, 146, 146); mann(e, f, seite, augen, mund, blickx, ZYP, c, dict(HR, b=(110, 104, 108)), br=1.18); e.f(f([(-62, 268), (0, 296), (62, 268), (66, 340), (0, 312), (-66, 340)]), TERR, False); e.f(f(kreis(0, 304, 18)), mal(TERR, .6)); brille(e, f)
    e.f(f([(-26, 160), (26, 160), (14, 226), (0, 250), (-14, 226)]), c); schnauz(e, f, c, 70, 1.3)
def poggi(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    """Museumsdirektor: schmal, dunkler Vollbart, Hut"""
    c = (74, 48, 42); mann(e, f, seite, augen, "ernst", blickx, (74, 66, 104), c, HE, br=.94); bart(e, f, c, 20, seite, mund); e.f(f([(-40, 290), (40, 290), (26, 560), (0, 600), (-26, 560)]), MESS, False); melone(e, f, (62, 52, 86), seite)
def richter(e, f, augen="eng", mund="ernst", blickx=0):
    c = (222, 216, 210); mann(e, f, 1, augen, "ernst", blickx, (44, 34, 48), c, dict(HZ, b=(190, 184, 180))); bart(e, f, c, 40, 1, mund); e.f(f([(-60, 276), (60, 276), (80, 520), (0, 560), (-80, 520)]), FELLW); [e.s(f([(x, 300), (x * 1.2, 520)]), 6 * f.s, (170, 160, 160)) for x in (-30, 0, 30)]
    k = (44, 34, 48); p = e.f(f([(-120, -104), (-140, -250), (140, -250), (120, -104)]), k, False); e.in_(p, f([(40, -400), (40, 0), (300, 0), (300, -400)]), mal(k, .55), False); e.f(f([(-121, -150), (121, -150), (118, -108), (-118, -108)]), MESS, False)
def leonardo(e, f, augen="offen", mund="ernst", blickx=0):
    c = (218, 210, 200); mann(e, f, 1, augen, "ernst", blickx, (126, 62, 60), c, dict(HZ, b=(196, 188, 180)), "frau"); bart(e, f, c, 200, 1, mund); k = (96, 44, 52); p = e.f(f([(-134, -84), (-176, -150), (-110, -240), (20, -262), (150, -226), (180, -140), (134, -84), (0, -122)]), k); e.in_(p, f([(40, -400), (30, 0), (300, 0), (300, -400)]), mal(k, .6), False)
def geher(e, f, farbe=KITTEL, kopf_=True, bild=False):
    """Peruggia von der Seite, geht nach rechts; Fuß bei y 400"""
    s = f.s; H_ = (54, 50, 74); e.s(f([(-14, 150), (-66, 280), (-120, 376)]), 58 * s, mal(H_, .7), True, False); e.s(f([(20, 150), (86, 264), (74, 380)]), 58 * s, H_, True, False); e.s(f([(-128, 372), (-70, 396)]), 34 * s, TINTE, True, False); e.s(f([(66, 388), (136, 390)]), 34 * s, TINTE, True, False)
    p = e.f(f([(-66, -112), (56, -112), (92, 20), (108, 220), (-110, 220), (-90, 20)]), farbe); e.in_(p, f([(-200, -200), (-30, -200), (-46, 300), (-200, 300)]), mal(farbe, .62), False); e.f(f([(-40, -128), (52, -128), (60, -92), (-46, -92)]), TERR, False)
    if kopf_: e.f(f(kreis(8, -188, 60, 68)), HP["h"]); e.f(f([(58, -204), (92, -176), (58, -164)]), HP["h"], False); e.f(f([(-58, -160), (-66, -230), (-10, -272), (50, -254), (62, -222), (6, -228), (-18, -190), (-26, -150)]), SHAAR); e.f(f(kreis(38, -198, 8)), SCHWARZ); e.s(f([(24, -216), (54, -218)]), 7 * s, SHAAR); e.f(f([(30, -158), (74, -162), (98, -176), (88, -148), (40, -140)]), SHAAR)
    if bild: rahmen(e, form(*f([(70, 44)])[0], .40 * s, dreh=.08))
    e.s(f([(-30, -60), (6, 50), (120, 62)] if bild else [(-10, -70), (30, 40), (80, 100)]), 50 * s, SCHWARZ, True, False); e.s(f([(-30, -60), (6, 50), (120, 62)] if bild else [(-10, -70), (30, 40), (80, 100)]), 42 * s, farbe, True, False); e.f(f(kreis(*((130, 62) if bild else (88, 108)), 27)), HP["h"])
def tafel_(e, f, dreh=0, b=170, h=250):
    """Die Holztafel ohne Rahmen"""
    e.f(f([(-b + 6, -h + 10), (b + 14, -h + 10), (b + 14, h + 18), (-b + 6, h + 18)]), (44, 24, 34), False); e.f(f([(-b - 9, -h - 9), (b + 9, -h - 9), (b + 9, h + 9), (-b - 9, h + 9)]), (150, 100, 62), False); joconde(e, f, b, h)
def eiffel(e, x, y, s, c=(66, 60, 86)):
    f = form(x, y, s); e.f(f([(-8, -620), (8, -620), (24, -330), (60, -170), (130, 0), (70, 0), (0, -70), (-70, 0), (-130, 0), (-60, -170), (-24, -330)]), c, False); [e.f(f([(-a, y0), (a, y0), (a, y0 + 16), (-a, y0 + 16)]), mal(c, .6), False) for a, y0 in ((36, -330), (74, -176))]; e.s(f([(0, -700), (0, -610)]), 8 * s, c, False)
def florenz(L, y=900, s=1.0, tiefe=.6, x=560):
    """Domkuppel, Glockenturm, Ziegeldächer, Zypressen"""
    e = E(tiefe); f = form(x, y, s); M_, M2, Z_ = (240, 224, 196), (188, 160, 140), (206, 92, 56)
    e.f(f([(-330, -40), (-330, -560), (-230, -560), (-230, -40)]), M_, False); e.f(f([(-262, -40), (-262, -560), (-230, -560), (-230, -40)]), M2, False); e.f(f([(-344, -556), (-216, -556), (-216, -586), (-344, -586)]), M2, False); [e.f(f([(-298, y0), (-264, y0), (-264, y0 + 74), (-298, y0 + 74)]), (74, 56, 72), False) for y0 in (-520, -400, -280, -170)]
    e.f(f([(-150, -40), (-150, -270), (190, -270), (190, -40)]), M_, False); e.f(f([(110, -40), (110, -270), (190, -270), (190, -40)]), M2, False); [e.f(f(kreis(a, -212, 27)), (74, 56, 72)) for a in (-90, 20, 130)]
    p = e.f(f([(-160, -270), (-150, -390), (-90, -510), (20, -580), (130, -510), (190, -390), (200, -270)]), Z_); e.in_(p, f([(90, -700), (110, -200), (300, -200), (300, -700)]), mal(Z_, .66), False); [e.s(f([(20 + a * 1.0, -272), (20 + a * .86, -400), (20 + a * .4, -520), (20, -576)]), 12 * s, M_, True, False) for a in (-150, -80, 0, 80, 150)]; e.f(f([(-8, -570), (48, -570), (42, -650), (20, -690), (-2, -650)]), M_, False); e.f(f(kreis(20, -700, 13)), MESS)
    r = np.random.default_rng(5)
    for i, a in enumerate(range(-640, 640, 128)): h = r.uniform(60, 130); k = mal(((236, 190, 130), (226, 160, 116), (240, 208, 160))[i % 3], .92); e.f(f([(a, 900), (a, -h), (a + 126, -h), (a + 126, 900)]), k, False); e.f(f([(a - 12, -h), (a + 20, -h - 48), (a + 106, -h - 48), (a + 138, -h)]), mal(Z_, .85 + .1 * (i % 2)), False); [e.f(f([(a + q, -h + 30), (a + q + 26, -h + 30), (a + q + 26, -h + 76), (a + q, -h + 76)]), (86, 60, 70), False) for q in (24, 78)]
    for a in (-440, 330, 420): e.f(f([(a - 32, 60), (a - 38, -90), (a, -330), (a + 38, -90), (a + 32, 60)]), (36, 74, 54))
    L.append(e)
def koffer(e, f, auf=True, bild=True):
    """Koffer mit doppeltem Boden, darin die Tafel"""
    K_ = (142, 88, 58); s = f.s
    if auf: e.f(f([(-330, -20), (-300, -470), (300, -470), (330, -20)]), mal(K_, .75), False); e.f(f([(-296, -40), (-272, -440), (272, -440), (296, -40)]), (196, 150, 110), False); [e.s(f([(x, -430), (x * 1.08, -50)]), 7 * s, (170, 122, 90), False, False) for x in (-160, 0, 160)]
    e.f(f([(-350, -20), (350, -20), (370, 330), (-370, 330)]), K_, False); e.f(f([(-350, -20), (350, -20), (352, 26), (-352, 26)]), mal(K_, .5), False); [e.f(f([(x - 26, -20), (x + 26, -20), (x + 28, 330), (x - 28, 330)]), mal(K_, .6), False) for x in (-220, 220)]; [e.f(f([(x - 22, 20), (x + 22, 20), (x + 22, 70), (x - 22, 70)]), MESS, False) for x in (-220, 220)]; e.s(f([(-80, 170), (-60, 120), (60, 120), (80, 170)]), 24 * s, mal(K_, .4), True, False)
def schein_(L, x, y, r=520, k=.9, t=.9, c=(255, 214, 120)): l = E(t, True, mitte=(x, y), weg=lambda q: (0, 0, 1, 0, .75 + .25 * math.sin(q * 4))); l.schein(x, y, r, c, k); L.append(l)
def boden(L, y, c, t=.6): b = E(t); kasten(b, -80, y, 1160, 2000, c); kasten(b, -80, y, 1160, y + 12, mal(c, 1.4)); L.append(b)
def telefon(e, f):
    """Kurbelapparat"""
    c = (40, 34, 48); e.f(f([(-190, 260), (-130, 60), (130, 60), (190, 260)]), c, False); e.f(f([(-210, 250), (210, 250), (210, 300), (-210, 300)]), MESS2, False); e.f(f(kreis(0, 170, 74)), MESS); e.f(f(kreis(0, 170, 52)), PAPIER); e.f(f(kreis(0, 170, 26)), mal(MESS, .7)); e.f(f([(-24, 60), (24, 60), (24, -30), (-24, -30)]), c, False); [e.s(f([(v * 24, -10), (v * 110, -20), (v * 118, -64)]), 20 * f.s, MESS, True, False) for v in (-1, 1)]; e.s(f([(180, 190), (270, 190), (270, 130)]), 18 * f.s, MESS, False, False)
def hoerer(e, f): c = (40, 34, 48); e.s(f([(-180, 0), (180, 0)]), 48 * f.s, c, False, False); [(e.f(f([(v * 150, -30), (v * 236, -30), (v * 250, 84), (v * 136, 84)]), c), e.f(f([(v * 134, 76), (v * 252, 76), (v * 252, 100), (v * 134, 100)]), MESS, False)) for v in (-1, 1)]
def italien(e, f, c=ZYP):
    P = [(-230, -330), (-150, -400), (-20, -430), (90, -400), (110, -340), (40, -300), (50, -220), (120, -120), (190, 10), (290, 80), (270, 116), (380, 200), (430, 280), (380, 262), (300, 236), (270, 290), (304, 350), (250, 440), (212, 430), (232, 350), (196, 270), (130, 200), (50, 110), (-20, 20), (-70, -90), (-90, -180), (-130, -230), (-200, -230)]; e.f(f([(x + 12, y + 16) for x, y in P]), (26, 62, 86)); p = e.f(f(P), c); e.rillen(p, .6, 26 * f.s, 7 * f.s, mal(c, .7), 0, .6, 4); [e.f(f(Q), c) for Q in ([(60, 446), (200, 436), (172, 530), (70, 486)], [(-160, 150), (-96, 140), (-84, 280), (-146, 290)])]
def maultier(e, f, c=(134, 104, 84)):
    s = f.s; [e.s(f([(x, 60), (x + d, 170), (x + d * .4, 270)]), 40 * s, mal(c, k), True, False) for x, d, k in ((-120, -30, .6), (110, 30, .6), (-90, 30, .9), (140, -20, .9))]; p = e.f(f([(-190, -60), (-60, -84), (120, -76), (180, -20), (160, 90), (0, 112), (-170, 90), (-210, 10)]), c); e.in_(p, f([(-300, 50), (300, 40), (300, 200), (-300, 200)]), mal(c, .66), False); e.f(f([(110, -40), (190, -190), (250, -210), (240, -120), (180, 50)]), c); e.f(f([(196, -226), (260, -232), (350, -140), (336, -96), (290, -98), (220, -140)]), c); e.f(f([(330, -140), (356, -132), (340, -92), (306, -96)]), mal(c, .55)); [e.f(f([(x, -216), (x - 16, -300), (x + 8, -330), (x + 26, -220)]), mal(c, k)) for x, k in ((224, .7), (196, 1))]; e.f(f(kreis(270, -182, 9)), SCHWARZ); e.s(f([(-196, -40), (-250, 20), (-240, 100)]), 16 * s, mal(c, .5)); e.s(f([(186, -196), (150, -120), (128, -60)]), 22 * s, mal(c, .4))
def gitter(e, y0=-40, y1=2000, c=(56, 54, 72)): [(e.s([(x, y0), (x, y1)], 34, mal(c, .5), False, False), e.s([(x - 5, y0), (x - 5, y1)], 16, mal(c, 1.6), False, False)) for x in range(110, 1080, 172)]
def scheibe(e, f, b=230, h=310):
    [e.f(f([(a, -h), (a + 56, -h), (a - 150, h), (a - 206, h)]), (226, 246, 248, 70), False) for a in (-10, 100, 170)]; e.s(f([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 22 * f.s, (150, 176, 186), False, False); [e.f(f(kreis(u * b, v * h, 26)), BLECH) for u in (-1, 1) for v in (-1, 1)]; [e.s(f([(u * b - 14, v * h - 10), (u * b + 14, v * h + 10)]), 7 * f.s, (70, 76, 94), False, False) for u in (-1, 1) for v in (-1, 1)]
def dreher(e, x, y, v=1): e.s([(x, y), (x + v * 120, y + 60)], 18, BLECH, False, False); e.s([(x + v * 116, y + 58), (x + v * 250, y + 124)], 54, TERR, False, False); arm(e, [(x + v * 560, y + 560), (x + v * 420, y + 350), (x + v * 250, y + 160)], 118, KITTEL); e.f(kreis(x + v * 200, y + 112, 70, 66), SCHWARZ); [finger(e, [(x + v * (212 + i * 6), y + 150 - i * 12), (x + v * (130 + i * 26), y + 44 + i * 24)], 34, HP["h"]) for i in range(4)]; e.f(kreis(x + v * 226, y + 134, 52), HP["h"])


def handy(e, f, h=430): e.f(f([(-240, -h), (240, -h), (262, -h + 24), (262, h - 24), (240, h), (-240, h), (-262, h - 24), (-262, -h + 24)]), TINTE, False); e.f(f([(-236, -h + 30), (236, -h + 30), (236, h - 30), (-236, h - 30)]), (244, 236, 218), False)

# ── Neu in dieser Folge ──
radium = lambda s=3, h=1.0, **a: neu((142, 206, 116), (28, 78, 62), s, h, **dict(dict(c=(214, 255, 170)), **a))
tinteb = lambda s=5, h=1.0, **a: neu((74, 100, 164), (22, 28, 66), s, h, **dict(dict(c=(190, 210, 255)), **a))
kupfer = lambda s=7, h=1.0, **a: neu((226, 142, 92), (110, 54, 48), s, h, **a)
creme = lambda s=9, h=1.0, **a: neu((234, 220, 190), (146, 126, 118), s, h, **a)
flieder = lambda s=11, h=1.0, **a: neu((168, 146, 194), (72, 56, 100), s, h, **a)
rauchg = lambda s=13, h=1.0, **a: neu((124, 124, 142), (46, 44, 64), s, h, **a)
RAD, RAD2, KUPF, TB, KLEID = (178, 246, 130), (70, 140, 82), (196, 110, 66), (48, 66, 124), (58, 54, 78)
HC = dict(h=(242, 212, 190), s=(182, 130, 122), t=(58, 38, 54), l=(178, 82, 84), b=(112, 84, 66)); CHAAR = (168, 142, 116)
HE1 = dict(h=(230, 184, 152), s=(162, 106, 92), t=(50, 30, 42), l=(158, 78, 74), b=(40, 28, 30)); EHAAR = (50, 38, 44)
HL = dict(h=(234, 192, 164), s=(166, 112, 100), t=(50, 30, 42), l=(158, 78, 74), b=(66, 44, 38))


def P_(L, tiefe=1.0, mitte=(540, 700), weg=None, **k): e = E(tiefe, mitte=mitte, weg=weg, **k); L.append(e); return e
auf_ = lambda t0=0, d=.3: (lambda t: (0, 0, .3 + .7 * weich((t - t0) / d), 0, weich((t - t0) / (d * .5))))
def curie(e, f, augen="offen", mund="ernst", blickx=0, seite=1, farbe=KLEID, koerper=True):
    """Marie Curie: krauses, hochgestecktes Haar, schwarzes Kleid mit Stehkragen"""
    s = f.s; H2 = mal(CHAAR, .55); r = np.random.default_rng(4)
    e.f(f(kreis(4, -262, 66, 50)), CHAAR); e.in_(np.asarray(f(kreis(4, -262, 66, 50))), f([(seite * 14, -400), (seite * 200, -400), (seite * 200, -100), (seite * 14, -100)]), H2, False); e.s(f([(-44, -262), (0, -286), (50, -258)]), 6 * s, H2)
    e.f(f([(-108, 46), (-150, 10), (-172, -70), (-154, -166), (-84, -230), (0, -246), (84, -230), (154, -166), (172, -70), (150, 10), (108, 46)]), CHAAR)
    if koerper:
        hals(e, f, HC); gewand(e, f, farbe, seite, farbe); e.f(f([(-62, 176), (62, 176), (84, 262), (0, 300), (-84, 262)]), mal(farbe, 1.35), False); e.s(f([(-64, 178), (0, 192), (64, 178)]), 14 * s, FELLW); e.f(f([(-60, 262), (60, 262), (30, 620), (0, 660), (-30, 620)]), mal(farbe, 1.35)); [e.f(f(kreis(0, y, 9)), mal(farbe, .5)) for y in range(330, 620, 56)]; e.f(f(kreis(0, 258, 21, 17)), MESS); e.f(f(kreis(0, 258, 12, 9)), RAD2)
    kopf(e, f, HC, seite, augen, mund, blickx, .9)
    p = e.f(f([(-112, 26), (-138, -20), (-158, -80), (-138, -164), (-74, -220), (0, -232), (74, -220), (138, -164), (158, -80), (138, -20), (112, 26), (100, -44), (72, -98), (30, -122), (0, -142), (-34, -120), (-74, -96), (-100, -44)]), CHAAR); e.in_(p, f([(seite * 50, -300), (seite * 60, 60), (seite * 300, 60), (seite * 300, -300)]), H2, False)
    for a in np.linspace(-1.5, 1.5, 17): e.s(f([(96 * math.sin(a), -70 - 62 * math.cos(a)), (128 * math.sin(a + .1), -74 - 104 * math.cos(a + .1)), (150 * math.sin(a), -76 - 146 * math.cos(a))]), 6 * s, mal(CHAAR, 1.28 if a * seite < .2 else .8))
    for a in np.linspace(-1.9, 1.9, 13): e.s(f([(152 * math.sin(a), -78 - 150 * math.cos(a)), (176 * math.sin(a + .08), -80 - 172 * math.cos(a + .08)), (178 * math.sin(a + .2), -82 - 186 * math.cos(a + .2))]), 5 * s, CHAAR)
def einstein(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Einstein mit 32: dunkle Locken, dichter Schnurrbart, Anzug mit Schlips"""
    s = f.s; r = np.random.default_rng(6); K_ = (112, 92, 78)
    Q = [((r.uniform(196, 222) if i % 2 else r.uniform(170, 186)) * math.sin(a), -44 - (r.uniform(196, 222) if i % 2 else r.uniform(172, 188)) * math.cos(a)) for i, a in enumerate(np.linspace(-1.8, 1.8, 31))]; e.f(f(Q + [(112, 40), (-112, 40)]), EHAAR)
    if koerper: rock(e, f, K_, seite); e.f(f([(-24, 330), (24, 330), (36, 560), (0, 610), (-36, 560)]), TB, False); e.f(f([(-28, 300), (28, 300), (20, 346), (-20, 346)]), mal(TB, 1.3), False)
    kopf(e, f, HE1, seite, augen, mund if mund == "auf" else "ernst", blickx, 1.04)
    p = e.f(f([(-120, 6), (-140, -80), (-116, -180), (-40, -222), (50, -224), (124, -176), (144, -80), (120, 6), (106, -66), (80, -124), (30, -106), (0, -138), (-34, -108), (-76, -126), (-104, -70)]), EHAAR)
    for a in np.linspace(-1.5, 1.5, 15): e.s(f([(110 * math.sin(a), -60 - 80 * math.cos(a)), (150 * math.sin(a + .16), -56 - 130 * math.cos(a + .16)), (176 * math.sin(a - .04), -50 - 158 * math.cos(a - .04))]), 8 * s, (98, 78, 84))
    e.f(f([(0, 74), (40, 74), (82, 98), (86, 124), (40, 122), (0, 114), (-40, 122), (-86, 124), (-82, 98), (-40, 74)]), EHAAR); [e.s(f([(x * .6, 82), (x, 116)]), 4 * s, (98, 78, 84)) for x in (-60, -36, -12, 12, 36, 60)]
    if mund == "froh": e.s(f([(-46, 134), (0, 152), (46, 134)]), 9 * s, HE1["l"]); [e.s(f([(v * 58, 20), (v * 88, 26), (v * 102, 10)]), 5 * s, HE1["s"]) for v in (-1, 1)]
def langevin(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    """Bürstenhaar, gezwirbelter Schnurrbart"""
    mann(e, f, seite, augen, mund, blickx, (74, 92, 84), (92, 62, 48), HL, br=.96); p = e.f(f([(-116, -70), (-124, -160)] + [(x, -(236 if i % 2 else 262)) for i, x in enumerate(range(-104, 120, 26))] + [(124, -160), (116, -70), (70, -132), (-70, -132)]), (92, 62, 48), False); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), (54, 36, 34), False); zwirbel(e, f, (76, 50, 42), .9)
    e.f(f([(-56, 278), (0, 302), (56, 278), (60, 344), (0, 318), (-60, 344)]), KUPF, False)
def arrhenius(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    """Mitglied des Komitees: rundlich, heller Schnurrbart, Zwicker"""
    c = (206, 176, 122); mann(e, f, seite, augen, mund, blickx, (56, 60, 92), c, dict(HR, b=(170, 138, 92)), br=1.2); schnauz(e, f, c, 88, 1.1); brille(e, f); e.f(f([(-60, 276), (0, 300), (60, 276), (64, 344), (0, 318), (-64, 344)]), FELLW, False)
def koenig(e, f, augen="offen", mund="froh", blickx=0, seite=1):
    c = (206, 202, 196); mann(e, f, seite, augen, "ernst", blickx, (44, 62, 122), c, dict(HZ, b=(180, 172, 166))); schnauz(e, f, c, 100, .9); e.f(f([(-124, -110), (-150, -270), (-80, -200), (0, -300), (80, -200), (150, -270), (124, -110)]), MESS, False); [e.f(f(kreis(x, y, 16)), KUPF) for x, y in ((-150, -274), (0, -304), (150, -274))]; e.f(f([(-126, -146), (126, -146), (124, -108), (-124, -108)]), mal(MESS, .7), False); e.f(f([(-250, 300), (-180, 262), (190, 900), (90, 900)]), (238, 200, 80), False); knoepfe(e, f)
def kind(e, f, haar, farbe, augen="gross", mund="ernst", blickx=0, schleife=KUPF):
    """Tochter mit Zöpfen"""
    e.f(f([(-116, -60), (-156, 40), (-150, 250), (-96, 260), (-84, 60), (84, 60), (96, 260), (150, 250), (156, 40), (116, -60)]), haar); mann(e, f, 1, augen, mund, blickx, farbe, haar, HC, br=1.0); [e.f(f([(v * 122, 220), (v * 180, 190), (v * 180, 256), (v * 122, 230), (v * 70, 256), (v * 70, 190)]), schleife, False) for v in (-1, 1)]
def medaille(e, f, jahr=None, band=False):
    """Goldmünze mit Kopf im Profil und Lorbeer"""
    s = f.s
    if band: [e.f(f([(v * 34, -150), (v * 120, -470), (v * 30, -470), (-v * 20, -150)]), (WEIN_, mal(WEIN_, 1.3))[(v + 1) // 2], False) for v in (-1, 1)]; e.f(f(kreis(0, -182, 26)), MESS2)
    e.f(f(kreis(8, 10, 170, n=40)), (70, 40, 34)); e.f(f(kreis(0, 0, 168, n=40)), mal(MESS, .72)); e.f(f(kreis(-3, -3, 156, n=40)), (246, 204, 104)); e.f(f(kreis(0, 0, 132, n=40)), mal(MESS, .98))
    c = mal(MESS2, .92); e.f(f([(-46, 92), (-40, 48), (-58, 20), (-62, -40), (-30, -84), (16, -88), (44, -60), (46, -34), (64, -2), (46, 8), (50, 22), (42, 30), (46, 46), (20, 58), (14, 74), (34, 100)]), c); e.f(f([(46, 46), (26, 84), (-6, 60), (-10, 20), (20, 30)]), mal(c, .75))
    for v in (-1, 1): [e.f(f([(v * 118 * math.sin(a), 118 * math.cos(a)), (v * 134 * math.sin(a + .1), 134 * math.cos(a + .1)), (v * 122 * math.sin(a + .2), 122 * math.cos(a + .2)), (v * 104 * math.sin(a + .1), 104 * math.cos(a + .1))]), c) for a in np.arange(.2, 2.5, .27)]
    if jahr: e.f(f([(-104, 118), (104, 118), (104, 196), (-104, 196)]), PAPIER, False); e.s(f([(-104, 118), (104, 118), (104, 196), (-104, 196), (-104, 118)]), 6 * s, TINTE, False, False); ft(e, f, 0, 155, jahr, 74)
def kolben(e, f, c=RAD, voll=.5, text=None):
    """Glaskolben mit leuchtender Flüssigkeit"""
    s = f.s; G = [(-34, -250), (-34, -100), (-90, -10), (-168, 130), (-150, 190), (150, 190), (168, 130), (90, -10), (34, -100), (34, -250)]; p = e.f(f(G), (214, 232, 226, 120), False); h = 190 - 330 * voll; e.in_(p, f([(-300, h), (300, h), (300, 300), (-300, 300)]), c + (255,), False); e.in_(p, f([(70, h), (300, h), (300, 300), (120, 300)]), mal(c, .66) + (255,), False); e.s(f(G + G[:1]), 11 * s, FELLW, False, False); e.s(f([(-50, -254), (50, -254)]), 20 * s, FELLW, False, False); [e.f(f(kreis(x, y, q)), mal(c, 1.3)) for x, y, q in ((-60, 120, 14), (20, 90, 10), (60, 150, 17), (-20, 160, 9)) if y > h + 20]; e.s(f([(-104, 60), (-130, 120)]), 9 * s, (255, 255, 250))
    if text: ft(e, f, 0, 122, text, 116, (22, 50, 40))
def zeitung(e, f, titel, unter="", g=110, bild=None, col=ZINN):
    e.f(f([(-300, -386), (310, -386), (310, 400), (-300, 400)]), (46, 30, 44), False); e.f(f([(-306, -396), (300, -396), (300, 390), (-306, 390)]), (240, 230, 206), False); ft(e, f, 0, -300, titel, g, TINTE); e.s(f([(-270, -226), (264, -226)]), 6 * f.s, TINTE, False, False)
    if unter: ft(e, f, 0, -166, unter, 74, col)
    [e.s(f([(v * 148 - 116, y), (v * 148 + 116, y)]), 8 * f.s, (150, 134, 130), False, False) for v in (-1, 1) for y in range(-90, 380, 42) if not (bild and y < 260)]
    if bild: e.f(f([(-250, -108), (244, -108), (244, 244), (-250, 244)]), (186, 172, 156), False); bild(e, form(*f([(-3, 74)])[0], f.s * .56))
def herz_(e, f, c=ZINN, riss=False): p = e.f(f([(0, 150), (-110, 50), (-150, -40), (-110, -116), (-46, -112), (0, -60), (46, -112), (110, -116), (150, -40), (110, 50)]), c); e.in_(p, f([(50, -200), (60, 200), (300, 200), (300, -200)]), mal(c, .66)); e.s(f([(-108, -40), (-84, -80)]), 14 * f.s, (255, 200, 190)); riss and e.s(f([(0, -70), (24, -20), (-18, 20), (14, 60), (0, 140)]), 14 * f.s, TINTE, False)
def haus(e, f, an=(1,), c=(214, 186, 156)):
    k = lambda x0, y0, x1, y1, q: e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), q, False); k(-300, -300, 300, 330, c); k(180, -300, 300, 330, mal(c, .7)); e.f(f([(-340, -290), (-240, -480), (240, -480), (340, -290)]), (74, 66, 96), False); k(130, -570, 190, -430, mal(c, .6))
    for i, (x, y) in enumerate(((-190, -200), (0, -200), (190, -200), (-190, 40), (190, 40))): k(x - 56, y - 10, x + 56, y + 130, mal(c, .5)); k(x - 44, y, x + 44, y + 120, (255, 220, 130) if i in an else (60, 62, 92)); k(x - 4, y, x + 4, y + 120, mal(c, .5)); k(x - 44, y + 56, x + 44, y + 62, mal(c, .5))
    k(-60, 70, 60, 330, (92, 54, 50)); e.f(f(kreis(38, 210, 9)), MESS)
def institut(e, f):
    """Kuppelbau der Akademie in Paris"""
    k = lambda x0, y0, x1, y1, q: e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), q, False); S1, S2 = STEINF, mal(STEINF, .66); k(-520, 0, 520, 320, S2); [k(v * 470 - 80, -60, v * 470 + 80, 320, S1) for v in (-1, 1)]; k(-230, -40, 230, 320, S1); e.f(f([(-250, -40), (0, -170), (250, -40)]), S1, False); e.f(f([(-170, -56), (0, -140), (170, -56)]), S2, False); k(-150, -260, 150, -120, S1); [k(x - 16, -240, x + 16, -140, (62, 60, 88)) for x in (-100, -34, 34, 100)]; p = e.f(f([(-168, -256), (-150, -380), (-70, -470), (0, -490), (70, -470), (150, -380), (168, -256)]), (84, 100, 132)); e.in_(p, f([(50, -600), (70, -200), (300, -200), (300, -600)]), (50, 60, 88), False); [e.s(f([(x, -262), (x * .8, -390), (0, -488)]), 8 * f.s, MESS) for x in (-110, -40, 40, 110)]; k(-34, -560, 34, -480, S1); e.f(f([(-40, -556), (0, -630), (40, -556)]), (84, 100, 132), False); k(-3, -690, 3, -620, MESS)
    for x in (-190, -90, 90, 190): k(x - 18, -36, x + 18, 320, mal(STEINF, 1.1)); k(x + 6, -36, x + 18, 320, S2)
    k(-54, 90, 54, 320, (70, 40, 44)); [k(x - 24, 70, x + 24, 180, (62, 60, 88)) for x in (-370, -300, 300, 370)]
def akademiker(e, f, c, mund="ernst"):
    mann(e, f, 1, "eng", "ernst", 0, (44, 58, 60), c, dict(HZ, b=mal(c, .86))); bart(e, f, c, 50, 1, mund)
    for v in (-1, 1): e.s(f([(v * 60, 300), (v * 90, 500), (v * 80, 760)]), 16 * f.s, (110, 170, 90)); [e.f(f(kreis(v * (118 if i % 2 else 48), 320 + i * 60, 18, 10)), (110, 170, 90)) for i in range(7)]
def umschlag(e, f, siegel=ZINN): e.f(f([(-206, -126), (214, -126), (214, 142), (-206, 142)]), (52, 32, 44), False); e.f(f([(-210, -136), (210, -136), (210, 136), (-210, 136)]), PAPIER, False); e.s(f([(-206, -130), (0, 30), (206, -130)]), 9 * f.s, (150, 124, 110), False, False); e.f(f(kreis(0, 24, 36)), siegel); e.f(f(kreis(0, 24, 22)), mal(siegel, .7))
def stockholm(L, y=900, tiefe=.6):
    """Altstadt am Wasser mit spitzen Kirchtürmen"""
    e = E(tiefe); C = ((206, 122, 74), (232, 184, 104), (188, 92, 72), (226, 204, 168), (210, 146, 90))
    for x, h, b in ((250, 420, 64), (720, 520, 56), (930, 360, 52)): kasten(e, x - b, y - h * .62, x + b, y, (150, 88, 72)); e.f([(x - b - 8, y - h * .62), (x - b * .3, y - h * .9), (x, y - h * 1.45), (x + b * .3, y - h * .9), (x + b + 8, y - h * .62)], (70, 120, 104), False); kasten(e, x - 14, y - h * .54, x + 14, y - h * .4, (52, 40, 60)); e.f(kreis(x, y - h * 1.46, 9), MESS)
    for i, x in enumerate(range(-40, 1100, 132)): h = (210, 260, 190, 240)[i % 4]; k = C[i % 5]; kasten(e, x, y - h, x + 130, y, k); e.f([(x - 4, y - h), (x + 30, y - h - 46), (x + 65, y - h - 96), (x + 100, y - h - 46), (x + 134, y - h)], mal(k, .82), False); [kasten(e, x + a, y - h + b, x + a + 26, y - h + b + 40, (255, 224, 140) if (i + a + b) % 3 else (60, 54, 80)) for a in (20, 84) for b in (24, 96)]
    kasten(e, -80, y, 1160, 2000, (52, 82, 124)); [e.s([(x, y + 30 + d), (x + 120, y + 24 + d)], 8, (120, 160, 200)) for x, d in ((60, 0), (400, 40), (760, 10), (900, 70), (200, 80))]; L.append(e)
def trefoil(e, x, y, r, c=(26, 30, 34), g=(250, 214, 70)): e.f(kreis(x, y, r, n=40), g); e.f(kreis(x, y, r * .17), c); [e.f([(x + q * math.cos(b), y + q * math.sin(b)) for q, bb in ((r * .28, (0, 1.047)), (r * .84, (1.047, 0))) for b in np.linspace(a + bb[0], a + bb[1], 9)], c, False) for a in (-2.094, 0, 2.094)]
def buch(e, f, c=(92, 60, 52), text=None): e.f(f([(-190, -250), (200, -250), (214, 262), (-176, 262)]), (30, 24, 34), False); e.f(f([(-196, -250), (194, -250), (194, 250), (-196, 250)]), mal(PAPIER, .8), False); e.f(f([(-200, -258), (184, -258), (184, 242), (-200, 242)]), c, False); e.f(f([(-200, -258), (-156, -258), (-156, 242), (-200, 242)]), mal(c, .6), False); text and (e.f(f([(-110, -160), (140, -160), (140, -20), (-110, -20)]), PAPIER, False), ft(e, f, 15, -92, text, 74))
def schutz(e, f):
    """Mensch im Schutzanzug mit Sichtfenster"""
    c = (236, 214, 110); gewand(e, f, c, 1, mal(c, .8)); e.f(f([(-120, 180), (120, 180), (190, 270), (-190, 270)]), c); p = e.f(f([(-170, 160), (-186, -60), (-130, -210), (0, -258), (130, -210), (186, -60), (170, 160), (90, 230), (-90, 230)]), c); e.in_(p, f([(70, -300), (90, 300), (300, 300), (300, -300)]), mal(c, .7)); e.f(f([(-132, -130), (132, -130), (142, 70), (90, 110), (-90, 110), (-142, 70)]), (40, 46, 60)); q = e.f(f([(-120, -118), (120, -118), (130, 64), (84, 98), (-84, 98), (-130, 64)]), (150, 200, 196)); g = form(*f([(0, -10)])[0], f.s * .66); kopf(e, g, HR, 1, "gross", "ernst"); e.f(f([(-110, 78), (110, 78), (76, 200), (-76, 200)]), mal(c, .85)); [e.f(f(kreis(v * 74, 176, 44)), (70, 74, 88)) for v in (-1, 1)]; [e.f(f(kreis(v * 74, 176, 28)), (128, 134, 148)) for v in (-1, 1)]; e.f(f([(-120, -112), (-60, -112), (-100, 60), (-126, 60)]), (240, 252, 250, 90), False)
def schild(e, f, t, b=250, h=62, g=88, col=TINTE): e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.s(f([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 8 * f.s, TINTE, False, False); ft(e, f, 0, -4, t, g, col)
def pult(e, y=930, c=(116, 72, 54)): kasten(e, -80, y, 1160, 2000, c); kasten(e, -80, y, 1160, y + 22, mal(c, 1.4))
def feder_(e, x, y, C=HC, aermel=KLEID): e.s([(x, y), (x + 60, y - 100), (x + 140, y - 230)], 15, TINTE, True); e.f([(x + 70, y - 120), (x + 90, y - 230), (x + 190, y - 330), (x + 176, y - 210), (x + 110, y - 120)], FELLW); arm(e, [(x + 420, y + 460), (x + 260, y + 250), (x + 100, y + 60)], 112, aermel); e.f(kreis(x + 80, y + 20, 62, 58), SCHWARZ); [finger(e, [(x + 90 + i * 6, y + 20 + i * 24), (x + 20 + i * 14, y - 30 + i * 28)], 32, C["h"]) for i in range(3)]; e.f(kreis(x + 86, y + 24, 52, 48), C["h"])


# ── Einstellungen ──
def s01():      # der Preis und die Hand, die sie fernhält
    L = tinteb(1, 1.15, x=640, y=420, k=.8); strahlen(L, 800, 420, (92, 118, 180), .1); m = P_(L, .9, (800, 420), lambda t: (0, 0, 1, .06 * math.sin(t * 2.4), 1)); medaille(m, form(800, 420, 1.06), band=True); schein_(L, 800, 420, 420, .5)
    e = P_(L, 1.0, (330, 1100), wipp(.01, 2)); curie(e, form(330, 560, 1.12), "offen", "ernst", 14); h = P_(L, 1.1, (760, 900), lambda t: (60 * (1 - weich(t / .4)), 0, 1, .02 * math.sin(t * 3), 1)); hand_offen(h, 780, 790, -1, HR, (44, 40, 56), (180, 520), 1.15); return L
def s02():      # durchgestrichen
    L = kupfer(2, 1.0, k=.7); m = P_(L, 1.0, (540, 540), lambda t: (0, 0, 1 + .02 * math.sin(t * 3), 0, 1)); medaille(m, form(540, 540, 1.9)); k = P_(L, 1.05, (540, 540), lambda t: (0, 0, 1.6 - .6 * weich((t - .35) / .15), 0, weich((t - .35) / .06))); kreuz(k, 540, 540, 330, ZINN, 62); return L
def s03():      # berühmt in aller Welt
    L = radium(3, 1.05, k=.7); strahlen(L, 540, 620, (150, 206, 124), .1); w = P_(L, .7, (540, 620), lambda t: (0, 0, 1, .05 * t, 1)); w.f(kreis(540, 620, 420, n=48), (70, 130, 160)); [w.f([(540 + a, 620 + b) for a, b in Q], (112, 168, 104)) for Q in ([(-330, -190), (-200, -300), (-80, -260), (-130, -110), (-260, -40), (-350, -90)], [(-230, 40), (-130, 30), (-120, 170), (-200, 300), (-260, 160)], [(60, -330), (220, -290), (340, -130), (240, -60), (110, -110), (40, -220)], [(120, 0), (270, -20), (330, 90), (240, 280), (160, 180)])]
    e = P_(L, 1.0, (540, 1100), wipp(.01, 2)); curie(e, form(540, 560, 1.12), "offen", "froh"); s = P_(L, 1.08, (540, 950), FH(.2)); schild(s, form(540, 960, 1.0), "1911", 170, 70, 120); return L
def s04():      # Kessel im Schuppen
    L = kupfer(4, .8, y=760, c=(255, 190, 110), k=.8); b = P_(L, .4); [b.s([(x, 0), (x, 1000)], 7, (92, 48, 44), False, False) for x in range(40, 1080, 130)]; kasten(b, 700, 130, 960, 420, (76, 44, 44)); kasten(b, 720, 150, 940, 400, (120, 160, 200)); b.s([(830, 150), (830, 400)], 12, (76, 44, 44), False, False)
    e = P_(L, 1.0, (420, 1000), lambda t: (14 * math.sin(t * 2.6), 0, 1, .014 * math.sin(t * 2.6), 1)); curie(e, form(390, 440, .95), "offen", "ernst", 10, farbe=(84, 82, 104)); r = P_(L, 1.04, (620, 800), lambda t: (34 * math.sin(t * 2.6), 0, 1, .09 * math.sin(t * 2.6), 1)); r.s([(560, 420), (660, 900)], 30, (140, 96, 66), False, False); griff(r, 600, 610, 1, HC, (84, 82, 104), .9)
    k = P_(L, 1.1); k.f([(330, 850), (950, 850), (920, 1130), (820, 1240), (460, 1240), (360, 1130)], (48, 46, 62)); k.f(kreis(640, 846, 326, 54), (74, 72, 92)); k.f(kreis(640, 850, 290, 40), RAD2); k.f(kreis(620, 846, 200, 22), RAD); schein_(L, 640, 830, 460, .7, 1.12, (170, 255, 130)); return L
def s05():      # zwei neue Kacheln
    L = tinteb(5, .9, k=.5); d = seit("entdeckt Polonium und", "Radium und")
    for x, y, t0, a, n, c in ((330, 460, .15, "Po", "Polonium", KUPF), (750, 640, d, "Ra", "Radium", RAD2)): e = P_(L, 1.0, (x, y), lambda t, t0=t0: (0, 0, .4 + .6 * weich((t - t0) / .25), .5 * (1 - weich((t - t0) / .3)), weich((t - t0) / .1))); kasten(e, x - 196, y - 216, x + 212, y + 234, (18, 20, 44)); kasten(e, x - 204, y - 224, x + 204, y + 224, PAPIER); kasten(e, x - 184, y - 204, x + 184, y + 204, c); e.text((x, y - 40), a, FB(230), FELLW); e.text((x, y + 136), n, FB(76), FELLW)
    schein_(L, 750, 640, 420, .35, 1.1, (170, 255, 130)); return L
def s06():      # der erste Preis, 1903
    L = creme(6, .92, k=.6); e = P_(L, 1.0, (540, 1100), wipp(.01, 2)); curie(e, form(400, 560, 1.1), "offen", "froh", 12); m = P_(L, 1.06, (790, 160), lambda t: (0, 0, 1, .12 * math.sin(t * 2.6), 1)); medaille(m, form(790, 580, 1.05), "1903", True); return L
def s07():      # Institut de France
    L = flieder(7, 1.0, y=360, k=.7); e = P_(L, .7); institut(e, form(540, 850, .84)); kasten(e, -80, 1110, 1160, 2000, (92, 80, 104)); g = P_(L, 1.0, (540, 1130), lambda t: (0, -8 * abs(math.sin(t * 4)), 1, 0, 1)); figur(g, 540, 1160, .5, KLEID, CHAAR); return L
def s08():      # Nein
    L = rauchg(8, .9, k=.5); b = P_(L, .9, (540, 900), lambda t: (12 * math.sin(t * 4 + 1), 0, 1, 0, 1)); [akademiker(b, form(x, 430, .62), c) for x, c in ((190, (190, 184, 178)), (890, (150, 120, 96)))]; e = P_(L, 1.0, (540, 900), lambda t: (18 * math.sin(t * 5), 0, 1, 0, 1)); akademiker(e, form(540, 560, .98), (228, 222, 216)); s = P_(L, 1.1, (540, 900), lambda t: (0, 0, 1.5 - .5 * weich((t - .6) / .15), -.08, weich((t - .6) / .08))); schild(s, form(540, 930, 1.0, dreh=-.05), "Abgelehnt", 290, 80, 118, ZINN); return L
def s09():      # Wahlurne, zwei fehlen
    L = kupfer(9, .95, k=.6); u = P_(L, 1.0); H_ = (130, 78, 56); kasten(u, 290, 560, 790, 1000, H_); kasten(u, 640, 560, 790, 1000, mal(H_, .7)); kasten(u, 262, 520, 818, 580, mal(H_, 1.3)); kasten(u, 430, 538, 650, 560, SCHWARZ); u.text((540, 790), "WAHL", FB(120), MESS)
    for i, x in enumerate((370, 710)): z = P_(L, 1.05, (x, 300), lambda t, i=i: (0, 8 * math.sin(t * 3 + i), 1, 0, .55 + .45 * math.sin(t * 6 + i))); q = [(x - 110, 190), (x + 110, 190), (x + 110, 430), (x - 110, 430), (x - 110, 190)]; [z.s([(a[0] + (b[0] - a[0]) * k / 5, a[1] + (b[1] - a[1]) * k / 5), (a[0] + (b[0] - a[0]) * (k + .55) / 5, a[1] + (b[1] - a[1]) * (k + .55) / 5)], 13, FELLW, False, False) for a, b in zip(q, q[1:]) for k in range(5)]; z.text((x, 304), "?", FB(180), FELLW)
    return L
def s10():      # Gewitter
    L = rauchg(10, .8, y=300, k=.4); w = P_(L, .8, (540, 260), lambda t: (30 * math.sin(t), 0, 1, 0, 1)); [w.f(kreis(x, y, a, b), c) for x, y, a, b, c in ((240, 200, 240, 130, (50, 48, 68)), (800, 190, 270, 140, (50, 48, 68)), (520, 240, 300, 150, (70, 68, 90)), (330, 280, 200, 90, (60, 58, 80)), (760, 290, 220, 90, (60, 58, 80)))]
    z = P_(L, .9, (800, 500), lambda t: (0, 0, 1, 0, 1 if .15 < t < .4 or .55 < t < .7 or 1.3 < t < 1.5 else 0)); z.f([(850, 340), (740, 560), (820, 560), (730, 800), (930, 510), (850, 510), (920, 340)], (255, 244, 180), False); e = P_(L, 1.0, (420, 1100), wipp(.012, 3)); curie(e, form(420, 640, 1.05), "gross", "ernst", 10); return L
def s11():      # Trauer um Pierre
    L = flieder(11, .75, k=.45); b = P_(L, .8, (730, 420)); b.f(kreis(740, 430, 230, 290, 40), MESS2); b.f(kreis(740, 430, 212, 272, 40), MESS); b.f(kreis(740, 430, 180, 238, 40), (190, 176, 160)); f = form(740, 420, .72); mann(b, f, 1, "offen", "ernst", 0, koerper=False, haar=(96, 80, 74), C=HR); bart(b, f, (96, 80, 74), 20); b.f([(560, 610), (620, 560), (940, 640), (900, 700)], (24, 20, 32), False)
    e = P_(L, 1.0, (330, 1100), wipp(.01, 1.6)); curie(e, form(320, 640, 1.0), "zu", "ernst", farbe=(36, 32, 48)); k = P_(L, 1.05); kerze(k, None, 900, 860, 200, 40); schein_(L, 900, 820, 320, .8, 1.06); return L
def s12():      # zwei und ein Herz
    L = kupfer(12, 1.05, k=.7); e = P_(L, 1.0, (270, 1100), wipp(.014, 2)); curie(e, form(270, 640, .95), "offen", "froh", 16); g = P_(L, 1.0, (810, 1100), wipp(.014, 2, 1)); langevin(g, form(810, 620, .95), "offen", "ernst", -16); h = P_(L, 1.1, (540, 280), lambda t: (0, 8 * math.sin(t * 2), 1 + .08 * abs(math.sin(t * 4)), 0, 1)); herz_(h, form(540, 270, 1.05)); return L
def s13():      # Langevin
    L = tinteb(13, 1.05, k=.7); b = P_(L, .5); [b.text((x, y), t, FK(g), (150, 172, 220)) for x, y, t, g in ((190, 220, "F = m a", 84), (880, 260, "E · t", 90), (170, 700, "v / c", 90), (920, 720, "m · v", 90))]; e = P_(L, 1.0, (540, 1100), wipp(.012, 2)); langevin(e, form(540, 540, 1.1)); s = P_(L, 1.08, (540, 950), FH(.35)); schild(s, form(540, 950, 1.0), "Paul Langevin", 330, 66, 94); return L
def ring(e, x, y, r, c=MESS): P = lambda q: kreis(x, y, q, n=48); [e.d.line(e._x(P(r) + P(r)[:3]), fill=q + (255,), width=w, joint="curve") for q, w in ((mal(c, .6), 104), ((250, 206, 106), 72))]
def s14():      # Eheringe
    L = flieder(14, .95, k=.7); e = P_(L, 1.0, (540, 560), wipp(.03, 2)); ring(e, 410, 560, 200); ring(e, 670, 560, 200); [e.d.line(e._x([(410 + 200 * math.cos(a), 560 + 200 * math.sin(a)) for a in np.linspace(-1.15, -.45, 12)]), fill=q + (255,), width=w, joint="curve") for q, w in ((mal(MESS, .6), 104), ((250, 206, 106), 72))]; return L
def s15():      # langer, kalter Tisch
    L = rauchg(15, 1.0, y=400, k=.5); b = P_(L, .5); kasten(b, 440, 120, 640, 420, (70, 70, 92)); kasten(b, 456, 136, 624, 404, (150, 170, 200)); b.s([(540, 136), (540, 404)], 10, (70, 70, 92), False, False)
    e = P_(L, .9, (200, 900), wipp(.01, 1.5)); langevin(e, form(170, 560, .66, True), "zu"); g = P_(L, .9, (880, 900), wipp(.01, 1.5, 2)); mann(g, form(910, 570, .66), 1, "eng", "ernst", 14, (150, 84, 96), (74, 48, 42), HC, "frau"); t = P_(L, 1.0); t.f([(60, 830), (1020, 830), (1120, 930), (-40, 930)], FELLW, False); kasten(t, -40, 930, 1120, 1010, (190, 180, 184)); [(t.f(kreis(x, 866, 74, 20), (150, 160, 186)), t.f(kreis(x, 862, 56, 13), FELLW)) for x in (230, 850)]; kasten(t, 526, 700, 554, 850, MESS2); t.f(kreis(540, 858, 60, 16), MESS2); t.f([(528, 700), (540, 660), (552, 700)], (90, 80, 90)); return L
def liebesbrief(e, f): e.f(f([(-190, -190), (190, -190), (190, 260), (-190, 260)]), (250, 236, 214), False); herz_(e, form(*f([(0, -90)])[0], f.s * .5)); [e.s(f([(-150 + i * 20, 20 + k * 50 + 7 * (i % 2)) for i in range(15)]), 6 * f.s, TB, True, False) for k in range(4)]
def s16():      # Zeitungen drucken Liebesbriefe
    L = kupfer(16, .85, k=.6)
    for i, (x, y, d, s) in enumerate(((250, 420, -.16, .72), (830, 440, .15, .72), (540, 600, .02, 1.02))): e = P_(L, .95 + .05 * i, (x, y), lambda t, i=i: (0, 0, .2 + .8 * weich((t - .25 * i) / .3), 1.4 * (1 - weich((t - .25 * i) / .3)), weich((t - .25 * i) / .08))); zeitung(e, form(x, y, s, dreh=d), "SKANDAL!", "Ihre Briefe", 124, liebesbrief if i == 2 else None)
    return L
def deuter(e, x, y, v, c, s=1.0): arm(e, [(x - v * 560 * s, y + 60 * s), (x - v * 300 * s, y + 24 * s), (x - v * 80 * s, y)], 100 * s, c); e.f(kreis(x - v * 40 * s, y + 6 * s, 66 * s, 58 * s), SCHWARZ); finger(e, [(x - v * 30 * s, y - 22 * s), (x + v * 60 * s, y - 24 * s), (x + v * 140 * s, y - 20 * s)], 34 * s, HR["h"]); e.f(kreis(x - v * 40 * s, y + 6 * s, 58 * s, 50 * s), HR["h"]); [e.s([(x - v * 40 * s, y + (8 + i * 22) * s), (x + v * 14 * s, y + (8 + i * 20) * s)], 24 * s, HR["s"], True, False) for i in range(2)]
def s18():      # „Die Fremde!“
    L = wein(18, 1.05, k=.7); e = P_(L, 1.0, (540, 1100), wipp(.01, 2)); curie(e, form(540, 600, 1.0), "gross", "ernst")
    for i, (x, y, v) in enumerate(((190, 420, 1), (890, 380, -1), (170, 760, 1), (910, 740, -1))): d = P_(L, 1.05, (x, y), lambda t, v=v, i=i: (-v * 260 * (1 - weich((t - .12 * i) / .25)) + 8 * v * math.sin(t * 9 + i), 0, 1, 0, 1)); deuter(d, x, y, v, ((70, 66, 92), (96, 60, 56), (60, 84, 80), (92, 76, 60))[i], .95)
    s = P_(L, 1.1, (540, 180), FH(.3, .3, -60)); schild(s, form(540, 190, 1.0, dreh=-.03), "„Die Fremde!“", 330, 74, 100, ZINN); return L
def s19():      # zerrissenes Familienbild
    L = creme(19, .85, k=.6)
    for v in (-1, 1):
        e = P_(L, 1.0, (540, 1000), lambda t, v=v: (v * 46 * weich((t - .5) / .4), 0, 1, v * .10 * weich((t - .5) / .4), 1)); R_ = [(540, 170), (500, 300), (570, 420), (510, 540), (580, 660), (520, 780), (560, 900)]; P = R_ + ([(130, 900), (130, 170)] if v < 0 else [(950, 900), (950, 170)]); e.f(P, MESS2, False); m = R_ + ([(170, 860), (170, 210)] if v < 0 else [(910, 860), (910, 210)]); e.f(m, (206, 184, 150), False)
        if v < 0: langevin(e, form(330, 480, .56)); kasten(e, 100, 862, 548, 1500, (0, 0, 0, 0)); kasten(e, 130, 860, 556, 900, MESS2)
        else: mann(e, form(748, 480, .56), 1, "offen", "ernst", 0, (150, 84, 96), (74, 48, 42), HC, "frau"); kasten(e, 524, 862, 1000, 1500, (0, 0, 0, 0)); kasten(e, 560, 860, 950, 900, MESS2)
    return L
def s20():      # die Menge vor dem Haus
    L = tinteb(20, .8, y=520, c=(255, 180, 110), k=.6); h = P_(L, .6); haus(h, form(540, 640, 1.0), (1,)); f = form(540, 494, .30); curie(h, f, "gross", koerper=False); l = E(1.05, True); m = P_(L, 1.0, weg=lambda t: (6 * math.sin(t * 3), -10 * abs(math.sin(t * 4)), 1, 0, 1)); menge(m, 960, 9, 120, (40, 32, 50), 3, 0, licht=(214, 130, 80)); [fackel(m, l, x, 760 + d, .9, r) for x, d, r in ((120, 0, -.1), (400, 60, .08), (720, 40, -.06), (970, -10, .12))]; L.append(l)
    n = P_(L, 1.1, weg=lambda t: (-8 * math.sin(t * 3), -12 * abs(math.sin(t * 4 + 1)), 1, 0, 1)); menge(n, 1080, 7, 150, (24, 20, 34), 8, 0); [n.s([(x, 1080), (x + 20, 940), (x + d, 850)], 46, (24, 20, 34), True, False) or n.f(kreis(x + d, 846, 40), (24, 20, 34)) for x, d in ((250, 30), (600, -10), (860, 40))]; return L
def s21():      # Flucht zu Freunden
    L = tinteb(21, .8, x=880, y=560, c=(255, 214, 130), k=.7); h = P_(L, .6); haus(h, form(870, 640, .62), (0, 1, 2, 3, 4)); kasten(h, -80, 840, 1160, 2000, (40, 44, 80)); schein_(L, 870, 640, 420, .5, .7); k = P_(L, .95, (640, 1100), lambda t: (0, -8 * abs(math.sin(t * 5 + 1)), 1, 0, 1)); kind(k, form(690, 830, .56), (150, 108, 70), (170, 90, 80), blickx=14); e = P_(L, 1.0, (400, 1100), lambda t: (0, -6 * abs(math.sin(t * 5)), 1, 0, 1)); curie(e, form(360, 560, .92), "offen", "ernst", 14); g = P_(L, 1.05, (160, 1100), lambda t: (0, -8 * abs(math.sin(t * 5 + 2)), 1, 0, 1)); kind(g, form(150, 760, .6), (112, 78, 56), (86, 120, 130), blickx=14, schleife=ZINN); return L
def s22():      # ein Brief durch die Nacht
    L = tinteb(22, 1.0, x=600, y=460, k=.6); st = P_(L, .3); r = np.random.default_rng(3); [stern(st, r.uniform(30, 1050), r.uniform(60, 760), r.uniform(8, 18)) for _ in range(26)]; daecher(L, 960, (44, 48, 86)); e = P_(L, 1.0, (540, 480), lambda t: (-240 + 240 * weich(t / 1.0), 60 * (1 - weich(t / 1.0)) + 10 * math.sin(t * 3), 1, -.2 + .06 * math.sin(t * 2.5), 1)); [e.s([(60, 480 + d), (290, 490 + d)], 9, FELLW) for d in (-70, 0, 70)]; umschlag(e, form(560, 480, 1.35)); schein_(L, 560, 480, 520, .35); return L
def s23():      # noch unbekannt
    L = radium(23, .9, k=.7); e = P_(L, 1.0, (540, 1100), wipp(.012, 2)); dieb(e, form(540, 560, 1.1), True, (30, 44, 48), (200, 246, 160)); return L
def s24():      # Tagung: lauter Herren und eine Frau
    L = kupfer(24, .9, y=300, k=.7); b = P_(L, .5); [kasten(b, x - 60, 80, x + 60, 420, (150, 190, 210)) for x in (200, 540, 880)]; [b.s([(x, 80), (x, 420)], 10, (104, 60, 52), False, False) for x in (200, 540, 880)]
    m = P_(L, .8, weg=wipp(.006, 2)); [mann(m, form(x, 520, .44), 1, "offen", "ernst", d, c, h, HR, a) for x, d, c, h, a in ((110, 12, (70, 76, 100), (190, 184, 180), "kurz"), (320, 10, (92, 70, 62), (84, 56, 44), "kurz"), (930, -12, (66, 88, 82), (150, 140, 136), "kurz"))]; [schnauz(m, form(x, 520, .44), c, 90, .9) for x, c in ((110, (200, 194, 190)), (320, (84, 56, 44)), (930, (150, 140, 136)))]; bart(m, form(930, 520, .44), (150, 140, 136), 30)
    e = P_(L, 1.0, (520, 900), wipp(.01, 2)); curie(e, form(530, 540, .56), "offen", "froh", 12); g = P_(L, 1.0, (740, 900), wipp(.012, 2, 1)); einstein(g, form(740, 540, .56), "offen", "froh", -12); t = P_(L, 1.06); t.f([(-40, 800), (1120, 800), (1160, 900), (-80, 900)], (156, 96, 66), False); kasten(t, -80, 900, 1160, 2000, (100, 58, 46)); [t.f([(x - 60, 860), (x - 40, 822), (x + 56, 822), (x + 44, 860)], PAPIER, False) for x in (120, 330, 540, 760, 960)]; return L
def s25():      # Einstein
    L = radium(25, 1.1, k=.8); strahlen(L, 540, 540, (168, 220, 130), .12); e = P_(L, 1.0, (540, 1100), lambda t: (0, 0, 1.12 - .12 * weich(t / .3), .01 * math.sin(t * 2), 1)); einstein(e, form(540, 540, 1.16), "offen", "froh"); s = P_(L, 1.08, (540, 960), FH(.3)); schild(s, form(540, 980, 1.0), "Albert Einstein", 350, 68, 98); return L
def s26():      # wütender Schreiber
    L = kupfer(26, .95, k=.6); e = P_(L, 1.0, (400, 1100), lambda t: (3 * math.sin(t * 22), 0, 1, .01 * math.sin(t * 3), 1)); einstein(e, form(400, 470, 1.0), "eng", "ernst", 8); t = P_(L, 1.04); pult(t, 900); b = P_(L, 1.06); f = form(560, 900, 1.0, dreh=-.04); b.f(f([(-300, -110), (270, -110), (330, 190), (-360, 190)]), PAPIER, False); [b.s(f([(-250 + i * 24, y + 8 * (i % 2)) for i in range(n)]), 7, TB, True, False) for y, n in ((-70, 18), (-20, 19), (30, 12))]; h = P_(L, 1.1, (700, 960), lambda t: (30 * math.sin(t * 7), 8 * math.sin(t * 14), 1, 0, 1)); feder_(h, 620, 930, HE1, (112, 92, 78)); return L
def s27():      # der Pöbel
    L = wein(27, .85, y=480, k=.7); m = P_(L, .9, weg=lambda t: (0, -12 * abs(math.sin(t * 6)), 1, 0, 1)); 
    for i, (x, y, s) in enumerate(((130, 330, .62), (420, 270, .66), (720, 300, .64), (980, 360, .62))): f = form(x, y, s); mann(m, f, 1, "eng", "auf", 0, RISS, ((206, 200, 196), (120, 76, 54), (190, 140, 84), (90, 62, 50))[i], (HZ, HR)[i % 2], br=1.1); (melone if i % 2 else zylinder)(m, f)
    e = P_(L, 1.0, (540, 1000), wipp(.008, 2)); curie(e, form(540, 800, .62), "zu", "ernst")
    for i, (x, y, v) in enumerate(((270, 700, 1), (810, 680, -1), (250, 900, 1), (830, 900, -1))): d = P_(L, 1.05, (x, y), lambda t, v=v, i=i: (12 * v * math.sin(t * 8 + i * 2), 0, 1, 0, 1)); deuter(d, x, y, v, (52, 34, 56), .7)
    return L
def s28():      # guter Rat
    L = radium(28, 1.05, k=.7); g = P_(L, .8, (800, 300), lambda t: (0, 0, .4 + .6 * weich((t - .6) / .25), 0, weich((t - .6) / .1))); g.f(kreis(800, 290, 120), (255, 230, 120)); g.f([(756, 384), (844, 384), (832, 470), (768, 470)], (120, 116, 130), False); [g.s([(800 + 150 * math.cos(a), 290 + 150 * math.sin(a)), (800 + 205 * math.cos(a), 290 + 205 * math.sin(a))], 16, (255, 236, 150)) for a in np.arange(-3.5, .6, .56)]; g.s([(776, 380), (772, 300), (800, 330), (828, 300), (824, 380)], 9, KUPF, False, False)
    e = P_(L, 1.0, (400, 1100), wipp(.012, 2)); einstein(e, form(390, 590, 1.1), "offen", "froh", 8); h = P_(L, 1.06, (840, 900), lambda t: (0, 200 * (1 - weich(t / .35)), 1, .05 * math.sin(t * 5), 1)); zeige(h, 850, 860, 1, HE1, (112, 92, 78)); return L
def s29():      # Zeitungen in den Papierkorb
    L = tinteb(29, 1.1, k=.7); e = P_(L, 1.0, (400, 1100), wipp(.01, 1.8)); curie(e, form(370, 420, .92), "zu", "froh"); k = P_(L, 1.06); 
    k.f([(640, 610), (1000, 610), (950, 1000), (690, 1000)], (120, 84, 62), False); [k.s([(640 + i * 60, 610), (690 + i * 43, 1000)], 9, (70, 46, 40), False, False) for i in range(7)]; [k.s([(645 + d * .12, y), (995 - d * .12, y)], 9, (70, 46, 40), False, False) for y, d in ((700, 90), (800, 200), (900, 300))]
    z = E(1.04, mitte=(820, 300), weg=lambda t: (0, -260 + 560 * weich((t - .4) / .6), 1 - .25 * weich((t - .4) / .6), .5 * t, 1 - weich((t - 1.0) / .12))); zeitung(z, form(820, 330, .52, dreh=-.2), "SKANDAL!", "", 124); L.insert(-1, z); r = P_(L, 1.07); r.s([(630, 612), (1010, 612)], 32, (160, 112, 80), False, False); [(r.f([(x, 600), (x + 14, 540 - d), (x + 90, 520 - d), (x + 110, 600)], (240, 230, 206), False), r.s([(x + 34, 570 - d * .4), (x + 88, 560 - d * .4)], 7, (150, 134, 130), False, False)) for x, d in ((660, 0), (770, 26), (870, 6))]; return L
def s30():      # Telegramm
    L = creme(30, 1.0, k=.7); e = P_(L, 1.0, (540, 540), lambda t: (0, 500 * (1 - weich(t / .35)), 1, -.03 + .02 * math.sin(t * 2), 1)); f = form(540, 520, 1.0, dreh=-.04); e.f(f([(-370, -280), (390, -280), (390, 330), (-370, 330)]), (70, 50, 54), False); e.f(f([(-380, -300), (380, -300), (380, 310), (-380, 310)]), (246, 222, 160), False); e.f(f([(-380, -300), (380, -300), (380, -180), (-380, -180)]), KUPF, False); ft(e, f, 0, -244, "TELEGRAMM", 96, FELLW); ft(e, f, 0, -80, "aus Stockholm", 88, TINTE, 0, FK); [e.f(f([(-320, y), (b, y), (b, y + 34), (-320, y + 34)]), (226, 196, 130), False) for y, b in ((20, 320), (90, 260))]; medaille(e, form(*f([(230, 180)])[0], .62)); griff(e, 190, 800, 1, HR, TB, .9); return L
def s31():      # der zweite Preis kommt dazu
    L = tinteb(31, 1.05, k=.6); strahlen(L, 540, 500, (90, 116, 178), .1); a = P_(L, 1.0, (310, 160), lambda t: (0, 0, 1, .05 * math.sin(t * 2.4), 1)); medaille(a, form(310, 600, 1.15), "1903", True); b = P_(L, 1.05, (770, 160), lambda t: (0, -900 * (1 - weich((t - .5) / .35)), 1, .12 * math.exp(-max(0, t - .8)) * math.sin(t * 7), 1)); medaille(b, form(770, 600, 1.15), "1911", True); return L
def s32():      # Chemie
    L = radium(32, .8, k=.8); e = P_(L, 1.0, (540, 620), wipp(.03, 4)); kolben(e, form(540, 580, 1.6), RAD, .62); b = P_(L, 1.05, (540, 400), lambda t: (0, -160 * t, 1, 0, 1)); [b.f(kreis(x, y, r), (214, 255, 180)) for x, y, r in ((520, 200, 22), (580, 120, 30), (500, 60, 16), (560, 320, 14))]; schein_(L, 540, 700, 560, .7, 1.1, (180, 255, 130)); s = P_(L, 1.1, (540, 930), FH(.1)); schild(s, form(540, 960, 1.0), "Chemie", 200, 66, 104); return L
def s33():      # allein auf dem Gipfel
    L = tinteb(33, 1.35, y=300, c=(255, 226, 170), k=.8); b = P_(L, .4); [b.f([(x - 300, 1000), (x, y), (x + 300, 1000)], c, False) for x, y, c in ((160, 620, (76, 92, 146)), (930, 600, (84, 100, 154)))]; g = P_(L, .8); g.f([(120, 1200), (400, 760), (470, 780), (540, 700), (640, 790), (700, 760), (980, 1200), (980, 2000), (120, 2000)], (120, 126, 164), False); g.f([(360, 822), (400, 760), (470, 780), (540, 700), (640, 790), (700, 760), (744, 830), (650, 870), (590, 820), (520, 880), (440, 830)], FELLW, False)
    f = P_(L, .95, (640, 700), wipp(.02, 3)); f.s([(660, 760), (660, 260)], 16, (90, 60, 54), False, False); f.f([(664, 260), (930, 290), (890, 360), (930, 430), (664, 420)], ZINN, False); f.text((775, 346), "2×", FB(120), FELLW); e = P_(L, 1.0, (500, 740), wipp(.01, 2)); figur_v(e, form(490, 760, .92)); return L
def figur_v(e, f):
    """Marie Curie ganz, von vorn; Füße bei 0"""
    p = e.f(f([(-60, -330), (-86, -300), (-70, -170), (-140, 0), (140, 0), (70, -170), (86, -300), (60, -330)]), KLEID); e.in_(p, f([(30, -400), (30, 40), (200, 40), (200, -400)]), mal(KLEID, .6), False); [e.s(f([(v * 74, -300), (v * 120, -210), (v * 60, -160)]), 38 * f.s, mal(KLEID, 1.2 if v < 0 else .8), True, False) for v in (-1, 1)]; curie(e, form(*f([(0, -400)])[0], f.s * .42), "offen", "froh", koerper=False)
def s34():      # Stockholm
    L = kupfer(34, 1.1, y=300, k=.7); stockholm(L, 900); e = P_(L, 1.0, (540, 250), lambda t: (300 - 260 * t, 40 * math.sin(t * 2) - 20, 1, .08 * math.sin(t * 3), 1)); umschlag(e, form(420, 200, .62), TB); return L
def s35():      # Arrhenius
    L = tinteb(35, .95, k=.6); b = P_(L, .5); [kasten(b, 60, y, 1020, y + 16, (92, 60, 54)) for y in (230, 470, 710)]; [kasten(b, 70 + i * 46, y - h, 108 + i * 46, y, c) for y in (230, 470, 710) for i in range(20) for h, c in [((130, 160, 145)[(i + y) % 3], ((150, 70, 60), (70, 110, 100), (190, 150, 80), (92, 84, 130))[(i * 3 + y) % 4])]]; e = P_(L, 1.0, (540, 1100), wipp(.01, 2)); arrhenius(e, form(500, 520, 1.05), "offen", "ernst", 8); h = P_(L, 1.06, (800, 900), wipp(.04, 3)); feder_(h, 700, 860, HR, (56, 60, 92)); s = P_(L, 1.08); schild(s, form(400, 980, 1.0), "Nobelkomitee", 300, 62, 88); return L
def s36():      # der Brief mit der Bitte
    L = rauchg(36, 1.0, k=.6); e = P_(L, 1.0, (540, 560), lambda t: (0, 30 * (1 - weich(t / .3)), 1, .02 * math.sin(t * 2), 1)); f = form(540, 560, 1.0, dreh=.03); blatt(e, f, 340, 420); boegen(e, 260, 250, 480, 56, 3, (120, 110, 130), 3, 7); ft(e, f, 0, -60, "Bitte", 130, TINTE, 0, FK); ft(e, f, 0, 70, "kommen Sie", 118, TINTE, 0, FK); ft(e, f, 0, 200, "nicht.", 140, ZINN, 0, FK); griff(e, 160, 780, 1, HC, KLEID, .95); return L
def s37():      # leerer Platz im Festsaal
    L = wein(37, 1.1, y=460, k=.6); b = P_(L, .5); [b.f([(x, 0), (x + v * 190, 0), (x + v * 120, 420), (x + v * 170, 1000), (x, 1000)], c, False) for x, v, c in ((0, 1, TB), (1080, -1, mal(TB, .8)))]; kasten(b, -80, 1000, 1160, 2000, (92, 52, 50)); strahler(L, 540, 1000, 330, .7); e = P_(L, 1.0); f = form(540, 640, .92); e.f(f([(-170, -320), (-120, -390), (0, -430), (120, -390), (170, -320), (170, 80), (-170, 80)]), MESS); e.f(f([(-136, -300), (-96, -356), (0, -390), (96, -356), (136, -300), (136, 60), (-136, 60)]), (150, 44, 58)); e.f(f([(-190, 80), (190, 80), (220, 150), (-220, 150)]), (182, 60, 70), False); [e.f(f([(v * 206 - 20, 150), (v * 206 + 20, 150), (v * 196 + 14, 400), (v * 196 - 14, 400)]), MESS, False) for v in (-1, 1)]; s = P_(L, 1.05, (540, 620), wipp(.02, 2)); schild(s, form(540, 560, .8, dreh=-.06), "M. Curie", 220, 64, 94); return L
def s38():      # die weiße Fahne
    L = flieder(38, .9, k=.6); e = P_(L, 1.0, (400, 1100), wipp(.01, 2)); curie(e, form(370, 560, 1.08), "offen", "ernst", 14); h = P_(L, 1.05, (840, 900), wipp(.05, 2)); h.s([(840, 980), (840, 250)], 20, (120, 76, 56), False, False); h.f([(836, 250), (740, 268), (650, 246), (640, 470), (740, 496), (836, 474)], FELLW); h.s([(740, 280), (730, 380), (742, 486)], 9, (190, 184, 190)); schild(h, form(800, 850, .8), "Aufgeben?", 220, 60, 88, ZINN); return L
def s39():      # erschöpft am Schreibtisch
    L = tinteb(39, .75, x=840, y=560, c=(255, 200, 120), k=.8); e = P_(L, 1.0, (400, 900), lambda t: (0, 10 * math.sin(t * 1.4), 1, .10 + .02 * math.sin(t * 1.4), 1)); curie(e, form(390, 520, 1.0), "zu", "ernst"); t = P_(L, 1.05); pult(t, 900); f = form(660, 830, .62); t.f(f([(-52, -110), (52, -110), (52, 110), (-52, 110)]), (150, 80, 50)); t.f(f([(-26, -160), (26, -160), (26, -100), (-26, -100)]), FELLW, False); t.f(f([(-46, -40), (46, -40), (46, 56), (-46, 56)]), PAPIER, False); t.f(f([(-9, -26), (9, -26), (9, 42), (-9, 42)]), ZINN, False); t.f(f([(-32, -2), (32, -2), (32, 16), (-32, 16)]), ZINN, False); kerze(t, None, 860, 700, 200, 44); schein_(L, 860, 660, 440, .8, 1.06); return L
def s40():      # die Antwort
    L = creme(40, .9, k=.7); e = P_(L, 1.0, (540, 560), wipp(.006, 2)); f = form(500, 540, 1.0, dreh=-.05); blatt(e, f, 380, 430); ft(e, f, -90, -320, "Paris, 1911", 78, TINTE, 0, FK); [e.s(f([(-310 + i * 24, y + 9 * (i % 2) + 4 * math.sin(i * 1.7)) for i in range(n)]), 8, TB, True, False) for y, n in ((-210, 25), (-140, 27), (-70, 24), (0, 26), (70, 25), (140, 11))]; h = P_(L, 1.08, (700, 800), lambda t: (60 * math.sin(t * 2), 8 * math.sin(t * 13), 1, 0, 1)); feder_(h, 520, 680); return L
def s41():      # wofür der Preis ist
    L = radium(41, .75, y=600, k=.7); b = P_(L, .7); [(b.f([(x - 150, 860), (x + 150, 860), (x + 130, 2000), (x - 130, 2000)], STEINF, False), kasten(b, x - 180, 830, x + 180, 876, mal(STEINF, 1.1))) for x in (280, 800)]; m = P_(L, .9, (540, 260), lambda t: (0, 0, 1 + .03 * math.sin(t * 3), 0, 1)); medaille(m, form(540, 290, .86)); e = P_(L, 1.0, (540, 700)); kolben(e, form(280, 640, 1.0), RAD, .6, "Ra"); kolben(e, form(800, 640, 1.0), (240, 170, 90), .6, "Po"); schein_(L, 280, 700, 380, .7, 1.05, (180, 255, 130)); schein_(L, 800, 700, 380, .5, 1.05, (255, 190, 110)); return L
def s42():      # ganz nah, entschlossen
    L = tinteb(42, 1.0, k=.7); e = P_(L, 1.0, (540, 640), lambda t: (0, 0, 1 + .05 * t, 0, 1)); curie(e, form(540, 660, 2.35), "eng", "ernst"); return L
def s43():      # Trennwand zwischen Labor und Herz
    L = [grund((74, 132, 100), (24, 62, 54), 43, .34)]; b = P_(L, .3); kasten(b, 540, -80, 1160, 2000, (150, 84, 92)); L.append(licht(280, 480, 520, (190, 255, 150), .5)); L.append(licht(820, 480, 520, (255, 200, 180), .5)); e = P_(L, 1.0, (280, 500), wipp(.03, 2.4)); kolben(e, form(268, 500, 1.12), RAD, .6); g = P_(L, 1.0, (815, 480), lambda t: (0, 0, 1 + .06 * abs(math.sin(t * 3.5)), 0, 1)); herz_(g, form(815, 480, 1.25))
    w = P_(L, 1.08, (540, 500), lambda t: (0, -1300 * (1 - weich((t - .4) / .3)), 1, 0, 1)); kasten(w, 494, -200, 590, 1100, (120, 116, 136)); [w.s([(494, y), (590, y)], 6, (74, 70, 92), False, False) for y in range(-140, 1100, 70)]; [w.s([(542 + (22 if (y // 70) % 2 else -22), y), (542 + (22 if (y // 70) % 2 else -22), y + 70)], 6, (74, 70, 92), False, False) for y in range(-140, 1050, 70)]; return L
def s44():      # Privat
    L = kupfer(44, .9, k=.6); e = P_(L, 1.0, (540, 520), wipp(.012, 2)); f = form(540, 500, 1.35); buch(e, f, (150, 58, 66)); herz_(e, form(530, 330, .6), (240, 200, 180)); ft(e, f, -6, 30, "Privat", 96, FELLW, 0, FK); s = P_(L, 1.06, (620, 690), lambda t: (0, -40 * (1 - weich((t - .3) / .2)), 1, 0, 1)); s.s([(540 + 60 * math.cos(a), 660 + 74 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 14)], 26, BLECH, True, False); kasten(s, 452, 660, 628, 800, MESS2); kasten(s, 460, 668, 620, 792, MESS); s.f(kreis(540, 716, 17), TINTE); s.f([(532, 720), (548, 720), (554, 764), (526, 764)], TINTE, False); return L
def s45():      # Zug durch den Schnee
    L = tinteb(45, 1.3, y=300, k=.6); b = P_(L, .3); b.f([(-80, 760), (200, 600), (480, 720), (800, 560), (1160, 700), (1160, 2000), (-80, 2000)], (176, 188, 220)); g = P_(L, .6); g.f([(-80, 960), (1160, 940), (1160, 2000), (-80, 2000)], (226, 230, 244), False); [(g.f([(x - 80, 940), (x, 940 - h), (x + 80, 940)], (46, 84, 88), False), g.f([(x - 56, 940 - h * .45), (x, 930 - h * 1.15), (x + 56, 940 - h * .45)], (66, 108, 108), False)) for x, h in ((90, 240), (980, 280), (840, 190))]
    e = P_(L, 1.0, (540, 800), lambda t: (150 - 130 * t, 4 * math.sin(t * 18), 1, 0, 1)); c = (150, 58, 54); kasten(e, 60, 560, 1700, 930, c); kasten(e, 40, 530, 1700, 572, (50, 44, 60)); kasten(e, 60, 850, 1700, 930, mal(c, .6)); [(kasten(e, x - 12, 606, x + 252, 832, MESS2), kasten(e, x, 618, x + 240, 820, (255, 224, 146))) for x in (130, 440, 750, 1060)]; curie(e, form(560, 740, .42), "offen", "froh", -14, koerper=False); [(e.f(kreis(x, 950, 58), (44, 40, 56)), e.f(kreis(x, 950, 36), BLECH)) for x in (180, 330, 720, 870, 1200)]; return L
def s46():      # der König überreicht
    L = flieder(46, 1.1, k=.8); strahlen(L, 540, 420, (184, 160, 206), .1); g = P_(L, 1.0, (820, 1100), wipp(.01, 2)); koenig(g, form(820, 560, .92), blickx=-14); e = P_(L, 1.0, (260, 1100), wipp(.01, 2, 1)); curie(e, form(260, 600, .92), "offen", "froh", 14); m = P_(L, 1.08, (540, 840), lambda t: (50 * (1 - weich(t / .6)), 0, 1, 0, 1)); medaille(m, form(540, 780, .62)); griff(m, 640, 830, -1, HZ, (44, 62, 122), .72); griff(m, 440, 860, 1, HC, KLEID, .72); return L
def s47():      # die Rede
    L = wein(47, 1.05, y=420, k=.7); strahler(L, 540, 900, 380, .6); e = P_(L, 1.0, (540, 900), wipp(.012, 3)); curie(e, form(540, 420, .86), "offen", "auf"); hand_offen(e, 850, 560, -1, HC, KLEID, (-90, 380), .62); p = P_(L, 1.04); p.f([(330, 720), (750, 720), (710, 1300), (370, 1300)], (130, 80, 56), False); kasten(p, 300, 690, 780, 734, (170, 110, 74)); medaille(p, form(540, 860, .5)); m = P_(L, 1.1, weg=lambda t: (0, -5 * abs(math.sin(t * 4)), 1, 0, 1)); menge(m, 1060, 9, 110, (44, 24, 40), 5, 0); return L
def s48():      # die Einzige
    L = tinteb(48, 1.15, k=.8); strahlen(L, 540, 560, (100, 126, 190), .14); e = P_(L, 1.0, (540, 1100), wipp(.008, 2)); curie(e, form(540, 500, 1.05), "offen", "froh"); [(lambda m: medaille(m, form(540 + v * 330, 740, .84)))(P_(L, 1.06, (540 + v * 330, 740), lambda t, v=v: (0, 7 * math.sin(t * 2.4 + v), 1, .05 * math.sin(t * 2 + v), 1))) for v in (-1, 1)]; schein_(L, 540, 420, 560, .35, .9); return L
def s49():      # Physik und Chemie
    L = [grund((74, 100, 164), (22, 28, 66), 49, .34)]; b = P_(L, .3); b.f([(540, -80), (1160, -80), (1160, 2000), (540, 2000)], (58, 120, 84), False); L.append(licht(280, 480, 480, (190, 210, 255), .5)); L.append(licht(810, 480, 480, (200, 255, 160), .5)); a = P_(L, 1.0, (275, 480), lambda t: (0, 0, 1, .5 * t, 1))
    for w in (0, 1.047, 2.094): a.s([(275 + 200 * math.cos(q) * math.cos(w) - 74 * math.sin(q) * math.sin(w), 480 + 200 * math.cos(q) * math.sin(w) + 74 * math.sin(q) * math.cos(w)) for q in np.linspace(0, 6.5, 40)], 13, FELLW, True, False); a.f(kreis(275 + 200 * math.cos(w), 480 + 200 * math.sin(w), 24), (250, 206, 106))
    a.f(kreis(275, 480, 44), ZINN); c = P_(L, 1.0, (810, 500), wipp(.04, 3)); kolben(c, form(810, 500, .98), RAD, .6); s = P_(L, 1.05); schild(s, form(275, 800, .9), "Physik", 200, 66, 104); schild(s, form(810, 800, .9), "Chemie", 200, 66, 104); [medaille(s, form(x, 970, .42)) for x in (275, 810)]; return L
def s50():      # die Namenlosen verblassen
    L = creme(50, .8, k=.6); h = P_(L, .5); haus(h, form(540, 560, .9), (0, 1, 2)); C = ((70, 66, 92), (96, 60, 56), (60, 84, 80), (92, 76, 60), (84, 60, 90))
    for i, x in enumerate((110, 325, 540, 755, 970)):
        e = P_(L, 1.0, (x, 900), lambda t, i=i: (0, 0, 1, 0, 1 - .93 * weich((t - 1.0 - .55 * ((i * 2) % 5)) / .7))); f = form(x, 720, .55); gewand(e, f, C[i], 1); e.f(f([(-50, 120), (50, 120), (60, 230), (-60, 230)]), (150, 134, 130), False); p = e.f(f(sp([(0, -165), (78, -152), (112, -90), (118, -10), (106, 74), (76, 148), (34, 194), (0, 202)])), (196, 180, 170)); e.in_(p, f([(40, -220), (30, 260), (300, 260), (300, -220)]), (150, 134, 130), False); (melone if i % 2 else zylinder)(e, f); schild(e, form(x, 960, .62), "?", 120, 60, 104)
    return L
def s52():      # die Notizbücher
    L = kupfer(52, .85, k=.7); t = P_(L, .8); pult(t, 880, (120, 74, 56)); e = P_(L, 1.0); 
    for i, (y, c, d) in enumerate(((840, (74, 88, 120), 0), (766, (140, 70, 62), 26), (692, (70, 108, 90), -20))): kasten(e, 250 + d, y - 36, 830 + d, y + 40, c); kasten(e, 270 + d, y - 24, 836 + d, y + 28, mal(PAPIER, .9)); [e.s([(280 + d, y + q), (830 + d, y + q)], 3, (170, 150, 130), False, False) for q in (-12, 2, 16)]; kasten(e, 246 + d, y - 36, 292 + d, y + 40, mal(c, .8))
    b = P_(L, 1.05, (540, 420), lambda t: (0, -30 * (1 - weich(t / .3)), 1, .06 + .02 * math.sin(t * 2), 1)); buch(b, form(540, 424, .95, dreh=.05), (62, 52, 72), "M. Curie"); return L
def s53():      # Radium in der Hand
    L = radium(53, .5, x=700, y=560, k=.8); e = P_(L, 1.0, (400, 1100), wipp(.01, 2)); curie(e, form(370, 540, 1.08), "offen", "froh", 14); h = P_(L, 1.06, (760, 700), wipp(.03, 2)); h.f([(726, 380), (794, 380), (794, 650), (760, 690), (726, 650)], (206, 232, 214, 150), False); h.f([(734, 500), (786, 500), (786, 644), (760, 676), (734, 644)], (226, 255, 180), False); h.s([(716, 380), (804, 380)], 18, FELLW, False, False); griff(h, 750, 760, 1, HC, KLEID, .95); schein_(L, 760, 580, 560, .95, 1.1, (170, 255, 120)); return L
def s54():      # strahlendes Heft
    L = radium(54, .42, y=560, k=.9); strahlen(L, 540, 560, (56, 112, 66), .2); e = P_(L, 1.0, (540, 560), wipp(.01, 2)); e.f([(130, 330), (330, 300), (540, 350), (750, 300), (950, 330), (950, 830), (750, 800), (540, 850), (330, 800), (130, 830)], (62, 46, 56), False); [e.f([(540, 340), (540 + v * 200, 296), (540 + v * 390, 320), (540 + v * 390, 800), (540 + v * 200, 776), (540, 826)], (222, 240, 180) if v < 0 else (204, 226, 164), False) for v in (-1, 1)]; [e.s([(180 + i * 22, 400 + k * 62 + 7 * (i % 2)) for i in range(14 - (k * 3) % 5)], 7, (40, 74, 70), True, False) for k in range(6)]; kolben(e, form(740, 540, .62), RAD2, .5); e.s([(620, 720), (860, 710)], 7, (40, 74, 70)); schein_(L, 540, 560, 700, .9, 1.05, (170, 255, 120)); w = P_(L, 1.1, (860, 260), lambda t: (0, 0, 1 + .06 * math.sin(t * 7), 0, 1)); trefoil(w, 860, 250, 120); return L
def s55():      # Bleikiste
    L = rauchg(55, .85, k=.6); schein_(L, 540, 560, 480, .55, .5, (170, 255, 120)); b = P_(L, .9); buch(b, form(400, 560, .7, dreh=-.05), (62, 52, 72)); buch(b, form(660, 570, .7, dreh=.06), (140, 70, 62)); K_ = (116, 122, 142); e = P_(L, 1.0); e.f([(150, 640), (930, 640), (890, 1010), (190, 1010)], K_, False); e.f([(700, 640), (930, 640), (890, 1010), (690, 1010)], mal(K_, .7), False); kasten(e, 130, 610, 950, 664, mal(K_, 1.3)); [e.f(kreis(x, y, 15), mal(K_, 1.5)) for x in (210, 870) for y in (720, 950)]; e.text((480, 840), "BLEI", FB(170), (44, 46, 62)); d = P_(L, 1.06, (150, 400), lambda t: (0, 0, 1, -.75 + .75 * weich((t - .7) / .5), 1)); kasten(d, 120, 330, 960, 392, mal(K_, 1.15)); kasten(d, 120, 380, 960, 400, mal(K_, .6)); return L
def s56():      # lesen im Schutzanzug
    L = tinteb(56, .95, k=.7); b = P_(L, .5); [kasten(b, 60, y, 1020, y + 14, (60, 72, 112)) for y in (260, 520)]; [kasten(b, 80 + i * 118, y - 150, 180 + i * 118, y, (124, 130, 150)) for y in (260, 520) for i in range(8)]; e = P_(L, 1.0, (540, 1100), wipp(.01, 2)); schutz(e, form(540, 440, 1.0)); h = P_(L, 1.06, (540, 860), wipp(.015, 2.4)); f = form(540, 850, .74); h.f(f([(-300, -160), (0, -120), (300, -160), (300, 170), (0, 210), (-300, 170)]), (62, 52, 72), False); [griff(h, 540 + v * 230, 880, -v, dict(h=(70, 74, 88)), (236, 214, 110), .8) for v in (-1, 1)]; schein_(L, 540, 720, 300, .6, 1.04, (170, 255, 120)); return L
def s57():      # Weiterschicken
    L = kupfer(57, 1.05, k=.7); e = P_(L, 1.0, (540, 900), wipp(.012, 2)); f = form(500, 580, 1.0); handy(e, f); g = form(500, 400, .56); einstein(e, g, "offen", "froh", koerper=False); e.f(kreis(500, 720, 210, 86), (184, 226, 150)); e.f([(620, 760), (720, 830), (580, 800)], (184, 226, 150), False); e.text((500, 712), "Für dich", FB(92), TINTE); s = P_(L, 1.08, (840, 300), lambda t: (260 * weich((t - 1.2) / .8), -220 * weich((t - 1.2) / .8), 1 + .08 * math.sin(t * 6), 0, 1 - weich((t - 1.7) / .3))); s.f([(720, 330), (980, 220), (880, 450), (840, 350)], FELLW, False); s.f([(840, 350), (980, 220), (800, 420)], (180, 190, 214), False); return L
def s58():      # Curie, Einstein, Zeitungen fliegen vorbei
    L = radium(58, 1.05, k=.8); strahlen(L, 540, 620, (160, 212, 126), .06)
    for i, (y, s, v) in enumerate(((420, .36, 1), (560, .3, -1), (360, .32, 1))): z = P_(L, .8, (540, y), lambda t, i=i, v=v: (v * (-760 + 330 * (t - i * 1.0)), 30 * math.sin(t * 2 + i), 1, .5 * math.sin(t * 1.4 + i), 1 - weich((t - 3.0) / .4))); zeitung(z, form(540, y, s), "SKANDAL!", "", 124)
    e = P_(L, 1.0, (290, 1100), wipp(.012, 2)); curie(e, form(290, 690, .98), "offen", "froh", 12); g = P_(L, 1.0, (800, 1100), wipp(.012, 2, 1.4)); einstein(g, form(800, 680, .98), "offen", "froh", -10); return L


PLAN = [("s01", None, "", "hart"), ("s02", "Nobelpreis nicht abholen", "", "schlag"), ("s03", "Neunzehnhundertelf ist", "", "hart"), ("s04", "Sie hat zwei", "glut", "hart"), ("s05", "entdeckt Polonium und", "", "hart"), ("s06", "und schon einen", "gold", "hart"), ("s07", "Trotzdem hat die", "", "blende"), ("s08", "sie in diesem", "", "hart"), ("s09", "Es fehlten ein", "", "hart"),
        ("s10", "Dann kommt es", "regen", "schlag"), ("s11", "Ihr Mann ist", "staub", "blende"), ("s12", "inzwischen liebt sie", "gold", "hart"), ("s13", "den Physiker Paul", "", "hart"), ("s14", "Der ist aber", "", "hart"), ("s15", "auch wenn die", "", "hart"), ("s16", "Zeitungen drucken private", "", "schlag"), ("s18", "Sie nennen Marie", "", "hart"), ("s19", "die eine französische", "", "hart"), ("s20", "Vor ihrem Haus", "funken", "hart"), ("s21", "sie muss mit", "", "hart"),
        ("s22", "In dieser Zeit", "", "blende"), ("s23", "von einem jungen", "", "hart"), ("s24", "den sie gerade", "", "hart"), ("s25", "Er heißt Albert", "gold", "schlag"), ("s26", "Er schreibt ihr", "", "hart"), ("s27", "dass dieser Pöbel", "", "hart"), ("s28", "Und er gibt", "", "hart"), ("s29", "Lesen Sie dieses", "", "hart"),
        ("s30", "Fast gleichzeitig", "", "hart"), ("s31", "Sie soll einen", "gold", "hart"), ("s32", "diesmal in Chemie", "", "hart"), ("s33", "Das hat vor", "", "hart"), ("s34", "Doch aus Stockholm", "", "blende"), ("s35", "auch ein Mitglied", "", "hart"), ("s36", "Wegen des Skandals", "", "hart"), ("s37", "wenn sie nicht", "staub", "hart"),
        ("s38", "Marie Curie könnte", "", "hart"), ("s39", "Sie ist erschöpft", "staub", "blende"), ("s40", "Stattdessen antwortet", "", "hart"), ("s41", "der Preis sei", "", "hart"), ("s42", "Und dann schreibt", "", "hart"), ("s43", "Es gibt keinen", "", "schlag"), ("s44", "und meinem Privatleben", "", "hart"),
        ("s45", "Dezember fährt sie", "schnee", "blende"), ("s46", "nimmt den Preis", "gold", "hart"), ("s47", "hält ihre Rede", "", "hart"), ("s48", "Bis heute ist", "gold", "hart"), ("s49", "in zwei verschiedenen", "", "hart"), ("s50", "Von den Leuten", "staub", "hart"),
        ("s52", "Ihre Notizbücher gibt", "staub", "blende"), ("s53", "Weil sie jahrelang", "", "hart"), ("s54", "strahlen sie bis", "", "hart"), ("s55", "Sie liegen in", "", "hart"), ("s56", "und wer sie", "", "hart"), ("s57", "Schick das jemandem", "", "hart"), ("s58", "und der Einsteins", "gold", "hart")]
ZITATE = [("Lesen Sie dieses", "nicht", "Albert Einstein an Marie Curie,", "November 1911 (sinngemäß übersetzt)"), ("Es gibt keinen", "Privatleben", "Marie Curie an das", "Nobelkomitee, 1911 (gekürzt)")]
TITEL = ("s07", [("EINSTEINS BRIEF", 150, "GARABD.TTF", 76, 4, False), ("AN MARIE CURIE", 236, "GARABD.TTF", 60, 7, True)]); SCHLUSS = [("Einfach nicht", 170, "GARAIT.TTF", 92, 0, False), ("LESEN", 274, "GARABD.TTF", 84, 9, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"Neunzehnhundertelf": "1911"}; STICH = (.99, 1.01, 1.0)
