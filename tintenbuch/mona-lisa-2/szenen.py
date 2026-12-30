"""Mona Lisa 2, aus der Sicht des Täters: Terrakotta, Zypressengrün und Adriablau (Florenz), dazu der rote Saal aus Teil 1. Eigene Figuren: Vincenzo Peruggia, Klempner, Kunsthändler, Museumsdirektor, Richter, Leonardo; Florenz, Stiefel Italiens, Maultier, Nachtzug. Das Gemälde ist nur angedeutet."""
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



# ── Neu in dieser Folge ──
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


# ── Einstellungen ──
def s01():      # Dieb hinter der Glasscheibe
    L = []; wand(L, 1.15, 3); L.append(licht(540, 480, 700, (255, 220, 150), .5)); e = E(.95, mitte=(300, 1100), weg=lambda t: (-60 + 60 * weich(t / .8), 0, 1, .012 * math.sin(t * 3), 1)); peruggia(e, form(270, 520, .98), "offen", "froh", 14); L.append(e); r = E(1.0); q = form(740, 620, .98); rahmen(r, q); L.append(r); g = E(1.05, mitte=(740, 620)); scheibe(g, q, 240, 322); L.append(g)
    h = E(1.1, mitte=(470, 850), weg=lambda t: (0, 0, 1, .05 * math.sin(t * 5), 1)); griff(h, 500, 850, 1, HP, KITTEL, 1.0); L.append(h); return L
def s02():      # Schraube im Schutzkasten
    L = []; wand(L, .95, 5, False); r = E(.9); q = form(400, 400, 1.3); rahmen(r, q); L.append(r); g = E(1.0); scheibe(g, q, 236, 316); L.append(g); d = E(1.1, mitte=(707, 811), weg=lambda t: (4 * math.sin(t * 14), 3 * math.cos(t * 14), 1, .06 * math.sin(t * 7), 1)); dreher(d, 707, 811, 1); L.append(d); return L
def s03():
    L = terra(15, 1.05, k=.7); strahlen(L, 540, 560, (226, 132, 88)); e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 2.4)); peruggia(e, form(540, 520, 1.1), "offen", "ernst"); L.append(e); s = E(1.05, mitte=(540, 960), weg=FH(.2, .35, 200)); kasten(s, 170, 890, 910, 1040, TINTE); kasten(s, 180, 900, 900, 1030, PAPIER); s.text((540, 962), "Vincenzo Peruggia", FB(88), TINTE); L.append(s); return L
def s04():
    L = adria(17, 1.05, k=.7); [L[-1] for _ in ()]; w = E(.4); r = np.random.default_rng(3); [w.s([(x, y), (x + 26, y - 12), (x + 52, y), (x + 78, y - 12), (x + 104, y)], 7, (150, 208, 214)) for x, y in zip(r.uniform(-20, 1000, 26), r.uniform(60, 1100, 26))]; L.append(w); e = E(1.0); italien(e, form(500, 540, .98)); L.append(e); n = E(1.08, mitte=(400, 160), weg=lambda t: (0, -220 * (1 - weich(t / .3)), 1, 0, 1)); n.f([(400, 300), (350, 190), (360, 130), (400, 104), (440, 130), (450, 190)], (214, 44, 44)); n.f(kreis(400, 172, 22), FELLW); L.append(n); return L
def s05():
    L = paris(19, 1.1, y=360, k=.6); b = E(.4); eiffel(b, 790, 940, 1.2); L.append(b); daecher(L, 900, (112, 104, 140), .6, 8); e = E(1.0, mitte=(420, 1100), weg=lambda t: (-70 + 45 * t, -14 * abs(math.sin(t * 5)), 1, .01 * math.sin(t * 5), 1)); [e.s([(120 + u, 300 + u * .3), (820 + u, 560 + u * .3)], 24, (176, 120, 72), False, False) for u in (0, 60)]; [e.s([(120 + 90 * i, 300 + 33 * i), (184 + 90 * i, 322 + 33 * i)], 18, (150, 98, 60), False, False) for i in range(1, 8)]; geher(e, form(420, 640, 1.25)); L.append(e); boden(L, 1130, (70, 62, 92), 1.02); return L
def s06():      # Titelbild: Louvre
    L = adria(21, .8, y=460, k=.6); daecher(L, 820, (170, 112, 92)); boden(L, 1010, (132, 96, 80)); e = E(1.0); louvre(e, form(540, 780, .84)); L.append(e)
    m = E(1.1, weg=lambda t: (-120 + 70 * t, -6 * abs(math.sin(t * 6)), 1, 0, 1)); g = form(460, 1010, .42); geher(m, g); m.f(g([(150, -90), (400, -90), (400, 250), (150, 250)]), (150, 176, 186), False); m.f(g([(166, -74), (384, -74), (384, 234), (166, 234)]), (206, 232, 236), False); m.f(g([(300, -74), (350, -74), (220, 234), (170, 234)]), (240, 250, 250), False); m.s(g([(10, -50), (90, 60), (170, 60)]), 24, KITTEL, True, False); m.f(g(kreis(170, 60, 27)), HP["h"]); L.append(m); return L
def s07():      # Bauplan: vier Haken
    L = [grund((52, 100, 146), (26, 54, 92), 23, .2)]; b = E(.4); [b.s([(x, 0), (x, 1400)], 3, (84, 134, 176), False, False) for x in range(0, 1081, 90)]; [b.s([(0, y), (1080, y)], 3, (84, 134, 176), False, False) for y in range(0, 1400, 90)]; L.append(b); e = E(1.0); W_ = (232, 240, 244); [e.s([(540 - x, 540 - y), (540 + x, 540 - y), (540 + x, 540 + y), (540 - x, 540 + y), (540 - x, 540 - y)], w, W_, False, False) for x, y, w in ((290, 390, 12), (220, 320, 7))]; e.s(kreis(540, 420, 74, 94) + [(614, 420)], 7, W_, True, False); e.s([(360, 850), (390, 640), (480, 540), (600, 540), (690, 640), (720, 850)], 7, W_, True, False); L.append(e)
    for i, (x, y) in enumerate(((390, 270), (690, 270), (390, 800), (690, 800))): z = E(1.05, mitte=(x, y), weg=lambda t, i=i: (0, 0, 1 + .8 * (1 - weich((t - .2 - i * .28) / .2)), 0, weich((t - .2 - i * .28) / .1))); haken(z, x, y, 1.15); z.s([(x + 80 * math.cos(a), y + 10 + 80 * math.sin(a)) for a in np.linspace(0, 6.4, 24)], 11, (246, 110, 70), True, False); L.append(z)
    return L
def s08():      # leerer Stuhl des Wärters
    L = []; wand(L, .8, 25); L.append(licht(600, 600, 560, (255, 226, 160), .4)); b = E(.7); mal_(b, 190, 420, 110, 150, 0); b.f(kreis(850, 330, 134, n=40), TINTE); b.f(kreis(850, 330, 116, n=40), PAPIER); [b.s([(850 + 92 * math.cos(a), 330 + 92 * math.sin(a)), (850 + 108 * math.cos(a), 330 + 108 * math.sin(a))], 8, TINTE, False, False) for a in np.arange(12) * .5236]; b.s([(850, 330), (800, 290)], 13, TINTE, False); b.s([(850, 330), (850, 246)], 9, TINTE, False); L.append(b); e = E(1.0); H_ = (140, 86, 58); [kasten(e, x, 560, x + 34, 1100, H_) for x in (370, 650)]; kasten(e, 370, 560, 684, 606, H_); [kasten(e, x, 600, x + 20, 820, mal(H_, .8)) for x in (440, 517, 594)]; e.f([(340, 820), (714, 820), (744, 880), (310, 880)], mal(H_, 1.2), False); [kasten(e, x, 880, x + 36, 1120, mal(H_, .7)) for x in (316, 702)]; L.append(e)
    k = E(1.05, mitte=(690, 600), weg=lambda t: (0, 0, 1, .10 * math.sin(t * 3) * math.exp(-t * .6), 1)); kepi(k, form(664, 700, .95, dreh=.12), mal(UNI, 1.1)); L.append(k); return L
def s09():      # Kalenderblatt
    L = zypr(27, 1.05, k=.7); e = E(1.0, mitte=(540, 220), weg=wipp(.02, 2.4)); kasten(e, 226, 240, 866, 960, TINTE); kasten(e, 220, 230, 856, 948, PAPIER); kasten(e, 220, 230, 856, 400, (188, 56, 52)); e.text((538, 316), "August", FB(110), FELLW); e.text((538, 520), "21", FB(270), TINTE); e.text((538, 700), "Montag", FB(140), (188, 56, 52)); [e.s([(x, 180), (x, 280)], 22, BLECH, False, False) for x in (360, 716)]; L.append(e); z = E(1.06, mitte=(540, 700), weg=lambda t: (0, 0, 1 + .9 * (1 - weich((t - 1.0) / .2)), 0, weich((t - 1.0) / .08))); q = form(540, 850, 1, dreh=-.09); z.f(q([(-270, -58), (270, -58), (270, 58), (-270, 58)]), PAPIER, False); z.s(q([(-270, -58), (270, -58), (270, 58), (-270, 58), (-270, -58)]), 12, (188, 40, 44), False, False); ft(z, q, 0, -6, "geschlossen", 100, (188, 40, 44)); L.append(z); return L
def s10():      # Peruggia geht hinein
    L = rosa_(29); s = E(.3, mitte=(230, 500), weg=lambda t: (0, -26 * t, 1, 0, 1)); s.f(kreis(230, 520, 120, n=36), (255, 232, 160)); L.append(s); daecher(L, 860, (164, 108, 124), .35, 6); b = E(.7); kasten(b, 640, -60, 1160, 1140, STEINF); [kasten(b, 640, y, 1160, y + 7, mal(STEINF, .8)) for y in range(40, 1140, 110)]; kasten(b, 744, 330, 1010, 1140, mal(STEINF, .6)); kasten(b, 764, 350, 1010, 1140, (56, 40, 60)); L.append(b); boden(L, 1130, (120, 86, 98), .75); e = E(1.0, mitte=(400, 1100), weg=lambda t: (-130 + 110 * t, -14 * abs(math.sin(t * 5)), 1, .012 * math.sin(t * 5), 1)); geher(e, form(430, 640, 1.22)); L.append(e); return L
rosa_ = lambda s, h=1.0: neu((236, 168, 142), (150, 86, 100), s, h, x=230, y=500, k=.8)
def s11():      # Viele Kittel
    L = ocker(31, .95); [L.append(x) for x in ()]
    for j, (y, s, xs) in enumerate(((430, .56, (150, 410, 670, 930)), (640, .8, (90, 540, 990)))):
        for i, x in enumerate(xs):
            e = E(.9 + .1 * j, mitte=(x, 1100), weg=lambda t, i=i, j=j: (0, 7 * math.sin(t * 2.4 + i * 1.7 + j), 1, 0, 1)); f = form(x, y, s)
            if j and i == 1: peruggia(e, f, "offen", "ernst", 0)
            else: hr = ((176, 120, 66), (90, 60, 50), (170, 164, 160), (60, 42, 44))[(i + 2 * j) % 4]; mann(e, f, 1, "offen", ("ernst", "froh")[i % 2], (12, -12)[i % 2], KITTEL, hr, HR); (i + j) % 2 or schnauz(e, f, mal(hr, 1.1), 84, 1.2); e.f(f([(-134, -96), (-150, -170), (-60, -230), (60, -234), (150, -170), (134, -96)]), mal(hr, .7) if i % 2 else (92, 110, 140))
            L.append(e)
    p = E(1.1, mitte=(540, 150), weg=lambda t: (0, 14 * math.sin(t * 6), 1, 0, weich((t - 1.4) / .2))); p.f([(505, 210), (575, 210), (575, 300), (620, 300), (540, 392), (460, 300), (505, 300)], (214, 44, 44), False); L.append(p); return L
def s12():      # leerer Saal, Bild wird abgenommen
    L = []; wand(L, 1.05, 33); L.append(licht(540, 480, 640, (255, 224, 150), .5)); b = E(.7); [mal_(b, x, 480, 80, 130, i) for i, x in enumerate((90, 990))]; leerstelle(b, 540, 500, 210, 290, .9); L.append(b); t0 = seit("Der Saal ist leer", "Er nimmt die Mona") ; e = E(1.0, mitte=(540, 500), weg=lambda t: (24 * math.sin(t * 5) * weich((t - t0 - .4) / .3), 250 * weich((t - t0 - .6) / 1.4), 1 + .12 * weich((t - t0 - .3) / .8), 0, 1)); rahmen(e, form(540, 500, .98)); L.append(e)
    h = E(1.05, mitte=(540, 500), weg=lambda t: (24 * math.sin(t * 5) * weich((t - t0 - .4) / .3), 1600 * (1 - weich((t - t0 + .1) / .45)) + 250 * weich((t - t0 - .6) / 1.4), 1 + .12 * weich((t - t0 - .3) / .8), 0, 1)); [griff(h, 540 + v * 246, 600, -v, HP, KITTEL, 1.05) for v in (-1, 1)]; L.append(h); return L
def s13():
    L = nachtb(35, 1.15, x=250, y=300, k=.7, c=(200, 220, 255)); w = E(.4); kasten(w, 700, 120, 980, 480, (170, 200, 220)); w.s([(840, 120), (840, 480)], 14, TINTE, False, False); w.s([(700, 300), (980, 300)], 14, TINTE, False, False); L.append(w); b = E(.6); [(kasten(b, -80, 600 + i * 84, 330 + i * 150, 2000, mal((116, 96, 136), 1 - .07 * i)), kasten(b, -80, 600 + i * 84, 330 + i * 150, 614 + i * 84, (184, 160, 190))) for i in reversed(range(7))]; L.append(b)
    e = E(1.0, mitte=(480, 700), weg=lambda t: (-150 + 110 * t, -90 + 62 * t - 14 * abs(math.sin(t * 7)), 1, .02 * math.sin(t * 7), 1)); geher(e, form(430, 520, 1.05), bild=True); L.append(e); return L
def s14():      # Rahmen bleibt zurück
    L = nachtb(37, 1.0, y=500, k=.6); b = E(.6); [(kasten(b, -80, 1010 - i * 150, 1160, 1160 - i * 150, mal((116, 96, 136), .8 - .08 * i)), kasten(b, -80, 1010 - i * 150, 1160, 1024 - i * 150, (184, 160, 190))) for i in range(3)]; L.append(b); r = E(.95); rahmen(r, form(320, 620, 1.05, dreh=-.12), leer=(70, 56, 92)); L.append(r); e = E(1.0, mitte=(740, 600), weg=lambda t: (-330 * (1 - weich((t - .2) / .9)), 30 * (1 - weich((t - .2) / .9)), 1, -.16 * (1 - weich((t - .2) / .9)), 1)); tafel_(e, form(740, 590, 1.0, dreh=.05)); griff(e, 935, 720, -1, HP, KITTEL, 1.0); L.append(e); return L
def schweiss(e, f, P): [e.f(f([(x, y - 30), (x + 16, y + 6), (x, y + 22), (x - 16, y + 6)]), (170, 220, 240)) for x, y in P]
def s15():
    L = terra(39, .85, k=.5); e = E(1.0, mitte=(540, 1100), weg=lambda t: (4 * math.sin(t * 13), 0, 1, 0, 1)); f = form(540, 600, 1.35); peruggia(e, f, "gross", "ernst", 0); L.append(e); w = E(1.05, mitte=(540, 600), weg=lambda t: (0, 70 * ((t * .8) % 1), 1, 0, 1 - ((t * .8) % 1) ** 3)); schweiss(w, f, ((-128, -80), (134, -50), (-60, -130))); L.append(w); return L
def s16():      # auf dem Seil
    L = adria(41, .95, y=300, k=.6); daecher(L, 1080, (60, 92, 124), .3, 9); s = E(.95); s.s([(-60, 830), (540, 880), (1140, 830)], 14, (70, 46, 50), True, False); L.append(s); e = E(1.0, mitte=(540, 880), weg=lambda t: (0, 0, 1, .13 * math.sin(t * 3.4), 1)); e.s([(110, 560), (970, 560)], 16, (150, 98, 60), False, False); geher(e, form(520, 540, .86), bild=True); L.append(e); return L
def s17():      # verschlossene Tür
    L = nachtb(43, 1.0, y=560, k=.6); b = E(.8, mitte=(540, 600), weg=lambda t: (5 * math.sin(t * 30) * (1 if (t % 1.1) < .5 else 0), 0, 1, 0, 1)); tuerf(b, 250, 60, 830, 1180, (130, 78, 58)); b.f(kreis(730, 640, 62), MESS2); b.f(kreis(730, 640, 48), MESS); kasten(b, 690, 730, 770, 880, MESS2); b.f(kreis(730, 780, 17), TINTE); b.f([(722, 786), (738, 786), (746, 838), (714, 838)], TINTE, False); L.append(b); kr = E(.9); kasten(kr, 200, 380, 880, 440, (92, 100, 120)); kasten(kr, 200, 380, 880, 392, BLECH); [kr.f(kreis(x, 410, 17), (52, 56, 76)) for x in (240, 840)]; L.append(kr)
    h = E(1.05, mitte=(730, 640), weg=lambda t: (0, 0, 1, .10 * math.sin(t * 30) * (1 if (t % 1.1) < .5 else 0), 1)); griff(h, 760, 640, -1, HP, KITTEL, 1.05); L.append(h); return L
def zange(e, f): e.s(f([(0, 220), (0, -60)]), 46 * f.s, (196, 66, 56), False, False); e.f(f([(-46, -50), (46, -50), (56, -150), (100, -190), (60, -250), (-20, -240), (30, -180), (-20, -130), (-60, -150)]), BLECH)
def s18():
    L = zypr(45, 1.05, k=.7); b = E(.6); [b.s([(x, -40), (x, 1300)], 46, (110, 128, 136), False, False) or b.s([(x - 10, -40), (x - 10, 1300)], 14, (190, 206, 210), False, False) for x in (110, 960)]; [kasten(b, x - 36, y, x + 36, y + 44, (82, 96, 108)) for x in (110, 960) for y in (260, 760)]; L.append(b); e = E(1.0, mitte=(540, 1100), weg=lambda t: (420 * (1 - weich(t / .9)), -16 * abs(math.sin(t * 6)) * (1 - weich((t - .7) / .3)), 1, .012 * math.sin(t * 3), 1)); klempner(e, form(500, 580, 1.08), "offen", "lach", -8); zange(e, form(860, 760, 1.05, dreh=.16)); griff(e, 850, 890, -1, HR, (70, 108, 150), .95); L.append(e); return L
def s19():      # Kollegen
    L = ocker(47, 1.0, k=.7)
    for x, v, fn, m in ((280, 1, klempner, "lach"), (800, -1, peruggia, "ernst")): e = E(1.0, mitte=(x, 1100), weg=lambda t, v=v: (0, 7 * math.sin(t * 5 + v), 1, .012 * math.sin(t * 4 + v), 1)); fn(e, form(x, 700, .9), "offen", m, 14 * v); L.append(e)
    b = E(1.05, mitte=(330, 440), weg=lambda t: (0, 0, .3 + .7 * weich((t - .2) / .3), 0, weich((t - .2) / .1))); sprech(b, 130, 150, 760, 340, 330, 460); b.text((445, 240), "Ein Kollege!", FB(100), TINTE); L.append(b); return L
def s20():      # Schlüssel dreht sich
    L = nachtb(49, 1.1, x=700, y=600, k=.7); l = E(.5); kasten(l, 560, -40, 1160, 1300, (255, 230, 150)); L.append(l); d = E(.9, mitte=(-80, 600), weg=lambda t: (-140 * weich((t - .8) / .8), 0, 1, 0, 1)); tuerf(d, -60, -60, 780, 1300, (130, 78, 58)); kasten(d, 560, 440, 720, 800, MESS2); kasten(d, 572, 452, 708, 788, MESS); d.f(kreis(640, 620, 30), TINTE); L.append(d); k = E(1.05, mitte=(640, 620), weg=lambda t: (-140 * weich((t - .8) / .8), 0, 1, -1.3 * weich(t / .7), 1)); k.s([(640, 620), (900, 620)], 34, (214, 204, 170), False, False); k.s([(965 + 70 * math.cos(a), 620 + 70 * math.sin(a)) for a in np.linspace(0, 6.4, 20)], 32, (214, 204, 170), True, False); L.append(k); return L
def s21():
    L = paris(51, 1.1, k=.7); strahlen(L, 540, 560, (132, 152, 190)); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, 1 + .02 * math.sin(t * 2), .01 * math.sin(t * 2), 1)); polizist(e, form(540, 560, 1.15), "zu", "ernst"); L.append(e)
    m = E(1.05, mitte=(860, 300), weg=lambda t: (0, 0, .4 + .6 * weich((t - 1.0) / .3), .1 * math.sin(t * 3), weich((t - 1.0) / .1))); m.f([(860 + (118 if i % 2 else 92) * math.cos(i * .2618), 300 + (118 if i % 2 else 92) * math.sin(i * .2618)) for i in range(24)], MESS, False); m.f(kreis(860, 300, 80), mal(MESS, 1.15)); m.text((860, 292), "1.", FB(110), TINTE); L.append(m); return L
def s22():      # Beamter erklärt, drei Finger
    L = kalk(53, 1.0, k=.6); e = E(1.0, mitte=(460, 1100), weg=wipp(.01, 2.4)); polizist(e, form(400, 440, .92), "offen", "ernst", 8); L.append(e); h = E(1.05, mitte=(830, 800), weg=wipp(.05, 5)); arm(h, [(930, 1250), (880, 960), (828, 690)], 112, UNIP); h.f(kreis(826, 640, 82, 84), SCHWARZ); [finger(h, [(780 + i * 46, 600), (756 + i * 70, 420 + abs(i - 1) * 24)], 44, HR["h"]) for i in range(3)]; h.f(kreis(826, 640, 74, 76), HR["h"]); finger(h, [(770, 680), (850, 670)], 40, HR["h"]); L.append(h); return L
def s23():      # Tage 1, 2, 3
    L = adria(55, 1.0, k=.7)
    for i, x in enumerate((220, 540, 860)): e = E(1.0, mitte=(x, 300), weg=lambda t, i=i: (0, -500 * (1 - weich((t - .2 - .35 * i) / .3)), 1, .03 * math.sin(t * 3 + i), 1)); kasten(e, x - 132, 300, x + 146, 660, TINTE); kasten(e, x - 140, 290, x + 138, 650, PAPIER); kasten(e, x - 140, 290, x + 138, 370, (188, 56, 52)); e.text((x, 330), "Tag", FB(66), FELLW); e.text((x, 505), str(i + 1), FB(210), TINTE); L.append(e)
    return L
def spinnweb(e, x, y, r, v=1, u=1): A = np.linspace(0, math.pi / 2, 5); [e.s([(x, y), (x + v * r * math.cos(a), y + u * r * math.sin(a))], 5, (226, 226, 232), False, False) for a in A]; [e.s([(x + v * r * k * math.cos(a) * (.88 if i % 2 else 1), y + u * r * k * math.sin(a) * (.88 if i % 2 else 1)) for i, a in enumerate(np.linspace(0, math.pi / 2, 9))], 4, (226, 226, 232), True, False) for k in (.3, .55, .8, 1)]
def s24():      # eingestaubter Beamter
    L = paris(57, .75, k=.5); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 8 * math.sin(t * 1.6), 1, .02 * math.sin(t * 1.6), 1)); f = form(540, 560, 1.05); polizist(e, f, "zu", "ernst"); bart(e, f, (196, 192, 190), 330); L.append(e); w = E(1.1); spinnweb(w, 0, 0, 420); spinnweb(w, 1080, 0, 360, -1); w.s([(650, 296), (900, 120)], 5, (226, 226, 232), False); L.append(w); d = E(1.12, mitte=(860, 330), weg=lambda t: (0, 40 * math.sin(t * 1.6), 1, 0, 1)); d.s([(860, -60), (860, 330)], 4, (226, 226, 232), False, False); d.f(kreis(860, 350, 32, 38), TINTE); [d.s([(860, 350), (860 + v * 54, 316 + i * 22), (860 + v * 70, 350 + i * 24)], 7, TINTE, False, False) for v in (-1, 1) for i in range(4)]; L.append(d)
    s = E(1.08, mitte=(540, 1000), weg=FH(.3, .3)); kasten(s, 230, 950, 850, 1070, TINTE); kasten(s, 238, 958, 842, 1062, PAPIER); s.text((540, 1008), "Über 2 Jahre", FB(90), (188, 56, 52)); L.append(s); return L
def s25():
    L = terra(59, .75, y=600, k=.4); boden(L, 1010, (96, 50, 46)); e = E(.95); f = form(540, 720, 1.05); koffer(e, f); L.append(e); schein_(L, 540, 480, 560, .8, .96); m = E(.98, mitte=(540, 600), weg=lambda t: (0, 60 - 60 * weich(t / .8), 1, 0, 1)); tafel_(m, form(540, 500, .9)); L.append(m); v = E(1.0); K_ = (142, 88, 58); v.f(f([(-352, 20), (352, 20), (370, 330), (-370, 330)]), K_, False); [v.f(f([(x - 26, 20), (x + 26, 20), (x + 28, 330), (x - 28, 330)]), mal(K_, .6), False) for x in (-220, 220)]; [v.f(f([(x - 24, 30), (x + 24, 30), (x + 24, 90), (x - 24, 90)]), MESS, False) for x in (-220, 220)]; v.s(f([(-80, 190), (-60, 140), (60, 140), (80, 190)]), 26, mal(K_, .4), True, False); v.s(f([(-352, 20), (352, 20)]), 12, mal(K_, 1.4), False, False); L.append(v); return L
def s26():      # Haus in Paris, ein Fenster leuchtet
    L = nachtb(61, 1.15, y=300, k=.6, c=(190, 210, 255)); s = E(.2); [stern(s, x, y, 17) for x, y in ((120, 160), (330, 90), (620, 140), (900, 240), (760, 60))]; L.append(s); b = E(.35); eiffel(b, 880, 900, 1.0, (32, 34, 66)); L.append(b); daecher(L, 900, (52, 50, 92), .5, 4); e = E(1.0); kasten(e, 230, 330, 790, 1300, (122, 104, 132)); kasten(e, 640, 330, 790, 1300, (88, 74, 104)); e.f([(200, 340), (270, 190), (750, 190), (820, 340)], (62, 66, 104), False); [kasten(e, x, 110, x + 50, 200, (108, 70, 76)) for x in (320, 650)]
    for r, y in enumerate((420, 650, 880)):
        for c, x in enumerate((290, 450, 620)): an = (r, c) == (1, 1); an or (kasten(e, x - 8, y - 8, x + 118, y + 158, mal((122, 104, 132), 1.3)), kasten(e, x, y, x + 110, y + 150, (40, 38, 66)), e.s([(x + 55, y), (x + 55, y + 150)], 7, (122, 104, 132), False, False))
    L.append(e); schein_(L, 505, 725, 330, 1.0, 1.0); w = E(1.02); kasten(w, 412, 620, 598, 836, (236, 222, 200)); kasten(w, 424, 632, 586, 824, (255, 216, 120)); rahmen(w, form(505, 728, .30), w=20); L.append(w); return L
def blaetter(L, n=16, T=1.08, seed=4):
    r = np.random.default_rng(seed); C = [(214, 92, 40), (236, 160, 52), (170, 58, 40), (226, 126, 48)]
    for j in range(4):
        e = E(T + .03 * j, mitte=(540, 500), weg=lambda t, j=j: (60 * math.sin(t * 1.4 + j) - 30 * t, 150 * t * (1 + .2 * j) - 200, 1, .12 * math.sin(t * 1.8 + j), 1))
        for i in range(n // 4): f = form(r.uniform(40, 1040), r.uniform(-60, 900), r.uniform(.5, .95), dreh=r.uniform(0, 6)); c = C[(i + j) % 4]; e.f(f([(0, -70), (34, -30), (30, 20), (0, 60), (-30, 20), (-34, -30)]), c); e.s(f([(0, -56), (0, 96)]), 6 * f.s, mal(c, .55), False)
        L.append(e)
def s27():
    L = ocker(63, 1.0, y=380, k=.7); b = E(.6); [(b.s([(x, 1150), (x + 14, 700), (x - 6, 380)], 54, (92, 58, 50), True, False), [b.f(kreis(x + dx, 330 + dy, r), c) for dx, dy, r, c in ((-90, 40, 130, (206, 96, 44)), (90, 20, 140, (228, 136, 50)), (0, -90, 150, (236, 164, 60)))]) for x in (170, 910)]; L.append(b); boden(L, 1080, (150, 88, 56), .7); blaetter(L); e = E(1.2); e.text((540, 520), "Herbst", FB(150), (92, 34, 40)); e.text((540, 700), "1913", FB(230), (92, 34, 40)); L.append(e); return L
def s28():      # das Bild schaut aus dem Koffer
    L = rosa_(65, .95); b = E(.35); eiffel(b, 850, 900, .9, (120, 78, 104)); L.append(b); daecher(L, 900, (150, 98, 116), .5, 12); boden(L, 1140, (104, 72, 88), .7); e = E(1.0, mitte=(480, 1100), weg=lambda t: (-90 + 70 * t, -14 * abs(math.sin(t * 5)), 1, .012 * math.sin(t * 5), 1)); g = form(400, 640, 1.22); geher(e, g, (92, 104, 140)); q = form(690, 950, .46); tafel_(e, form(690, 810, .52, dreh=.14)); koffer(e, q, False); e.s([(505, 770), (620, 880), (690, 985)], 0.1, KITTEL); arm(e, [(400, 590), (520, 740), (640, 900), (684, 990)], 50, (92, 104, 140)); e.f(kreis(690, 1002, 32), HP["h"]); L.append(e); return L
def s29():      # Brief fliegt nach Florenz
    L = ocker(67, 1.0, y=380, k=.8); s = E(.3); s.f(kreis(860, 230, 100, n=36), (255, 240, 180)); L.append(s); florenz(L, 1040, 1.0, .6, 470); e = E(1.05, mitte=(540, 400), weg=lambda t: (-420 + 330 * weich(t / 1.8) + 10 * t, 90 - 130 * math.sin(min(1, t / 1.8) * 1.6), 1, -.2 + .2 * weich(t / 1.8), 1)); f = form(800, 300, .6); [e.s(f([(-300, y), (-480 - 40 * i, y + 30)]), 11, FELLW) for i, y in enumerate((-100, 10, 120))]; e.f(f([(-260, -170), (270, -170), (270, 184), (-260, 184)]), TINTE, False); e.f(f([(-266, -176), (260, -176), (260, 174), (-266, 174)]), PAPIER, False); e.s(f([(-266, -176), (0, 40), (260, -176)]), 10, (150, 110, 96), False, False); e.f(f(kreis(0, 36, 46)), (188, 56, 52)); L.append(e); return L
def s30():      # Brieftext
    L = terra(69, 1.0, k=.7); e = E(1.0, mitte=(540, 700), weg=wipp(.01, 2)); f = form(520, 560, 1.0, dreh=-.04); blatt(e, f, 380, 440); ft(e, f, 0, -330, "Zu verkaufen:", 92, TINTE, 0, FK); L.append(e); m = E(1.02, mitte=(540, 560), weg=lambda t: (0, 0, 1 + .25 * (1 - weich((t - .4) / .3)), 0, weich((t - .4) / .15))); rahmen(m, form(515, 555, .72, dreh=-.04)); ft(m, f, 0, 350, "Mona Lisa", 110, (188, 56, 52), 0, FK); L.append(m); h = E(1.1, mitte=(900, 960), weg=lambda t: (12 * math.sin(t * 9), 8 * math.cos(t * 11), 1, 0, 1)); h.s([(760, 880), (930, 700)], 18, (150, 98, 60), False); arm(h, [(1180, 1300), (1060, 1130), (930, 940)], 110, KITTEL); h.f(kreis(890, 900, 60, 56), HP["h"]); [finger(h, [(890, 866 + i * 26), (806, 838 + i * 26)], 30, HP["h"]) for i in range(3)]; L.append(h); return L
def s31():      # Peruggia als Leonardo verkleidet
    L = zypr(71, 1.05, k=.7); e = E(1.0, mitte=(540, 1100), weg=wipp(.012, 2.6)); f = form(540, 470, 1.0); peruggia(e, f, "offen", "ernst", 0, tuch=False); k = (150, 50, 58); L.append(e)
    b = E(1.05, mitte=(540, 520), weg=lambda t: (0, -420 * (1 - weich(t / .35)), 1, .02 * math.sin(t * 3), 1)); b.f(f([(-134, -84), (-176, -150), (-110, -240), (20, -262), (150, -226), (180, -140), (134, -84), (0, -122)]), k); L.append(b); a = E(1.04, mitte=(540, 560), weg=lambda t: (0, 500 * (1 - weich((t - .3) / .35)), 1, .015 * math.sin(t * 3 + 1), 1)); c = (226, 220, 210); p = a.f(f([(-130, -10), (-104, 40), (-90, 118), (0, 130), (90, 118), (104, 40), (130, -10), (134, 130), (96, 270), (0, 420), (-96, 270), (-134, 130)]), c); a.rillen(p, 1.5, 24, 7, (160, 150, 150), .2, 1, 4); a.s(f([(-128, -6), (-136, -60)]), 7, TINTE, False); a.s(f([(128, -6), (136, -60)]), 7, TINTE, False); a.f(f([(-40, 140), (0, 134), (40, 140), (0, 160)]), HP["l"]); L.append(a)
    s = E(1.08, mitte=(540, 980), weg=FH(.8, .3, 160)); kasten(s, 260, 930, 820, 1060, TINTE); kasten(s, 268, 938, 812, 1052, PAPIER); s.text((540, 990), "„Leonardo“", FK(100), (40, 60, 120)); L.append(s); return L
def s32():      # Händler lacht über den Brief
    L = terra(73, 1.0, k=.6); b = E(.6); [mal_(b, x, y, 80, 100, i) for i, (x, y) in enumerate(((130, 260), (950, 260), (950, 600)))]; L.append(b); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 11 * abs(math.sin(t * 8)) * (1 - weich((t - 2.6) / .5)), 1, .014 * math.sin(t * 8), 1)); geri(e, form(540, 540, 1.1), "offen", "lach", -4); L.append(e); h = E(1.06, mitte=(220, 900), weg=wipp(.04, 7)); f = form(230, 830, .5, dreh=-.12); blatt(h, f, 260, 330); ft(h, f, 0, -190, "Mona Lisa", 116, (188, 56, 52), 0, FK); boegen(h, 130, 860, 190, 40, 4, TINTE, 3, 6); griff(h, 330, 960, -1, HR, ZYP, .9); L.append(h); return L
def s33():      # Direktor mit Lupe
    L = adria(75, 1.0, k=.6); e = E(1.0, mitte=(540, 1100), weg=lambda t: (300 * (1 - weich(t / .5)), 0, 1, .01 * math.sin(t * 2.4), 1)); poggi(e, form(660, 560, 1.06), "offen", "ernst", -10); L.append(e); g = E(.98, mitte=(200, 1100), weg=wipp(.01, 2.4, 1)); geri(g, form(190, 720, .78), "offen", "froh", 14); L.append(g)
    h = E(1.08, mitte=(600, 800), weg=lambda t: (300 * (1 - weich(t / .5)) + 10 * math.sin(t * 2), 8 * math.cos(t * 2), 1, 0, 1)); h.s([(520, 900), (470, 1040)], 34, (110, 66, 52), False, False); h.s([(556 + 104 * math.cos(a), 800 + 104 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 24, MESS, True, False); h.f(kreis(556, 800, 94), (200, 230, 236)); h.f([(500, 760), (560, 716), (580, 726), (510, 790)], (244, 252, 252), False); griff(h, 500, 1010, -1, HE, (74, 66, 104), .85); L.append(h); return L
def s34():      # sie sehen, dass es echt ist
    L = zypr(77, .8, k=.4); 
    for x, fn, v in ((290, geri, 1), (800, poggi, -1)): e = E(1.0, mitte=(x, 1100), weg=lambda t, v=v: (0, 24 * weich(t / .6), 1, -.05 * v * weich(t / .6), 1)); fn(e, form(x, 450, .92), "gross", "ernst", 0); L.append(e)
    schein_(L, 540, 900, 700, .9, 1.02); k = E(1.05); f = form(540, 960, .95); koffer(k, f, False); L.append(k); m = E(1.04, mitte=(540, 900), weg=lambda t: (0, 150 * (1 - weich(t / .7)), 1, 0, 1)); tafel_(m, form(540, 830, .66)); L.insert(-1, m); return L
def s35():      # höflich festhalten
    L = ocker(79, 1.0, k=.6); 
    for x, fn, v in ((210, geri, 1), (870, poggi, -1)): e = E(.95, mitte=(x, 1100), weg=wipp(.014, 3, v)); fn(e, form(x, 500, .82), "offen", "lach" if v < 0 else "froh", 10 * v); L.append(e)
    m = E(1.05, mitte=(540, 780), weg=lambda t: (0, 0, 1, .03 * math.sin(t * 6), 1)); tafel_(m, form(540, 770, .92)); [griff(m, 540 + v * 190, 800, -v, HR if v < 0 else HE, ZYP if v < 0 else (74, 66, 104), .95) for v in (-1, 1)]; L.append(m); return L
def s36():
    L = terra(81, .95, k=.7); strahlen(L, 540, 560, (230, 140, 92)); e = E(1.0, mitte=(540, 700), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 40) * (1 if t % 1 < .6 else 0), 1)); telefon(e, form(540, 690, 1.3)); L.append(e); h = E(1.05, mitte=(540, 480), weg=lambda t: (0, -110 * weich((t - .5) / .4), 1, -.16 * weich((t - .5) / .4), 1)); hoerer(h, form(540, 560, 1.3)); L.append(h); p = E(1.1, mitte=(540, 960), weg=FH(.7, .3, 160)); kasten(p, 300, 930, 780, 1060, TINTE); kasten(p, 308, 938, 772, 1052, PAPIER); p.text((540, 992), "Polizei!", FB(100), (188, 56, 52)); L.append(p); return L
def s37():
    L = wein(83, .85, k=.6); b = E(.6); [kasten(b, x, -40, x + 60, 1200, (96, 56, 48)) for x in (60, 960)]; L.append(b); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 2)); richter(e, form(540, 520, 1.05)); L.append(e); t_ = E(1.05); kasten(t_, -80, 1000, 1160, 2000, (110, 66, 50)); kasten(t_, -80, 1000, 1160, 1022, (166, 106, 74)); L.append(t_); h = E(1.1, mitte=(980, 1000), weg=lambda t: (0, 0, 1, -.5 * abs(math.cos(min(t, 1.05) * 3)) , 1)); h.s([(1040, 900), (820, 900)], 30, (176, 116, 70), False, False); h.f([(760, 810), (850, 810), (850, 990), (760, 990)], (150, 94, 58), False); [kasten(h, 752, y, 858, y + 18, MESS) for y in (830, 950)]; griff(h, 1000, 900, -1, HZ, (44, 34, 48), .9); L.append(h); return L
def fahne(L, t=.5):
    for i, c in enumerate(((54, 128, 84), (236, 230, 214), (196, 56, 52))): e = E(t, mitte=(540, 0), weg=lambda q, i=i: (0, 0, 1, .012 * math.sin(q * 2 + i * .5), 1)); kasten(e, -60 + i * 400, -80, 342 + i * 400, 1500, c); [e.s([(x, -60), (x + 26, 700), (x - 10, 1400)], 26, mal(c, .84)) for x in (60 + i * 400, 220 + i * 400)]; L.append(e)
def s38():      # Hand aufs Herz vor der Fahne
    L = [grund((120, 80, 70), (60, 40, 50), 85, .3)]; fahne(L); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -10 * weich(t), 1, .012 * math.sin(t * 2), 1)); peruggia(e, form(540, 500, 1.05), "zu", "ernst", 0, farbe=(84, 92, 128)); L.append(e); h = E(1.05, mitte=(800, 1200), weg=lambda t: (0, 220 * (1 - weich((t - .2) / .4)), 1, 0, 1)); arm(h, [(230, 1330), (270, 1160), (440, 1010)], 120, (84, 92, 128)); h.f(kreis(500, 960, 74, 66), SCHWARZ); [finger(h, [(510, 920 + i * 32), (650, 890 + i * 34)], 36, HP["h"]) for i in range(4)]; h.f(kreis(500, 960, 67, 60), HP["h"]); L.append(h); return L
def s39():      # Anklagebank
    L = terra(87, .9, k=.6); b = E(.6); [menge(b, 330, 9, 90, (92, 44, 46), 3)]; L.append(b); e = E(1.0, mitte=(540, 1100), weg=wipp(.012, 3)); peruggia(e, form(540, 500, .98), "offen", "auf", 0, farbe=(84, 92, 128)); L.append(e); g = E(1.06); kasten(g, 120, 860, 960, 900, (166, 106, 74)); [kasten(g, x, 900, x + 40, 1300, (120, 72, 54)) for x in range(140, 960, 128)]; [[finger(g, [(x + i * 30, 832), (x + i * 30, 892)], 32, HP["h"]) for i in range(4)] for x in (290, 700)]; L.append(g); return L
def s40():      # nicht zurück in den Louvre
    L = kalk(89, 1.0, k=.6); e = E(.9); louvre(e, form(720, 440, .56)); L.append(e); m = E(1.0, mitte=(260, 600)); tafel_(m, form(250, 580, .72)); m.f([(400, 700), (520, 700), (520, 650), (610, 730), (520, 810), (520, 760), (400, 760)], ADR, False); L.append(m); q = E(1.1, mitte=(740, 450), weg=lambda t: (0, 0, 1 + .9 * (1 - weich((t - .5) / .2)), 0, weich((t - .5) / .08))); kreuz(q, 740, 450, 190, (214, 40, 44), 50); L.append(q); return L
def s41():      # Held
    L = adria(91, 1.1, k=.7); florenz(L, 760, .8, .4, 560); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -26 * abs(math.sin(t * 4)), 1, .02 * math.sin(t * 4), 1)); f = form(540, 430, .8); peruggia(e, f, "offen", "lach", 0, farbe=(84, 92, 128)); [(e.f(f([(v * 60 + v * 74 * math.sin(a) + v * -4, -150 + 0 * a), (v * 150, -170), (v * 130, -110)]), ZYP)) for v in (-1, 1) for a in (0,)]
    for v in (-1, 1): [e.f(f([(v * (146 - i * 22), -96 - i * 30), (v * (190 - i * 24), -140 - i * 32), (v * (150 - i * 26), -160 - i * 26)]), (92, 160, 84)) for i in range(5)]
    L.append(e); [L.append(c) for c in ()]; C = [TERR, ZYP, ADR, MESS, (150, 70, 90)]
    for j in range(2):
        m = E(1.05 + .03 * j, weg=lambda t, j=j: (0, -14 * abs(math.sin(t * 5 + j)), 1, 0, 1))
        for i, x in enumerate(range(60 + 70 * j, 1100, 160)): figur(m, x, 1330 + 90 * j, .95, C[(i + 2 * j) % 5], ((50, 36, 38), (150, 100, 60), (190, 184, 180))[i % 3], i % 3 == 1); [m.s([(x + v * 60, 990 + 90 * j), (x + v * 96, 850 + 90 * j)], 34, C[(i + 2 * j) % 5], False, False) for v in (-1, 1)]; [m.f(kreis(x + v * 98, 838 + 90 * j, 21), HP["h"]) for v in (-1, 1)]
        L.append(m)
    return L
def s42():      # Heldendenkmal bekommt Risse
    L = zypr(93, .95, k=.6); S_ = (206, 200, 190); e = E(1.0); kasten(e, 290, 850, 790, 1300, mal(S_, .7)); kasten(e, 260, 820, 820, 870, S_); e.text((540, 960), "HELD?", FB(130), (90, 74, 80)); f = form(540, 470, .92); C = dict(h=S_, s=mal(S_, .72), t=mal(S_, .4), l=mal(S_, .6), b=mal(S_, .5)); mann(e, f, 1, "offen", "ernst", 0, S_, mal(S_, .8), C); zwirbel(e, f, mal(S_, .62)); kasten(e, 260, 820, 820, 870, S_); kasten(e, 290, 870, 790, 1300, mal(S_, .78)); e.text((540, 970), "HELD?", FB(130), (90, 74, 80)); L.append(e)
    for i, P in enumerate(([(600, 262), (570, 340), (620, 410), (580, 500), (640, 580)], [(440, 640), (500, 700), (470, 770), (530, 860)], [(700, 660), (650, 720), (690, 800)])): z = E(1.02, mitte=(540, 500), weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .3 - .35 * i) / .08))); z.s(P, 15, (52, 40, 48), False, False); z.s([P[1], (P[1][0] - 60, P[1][1] + 30)], 9, (52, 40, 48), False); z.s([P[2], (P[2][0] + 50, P[2][1] + 40)], 9, (52, 40, 48), False); L.append(z)
    return L
def s43():      # Leonardo malt
    L = ocker(95, .95, k=.7); e = E(1.0, mitte=(330, 1100), weg=wipp(.01, 2)); leonardo(e, form(330, 500, .95), "offen", "froh", 13); L.append(e); m = E(1.02); H_ = (130, 80, 56); [m.s([(800 + v * 60, 300), (800 + v * 190, 1200)], 26, H_, False, False) for v in (-1, 1)]; tafel_(m, form(800, 610, .98)); kasten(m, 590, 868, 1010, 900, H_); L.append(m); h = E(1.1, mitte=(560, 900), weg=lambda t: (16 * math.sin(t * 4), 12 * math.cos(t * 5), 1, 0, 1)); h.s([(570, 830), (710, 740)], 13, (176, 116, 70), False, False); arm(h, [(330, 1250), (430, 1040), (540, 870)], 100, (126, 62, 60)); h.f(kreis(560, 836, 52), HZ["h"]); [finger(h, [(560, 806 + i * 24), (636, 776 + i * 22)], 27, HZ["h"]) for i in range(3)]; L.append(h); return L
def s44():      # mit dem Maultier über die Alpen
    L = adria(97, 1.1, y=260, k=.7); b = E(.3); [b.f([(x - 330, 900), (x, y), (x + 330, 900)], c, False) for x, y, c in ((150, 330, (104, 124, 158)), (880, 280, (112, 132, 166)), (520, 200, (128, 148, 180)))]; [b.f([(x - 72, y + d * 1.0), (x, y), (x + 72, y + d), (x + 30, y + d - 40), (x, y + d + 10), (x - 34, y + d - 36)], FELLW, False) for x, y, d in ((150, 330, 126), (880, 280, 136), (520, 200, 154))]; L.append(b); g = E(.7); g.f([(-80, 1010), (300, 960), (760, 900), (1160, 850), (1160, 2000), (-80, 2000)], (96, 140, 88)); kasten(g, 900, 560, 924, 900, (120, 76, 56)); g.f([(740, 560), (1010, 560), (1054, 612), (1010, 664), (740, 664)], PAPIER, False); g.text((882, 606), "Frankreich", FB(54), TINTE); L.append(g)
    e = E(1.0, mitte=(430, 900), weg=lambda t: (-110 + 70 * t, 14 - 9 * t - 10 * abs(math.sin(t * 5)), 1, .02 * math.sin(t * 5), 1)); f = form(400, 770, .95); maultier(e, f); tafel_(e, form(310, 650, .5, dreh=-.05)); e.s([(230, 700), (400, 690)], 12, (90, 54, 46), False, False); c = (126, 62, 60); q = form(480, 560, .56); e.f(q([(-90, 60), (90, 60), (130, 260), (60, 330), (-100, 300)]), c); e.f(q(kreis(20, -30, 88, 100)), HZ["h"]); e.f(q([(-80, -60), (-90, 60), (-60, 130), (-20, 40), (-20, -60)]), (218, 210, 200)); e.f(q([(0, 20), (100, 10), (96, 90), (60, 210), (10, 120)]), (218, 210, 200)); e.f(q([(-100, -60), (-70, -150), (40, -160), (120, -80), (20, -70)]), (96, 44, 52)); e.f(q(kreis(66, -34, 11)), SCHWARZ); arm(e, [(500, 620), (560, 660), (600, 650)], 34, c); L.append(e); return L
def s45():      # Brief an die Familie
    L = terra(99, 1.0, k=.6); b = E(.6); kasten(b, 640, 130, 980, 560, (120, 66, 56)); kasten(b, 664, 154, 956, 536, (150, 206, 214)); b.f([(664, 536), (740, 380), (830, 470), (900, 400), (956, 460), (956, 536)], ZYP, False); b.s([(810, 154), (810, 536)], 14, (120, 66, 56), False, False); L.append(b)
    e = E(1.0, mitte=(400, 1100), weg=wipp(.01, 2)); f = form(400, 520, 1.0); mann(e, f, 1, "offen", "froh", 6, (110, 80, 116), (200, 194, 190), dict(HP, b=(150, 144, 142)), "alt"); e.f(f([(-150, 40), (-170, -100), (-100, -230), (0, -256), (100, -230), (170, -100), (150, 40), (190, 260), (110, 300), (118, 20), (104, -110), (0, -160), (-104, -110), (-118, 20), (-110, 300), (-190, 260)]), ADR); L.append(e); h = E(1.06, mitte=(720, 900), weg=wipp(.03, 3)); q = form(740, 850, .62, dreh=.08); blatt(h, q, 260, 340); ft(h, q, -10, -230, "Liebe Familie", 88, TINTE, 0, FK); boegen(h, 610, 790, 260, 52, 4, TINTE, 5, 7); griff(h, 600, 960, 1, HP, (110, 80, 116), .9); L.append(h); return L
def s46():      # Geldregen
    L = zypr(101, 1.1, k=.7); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -8 * abs(math.sin(t * 5)), 1, .014 * math.sin(t * 5), 1)); peruggia(e, form(540, 640, 1.08), "offen", "lach", 0); [hand_offen(e, 540 + v * 400, 800, -v, HP, KITTEL, (-v * 60, 460), .85) for v in (-1, 1)]; L.append(e); r = np.random.default_rng(7)
    for j in range(4):
        m = E(.9 + .08 * j, mitte=(540, 500), weg=lambda t, j=j: (18 * math.sin(t * 2 + j), 260 * t * (1 + .15 * j) - 420, 1, .05 * math.sin(t * 2 + j), 1))
        for i in range(9): x, y = (r.uniform(30, 300) if i % 2 else r.uniform(780, 1050)) if j else r.uniform(30, 1050), r.uniform(-500, 900); f = form(x, y, r.uniform(.6, .9), dreh=r.uniform(-.6, .6)); (i % 2 and (m.f(f(kreis(0, 0, 50)), mal(MESS, .6)), m.f(f(kreis(-4, -4, 43)), (246, 200, 92)), m.f(f(kreis(-4, -4, 26)), mal(MESS, .9)))) or (m.f(f([(-96, -48), (96, -48), (96, 48), (-96, 48)]), (70, 116, 84), False), m.f(f([(-86, -38), (86, -38), (86, 38), (-86, 38)]), (176, 208, 160), False), ft(m, f, 0, -4, "500", 62, (54, 92, 66)))
        L.append(m)
    return L
def s47():      # leichte Strafe auf der Waage
    L = kalk(103, .95, k=.6); s = E(.9); kasten(s, 526, 330, 554, 1000, MESS2); s.f([(400, 1000), (680, 1000), (720, 1060), (360, 1060)], MESS2, False); s.f(kreis(540, 316, 34), MESS); L.append(s); a = E(1.0, mitte=(540, 330), weg=lambda t: (0, 0, 1, .20 * weich(t / .8) + .02 * math.sin(t * 5), 1)); a.s([(190, 330), (890, 330)], 24, MESS, False, False)
    for x in (210, 870): [a.s([(x, 330), (x + v * 120, 640)], 7, MESS2, False, False) for v in (-1, 1)]; a.f([(x - 140, 640), (x + 140, 640), (x + 80, 710), (x - 80, 710)], MESS)
    rahmen(a, form(870, 520, .42)); q = form(230, 560, 1.0, dreh=.5); p = a.f(q([(0, 60), (-46, 0), (-50, -100), (-20, -190), (10, -220), (44, -140), (50, -40), (30, 30)]), FELLW); a.rillen(p, -1.0, 24, 7, (176, 168, 172), 0, .7, 3); a.s(q([(8, -210), (0, -60), (0, 120)]), 9, (130, 116, 124), True, False); L.append(a); return L
def s48():      # sieben Striche
    L = [grund((112, 112, 134), (54, 52, 76), 105, .5)]; b = E(.4); [b.s([(-40, y), (1120, y)], 6, (72, 70, 96), False, False) for y in range(120, 1200, 130)]; [b.s([(x + (65 if (y // 130) % 2 else 0), y), (x + (65 if (y // 130) % 2 else 0), y + 130)], 6, (72, 70, 96), False, False) for y in range(120, 1200, 130) for x in range(0, 1100, 200)]; L.append(b); b2 = E(.5)
    for i in range(7): z = E(.6, mitte=(540, 230), weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .3 - i * .24) / .06))); x = 610 + (i if i < 4 else i - 3 + 3.4) * 56; (z.s([(590, 300), (812, 180)], 17, FELLW, False) if i == 4 else z.s([(x if i < 4 else x - 0, 170), (x - 8, 310)], 17, FELLW, False)); L.append(z)
    e = E(1.0, mitte=(400, 1100), weg=wipp(.01, 1.8)); peruggia(e, form(368, 590, 1.0), "offen", "ernst", 8, farbe=(150, 140, 130), tuch=False); L.append(e); g = E(1.1); gitter(g); L.append(g); return L
def s49():      # Nachtzug nach Paris
    L = rosa_(107); b = E(.3); eiffel(b, 180, 640, .7, (164, 104, 124)); b.f([(-80, 660), (300, 560), (640, 650), (1160, 540), (1160, 2000), (-80, 2000)], (138, 92, 110)); L.append(b); g = E(.7); kasten(g, -80, 1010, 1160, 1032, (70, 56, 74)); [kasten(g, x, 1032, x + 60, 1056, (110, 72, 64)) for x in range(-60, 1160, 120)]; L.append(g)
    e = E(1.0, mitte=(540, 700), weg=lambda t: (90 - 60 * t, 5 * math.sin(t * 16), 1, 0, 1)); c = (52, 96, 74); kasten(e, -400, 420, 1500, 930, c); kasten(e, -400, 392, 1500, 430, (44, 40, 56)); kasten(e, -400, 860, 1500, 930, mal(c, .6)); kasten(e, -400, 820, 1500, 834, MESS)
    for i, x in enumerate((-60, 380, 820)): kasten(e, x - 14, 476, x + 334, 804, MESS2); kasten(e, x, 490, x + 320, 790, (255, 222, 140))
    rahmen(e, form(540, 642, .46)); e.f([(380, 490), (440, 490), (410, 700), (380, 720)], (188, 56, 52)); e.f([(700, 490), (640, 490), (670, 700), (700, 720)], (188, 56, 52)); polizist(e, form(100, 660, .42), "offen", "ernst", 10, koerper=False); polizist(e, form(980, 660, .42), "offen", "ernst", -10, koerper=False); [(e.f(kreis(x, 958, 62), (44, 40, 56)), e.f(kreis(x, 958, 40), BLECH), e.f(kreis(x, 958, 14), (44, 40, 56))) for x in (60, 220, 800, 960)]; L.append(e); return L
def s50():      # Titelseiten
    L = terra(109, 1.0, k=.7)
    for i, (x, y, d, s) in enumerate(((270, 420, -.14, .56), (820, 440, .13, .56), (540, 660, .0, .78))):
        e = E(.95 + .05 * i, mitte=(x, y), weg=lambda t, i=i: (0, 0, .2 + .8 * weich((t - .3 * i) / .3), 1.5 * (1 - weich((t - .3 * i) / .3)), weich((t - .3 * i) / .08))); f = form(x, y, s, dreh=d); e.f(f([(-370, -450), (380, -450), (380, 472), (-370, 472)]), (60, 34, 46), False); e.f(f([(-376, -460), (370, -460), (370, 460), (-376, 460)]), (240, 230, 206), False); ft(e, f, 0, -350, "MONA LISA", 120, TINTE); ft(e, f, 0, -240, "WIEDER DA!", 100, (188, 56, 52)); q = form(*f([(0, 130)])[0], s * .84, dreh=d); rahmen(e, q, w=40); [e.s(f([(v * 290 - 50, yy), (v * 290 + 50, yy)]), 9 * s, (150, 134, 130), False, False) for v in (-1, 1) for yy in range(-130, 420, 46)]; L.append(e)
    return L
def s51():      # ein einzelner Kunstfreund
    L = []; wand(L, .95, 111); L.append(licht(720, 440, 500, (255, 224, 150), .4)); b = E(.7); [mal_(b, 150, 400, 90, 120, 1)]; rahmen(b, form(720, 440, .8)); L.append(b); e = E(1.0, mitte=(380, 1180), weg=lambda t: (0, 0, 1, .02 * math.sin(t * 2), 1)); figur(e, 380, 1180, 1.05, (74, 66, 104), (176, 170, 168), True); e.s([(480, 860), (530, 1000), (530, 1180)], 14, (110, 66, 52), False, False); L.append(e); return L
def s52():      # Weltstar
    L = nachtb(113, 1.05, y=500, k=.6); strahlen(L, 540, 560, (96, 90, 164), .2); [strahler(L, x, 1100, 260, .5) for x in (160, 920)]; s = E(.9, mitte=(540, 560), weg=lambda t: (0, 0, .5 + .5 * weich(t / .4), .06 * math.sin(t * 2), 1)); s.f([(540 + (510 if i % 2 == 0 else 270) * math.sin(i * .6283), 590 - (510 if i % 2 == 0 else 270) * math.cos(i * .6283)) for i in range(10)], mal(MESS, .6), False); s.f([(540 + (480 if i % 2 == 0 else 254) * math.sin(i * .6283), 590 - (480 if i % 2 == 0 else 254) * math.cos(i * .6283)) for i in range(10)], (250, 204, 96), False); L.append(s); e = E(1.0, mitte=(540, 600), weg=lambda t: (0, 0, 1 + .02 * math.sin(t * 5), 0, 1)); rahmen(e, form(540, 600, .84)); L.append(e)
    for i, (x, y) in enumerate(((150, 260), (930, 230), (180, 900), (910, 880))): b = E(1.1, True, mitte=(x, y), weg=lambda t, i=i: (0, 0, 1, 0, max(0, 1 - ((t * 1.3 + i * .27) % 1) / .3))); b.schein(x, y, 330, (255, 252, 236), 1.0); L.append(b)
    return L
def handy(e, f, h=430): e.f(f([(-240, -h), (240, -h), (262, -h + 24), (262, h - 24), (240, h), (-240, h), (-262, h - 24), (-262, -h + 24)]), TINTE, False); e.f(f([(-236, -h + 30), (236, -h + 30), (236, h - 30), (-236, h - 30)]), (244, 236, 218), False)
def s53():      # Speichern
    L = adria(115, 1.0, k=.7); e = E(1.0, mitte=(540, 900), weg=wipp(.012, 2)); f = form(500, 580, 1.05); handy(e, f); rahmen(e, form(500, 480, .82)); e.text((500, 880), "Louvre-Tipp", FB(72), TINTE); L.append(e); m = E(1.08, mitte=(760, 330), weg=lambda t: (0, -260 * (1 - weich((t - .4) / .3)), 1 + .12 * math.sin(t * 6) * weich(t - .7), 0, weich((t - .4) / .1))); m.f([(790, 180), (940, 180), (940, 460), (865, 390), (790, 460)], (60, 26, 34), False); m.f([(780, 170), (930, 170), (930, 450), (855, 380), (780, 450)], (214, 60, 48), False); L.append(m); return L
def s54():      # erzählen
    L = []; wand(L, 1.0, 117); b = E(.7); rahmen(b, form(540, 330, .62)); L.append(b)
    for x, c, hr, v, art, m in ((250, ADR, (90, 56, 44), 1, "frau", "auf"), (830, TERR, (40, 30, 34), -1, "kurz", "froh")): e = E(1.0, mitte=(x, 1100), weg=lambda t, v=v: (0, 8 * math.sin(t * 5 + v), 1, .014 * math.sin(t * 4 + v), 1)); mann(e, form(x, 720, .86), 1, "offen", m, 14 * v, c, hr, HP if v < 0 else HE, art); L.append(e)
    return L
def s55():      # Gedränge mit Handys
    L = []; wand(L, 1.05, 119); L.append(licht(540, 500, 640, (255, 224, 150), .5)); b = E(.7); rahmen(b, form(540, 560, .72)); L.append(b); C = [TERR, ZYP, ADR, MESS, (150, 70, 90), PFL, (70, 104, 150)]; H3 = [(50, 36, 38), (170, 116, 64), (120, 70, 50), (196, 190, 186), (30, 24, 30)]
    for j, (y, s, n) in enumerate(((1180, .62, 9), (1290, .8, 7), (1430, 1.0, 6))):
        e = E(.95 + .07 * j, weg=lambda t, j=j: (6 * math.sin(t * 2 + j), -8 * abs(math.sin(t * 3 + j)), 1, 0, 1))
        for i, x in enumerate(np.linspace(20 + 30 * (j % 2), 1060 - 30 * (j % 2), n)):
            c = C[(i * 3 + j) % 7]; figur(e, x, y, s, c, H3[(i * 2 + j) % 5])
            if (i + j) % 2 == 0: f = form(x, y, s); e.s(f([(84, -360), (124, -470), (110, -580)]), 40 * s, c, True, False); e.f(f(kreis(110, -590, 26)), HE["h"]); e.f(f([(62, -720), (160, -720), (160, -590), (62, -590)]), TINTE, False); e.f(f([(70, -712), (152, -712), (152, -598), (70, -598)]), (190, 226, 240), False); e.f(f([(94, -700), (128, -700), (128, -612), (94, -612)]), MESS, False); e.f(f([(100, -692), (122, -692), (122, -620), (100, -620)]), (48, 38, 42), False)
        L.append(e)
    return L


PLAN = [("s01", None, "", "hart"), ("s02", "an ihrem Schutzglas", "", "hart"), ("s03", "Er heißt Vincenzo", "", "schlag"), ("s04", "kommt aus Italien", "", "hart"), ("s05", "arbeitet in Paris", "", "hart"), ("s06", "Im Louvre hat", "staub", "tinte"), ("s07", "Er weiß also", "", "hart"), ("s08", "und wann niemand", "staub", "hart"),
        ("s09", "An einem Montag", "", "tinte"), ("s10", "geht er morgens", "staub", "hart"), ("s11", "So einen tragen", "", "hart"), ("s12", "Der Saal ist leer", "staub", "blende"), ("s13", "trägt sie in", "", "hart"), ("s14", "löst den Rahmen", "staub", "hart"), ("s15", "Dann kommt der", "", "schlag"), ("s16", "in dem alles", "", "hart"), ("s17", "Die Tür nach", "", "schlag"), ("s18", "Ausgerechnet da", "", "hart"), ("s19", "Er hält Peruggia", "", "hart"), ("s20", "und schließt ihm", "gold", "hart"),
        ("s21", "Die Polizei ist", "", "tinte"), ("s22", "Ein Beamter erklärt", "", "hart"), ("s23", "wird nur zwei", "", "hart"), ("s24", "Es dauert mehr", "staub", "hart"), ("s25", "So lange liegt", "gold", "hart"), ("s26", "in einer kleinen", "", "hart"),
        ("s27", "Im Herbst", "", "tinte"), ("s28", "wird er unvorsichtig", "", "hart"), ("s29", "Er schreibt an", "", "hart"), ("s30", "und bietet ihm", "", "hart"), ("s31", "Als Namen gibt", "", "hart"), ("s32", "Der Händler hält", "", "hart"), ("s33", "den Direktor eines", "", "hart"), ("s34", "Die beiden sehen", "gold", "hart"), ("s35", "Sie bitten darum", "", "hart"), ("s36", "und rufen die", "", "schlag"),
        ("s37", "Vor Gericht", "", "tinte"), ("s38", "er habe es", "", "hart"), ("s39", "Ich bin Italiener", "", "hart"), ("s40", "dass das Bild in", "", "hart"), ("s41", "In Italien feiern", "gold", "hart"), ("s42", "Nur stimmt die", "staub", "schlag"), ("s43", "Leonardo da Vinci hatte", "", "hart"), ("s44", "selbst nach Frankreich", "", "hart"), ("s45", "Und an seine", "", "hart"), ("s46", "dass er bald", "", "hart"),
        ("s47", "Er bekommt nur", "", "hart"), ("s48", "und sitzt etwa", "staub", "hart"), ("s49", "Die Mona Lisa kehrt", "", "blende"), ("s50", "und ist jetzt", "", "hart"), ("s51", "Vorher kannten", "staub", "hart"), ("s52", "Erst der Diebstahl", "gold", "schlag"), ("s53", "Speicher dir", "", "hart"), ("s54", "Dann kannst du", "", "hart"), ("s55", "warum dort so", "gold", "hart")]
ZITATE = [("Diese Ermittlung", "dauern", "Ein Polizeibeamter", "nach dem Raub 1911"), ("Ich bin Italiener", "zurückkommt", "Vincenzo Peruggia", "vor Gericht in Florenz")]
TITEL = ("s06", [("DER MONA-LISA-RAUB", 170, "GARABD.TTF", 72, 4, False), ("TEIL 2", 262, "GARABD.TTF", 60, 9, False)]); SCHLUSS = [("Der Dieb machte sie", 170, "GARAIT.TTF", 84, 0, False), ("ZUM WELTSTAR", 268, "GARABD.TTF", 64, 6, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"neunzehnhundertdreizehn": "1913"}; STICH = (1.01, 1.0, .98)
