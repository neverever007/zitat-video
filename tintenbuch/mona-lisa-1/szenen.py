"""Mona Lisa 1, ein Kriminalfall: Pflaumenblau, Absinthgrün und Messing. Eigene Figuren: Wärter, Louis Béroud, Museumsdirektor, Apollinaire, Picasso, Kafka, Polizisten, unbekannter Dieb; Goldrahmen, vier Haken, Louvre, Notre-Dame, Balgenkamera, Daumenabdruck. Das Gemälde ist nur angedeutet."""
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


# ── Einstellungen ──
def s01():
    L = []; wand(L, 1.1); L.append(licht(540, 560, 700, (255, 220, 150), .4)); e = E(1.0, mitte=(540, 560), weg=lambda t: (16 * math.sin(t * 7) * weich(t * 2), -10 * abs(math.sin(t * 7)), 1, .022 * math.sin(t * 7), 1)); rahmen(e, form(540, 560, 1.36)); [handschuh(e, 540 + v * 330, 640, -v, 1.25) for v in (-1, 1)]; L.append(e); return L
def s02():      # schlafender Wärter
    L = []; wand(L, .8, 11); b = E(.7); leerstelle(b, 900, 330, 130, 180, .7); L.append(b); e = E(1.0, mitte=(400, 1000), weg=lambda t: (0, 8 * math.sin(t * 1.8), 1, .035 * math.sin(t * 1.8) - .05, 1)); waerter(e, form(420, 660, 1.0), "zu"); L.append(e)
    for i in range(3): z = E(1.1, mitte=(640, 420), weg=lambda t, i=i: (60 * ((t * .5 + i / 3) % 1), -230 * ((t * .5 + i / 3) % 1), .6 + .7 * ((t * .5 + i / 3) % 1), .1, min(1, 3 * (1 - (t * .5 + i / 3) % 1)))); z.text((640, 520), "Z", FB(130), FELLW); L.append(z)
    return L
def s03():      # Bild löst sich auf
    L = []; wand(L, 1.0, 13); b = E(.9); leerstelle(b, 540, 520, 232, 314); L.append(b); e = E(1.0, mitte=(540, 520), weg=lambda t: (0, 0, 1 + .1 * weich((t - 1.5) / 1.4), .0, 1 - weich((t - 1.5) / 1.4))); rahmen(e, form(540, 520, 1.05)); L.append(e); s = E(1.02); kasten(s, 300, 910, 780, 1040, TINTE); kasten(s, 308, 918, 772, 1032, MESS); s.text((540, 974), "August 1911", FB(80), TINTE); L.append(s); return L
def s04():
    L = messing(15, 1.0, y=420, k=.7); daecher(L, 820, (150, 104, 110)); b = E(.6); kasten(b, -80, 1010, 1160, 2000, (124, 96, 92)); L.append(b); e = E(1.0); louvre(e, form(540, 770, .84)); L.append(e); m = E(1.1, weg=lambda t: (40 * t, -6 * abs(math.sin(t * 5)), 1, 0, 1)); [figur(m, x, y, .3, c, hut_=u) for x, y, c, u in ((200, 1100, PFL, True), (330, 1120, WEIN_, False), (760, 1106, (60, 90, 110), True))]; L.append(m); return L
def s05():
    L = pflaume(17, 1.15); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 2)); direktor(e, form(470, 640, 1.08)); L.append(e); h = E(1.08, mitte=(860, 1000), weg=lambda t: (0, 0, 1, .07 * math.sin(t * 6), 1)); zeige(h, 850, 860, 1, HZ, (62, 50, 72)); L.append(h); return L
def s06():      # Ketten und Vorhängeschloss
    L = nachtb(19, 1.1, y=520, k=.6); e = E(.95); rahmen(e, form(540, 520, 1.25)); L.append(e); k = E(1.0)
    for a, b in (((120, 130), (960, 960)), ((960, 130), (120, 960))): [k.s([(a[0] + (b[0] - a[0]) * u + 34 * math.cos(q) * (1 if i % 2 else .45), a[1] + (b[1] - a[1]) * u + 34 * math.sin(q) * (1 if i % 2 else .45)) for q in np.linspace(0, 6.4, 14)], 15, (176, 184, 198) if i % 2 else (120, 128, 146), True, False) for i, u in enumerate(np.linspace(0, 1, 19))]
    L.append(k); v = E(1.05, mitte=(540, 480), weg=lambda t: (0, -300 * (1 - weich(t / .3)), 1, .07 * math.sin(t * 5) * math.exp(-t), 1)); v.s([(470, 540), (470, 450), (540, 390), (610, 450), (610, 540)], 38, (186, 194, 206), True, False); p = v.f([(410, 530), (670, 530), (680, 760), (540, 790), (400, 760)], MESS, False); v.in_(p, [(590, 500), (600, 820), (800, 820), (800, 500)], MESS2, False); v.f(kreis(540, 630, 32), TINTE); v.f([(524, 640), (556, 640), (568, 710), (512, 710)], TINTE, False); L.append(v); return L
def s07():
    L = puder(21, 1.0, y=360, k=.7); daecher(L, 740, (140, 92, 116), .3, 5); e = E(1.0); notredame(e, form(540, 460, 1.0)); L.append(e); return L
def s08():      # Dieb rennt mit einem Turm davon
    L = puder(23, .95, y=360, k=.7); e = E(.6); notredame(e, form(730, 520, .8), (1,)); L.append(e); d = E(1.0, mitte=(360, 700), weg=lambda t: (110 - 95 * t, -26 * abs(math.sin(t * 8)), 1, .05 * math.sin(t * 8), 1)); g = form(300, 330, .95, dreh=-.22); R_ = form(130, 520, .95, dreh=-.3); notredame(d, form(480, 470, .95, dreh=-.4), (-1,), False)
    f = form(400, 460, 1.0, True); d.f(f([(-66, -30), (66, -30), (92, 190), (-76, 190)]), RISS, False); d.f(f(kreis(16, -92, 50, 56)), RISS); d.f(f([(-44, -112), (16, -160), (76, -124), (112, -104), (60, -100), (-40, -96)]), RISS); d.s(f([(-20, 170), (90, 240), (40, 350)]), 50, RISS, True, False); d.s(f([(10, 170), (-60, 260), (-170, 250)]), 50, RISS, True, False); d.s(f([(-30, 20), (60, 70), (140, -40)]), 42, RISS, True, False); d.s(f([(40, 0), (120, 40), (170, -60)]), 42, RISS, True, False); L.append(d); return L
def staffelei(e, x, y, s=1.0): f = form(x, y, s); H_ = (150, 96, 60); [e.s(f([(0, -330), (v * 190, 420)]), 24 * s, H_, False, False) for v in (-1, 1)]; e.s(f([(-190, 210), (190, 210)]), 28 * s, H_, False, False); e.f(f([(-190, -220), (190, -220), (190, 196), (-190, 196)]), (120, 80, 60), False); e.f(f([(-180, -212), (180, -212), (180, 188), (-180, 188)]), (244, 236, 218), False)
def s09():
    L = messing(25, 1.05, x=250, y=300, k=.8); s = E(.3); s.f(kreis(230, 330, 110, n=36), (255, 238, 180)); L.append(s); daecher(L, 860, (170, 116, 108), .3, 8); e = E(1.0, mitte=(540, 1100), weg=lambda t: (-50 + 26 * t, -14 * abs(math.sin(t * 4.5)), 1, .01 * math.sin(t * 4.5), 1)); [e.s([(700 + i * 34, 1100), (880 + i * 40, 300 + i * 26)], 22, (128, 80, 54), False, False) for i in range(3)]; beroud(e, form(520, 660, 1.06), "offen", "ernst", 10); griff(e, 800, 930, -1, HE, (190, 124, 66), .95); L.append(e); return L
def s10():      # Saal mit Staffelei
    L = []; wand(L, 1.0, 27); b = E(.7); [mal_(b, x, y, w, h, i) for i, (x, y, w, h) in enumerate(((150, 300, 90, 120), (150, 640, 100, 90), (930, 300, 90, 120), (930, 640, 100, 90)))]; rahmen(b, form(540, 420, .82)); L.append(b); L.append(licht(540, 420, 420, (255, 226, 150), .5)); e = E(1.0); staffelei(e, 330, 960, .7); L.append(e); h = E(1.1, mitte=(600, 1000), weg=lambda t: (22 * math.sin(t * 4), 14 * math.cos(t * 5), 1, 0, 1)); h.s([(420, 900), (640, 1000)], 14, (190, 130, 70), False, False); h.f([(396, 886), (430, 892), (424, 912)], (60, 90, 150), False); arm(h, [(1140, 1360), (900, 1160), (690, 1030)], 120, (190, 124, 66)); h.f(kreis(660, 1012, 60, 56), HE["h"]); [finger(h, [(660, 980 + i * 26), (580, 966 + i * 24)], 30, HE["h"]) for i in range(3)]; L.append(h); return L
def s11():
    L = []; wand(L, 1.1, 29, False); b = E(1.0, mitte=(540, 580)); leerstelle(b, 540, 580, 370, 420, 1.7); L.append(b)
    for i in range(4): z = E(1.05, mitte=(540, 580), weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .9 - i * .3) / .15))); z.text((540 + (i % 2 * 2 - 1) * 203 + 105, 580 + (i // 2 * 2 - 1) * 210 - 30), str(i + 1), FB(110), FELLW); L.append(z)
    return L
def s12():
    L = absinth(31, 1.0); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, -20 * weich(math.sin(t * 2.4)), 1, 0, 1)); waerter(e, form(540, 620, 1.12), "offen", "ernst", 0); [hand_offen(e, 540 + v * 385, 850, -v, HR, UNI, (-v * 90, 430), .95) for v in (-1, 1)]; L.append(e); return L
def s13():      # Gedankenblase
    L = absinth(33, .9); e = E(1.0, mitte=(300, 1100), weg=wipp(.01, 2)); waerter(e, form(270, 890, .74), "offen", "ernst", 14); L.append(e); b = E(1.05, mitte=(640, 440), weg=lambda t: (0, 8 * math.sin(t * 2), 1, 0, 1)); [b.f(kreis(x, y, r), FELLW) for x, y, r in ((400, 760, 20), (440, 700, 32))]; b.f([(360, 460), (330, 330), (450, 220), (600, 180), (780, 190), (930, 270), (970, 420), (920, 570), (760, 650), (560, 650), (420, 590)], FELLW); rahmen(b, form(770, 410, .56)); kamera(b, form(510, 400, .55)); L.append(b); return L
def s14():      # Fotoatelier, Bilder in der Warteschlange
    L = pflaume(35, 1.1, y=500, k=.7); b = E(.6); kasten(b, -80, 980, 1160, 2000, (86, 56, 66)); L.append(b)
    for i in range(3): p = E(.9 + .03 * i, mitte=(850, 900), weg=lambda t, i=i: (-40 * t, -14 * abs(math.sin(t * 5 + i)), 1, .03 * math.sin(t * 5 + i), 1)); mal_(p, (560, 780, 1000)[i], 760, 78, 120, i + 1); [p.s([((560, 780, 1000)[i] + v * 40, 895), ((560, 780, 1000)[i] + v * 46, 980)], 13, TINTE, False, False) for v in (-1, 1)]; L.append(p)
    e = E(1.0); kamera(e, form(250, 560, 1.05)); e.f([(80, 520), (90, 380), (250, 350), (420, 380), (430, 420), (250, 400), (110, 430)], (40, 32, 48)); L.append(e); f = E(1.2, True, mitte=(420, 300), weg=lambda t: (0, 0, 1, 0, max(0, 1 - ((t + .7) % 1.1) / .35))); f.schein(400, 320, 900, (255, 250, 230), 1.0); L.append(f); return L
def s15():
    L = messing(37, .95); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 9 * abs(math.sin(t * 7)), 1, .02 * math.sin(t * 3.5), 1)); beroud(e, form(540, 600, 1.2), "offen", "lach", 8); L.append(e); return L
def paar(e, x, y, s): pass
def s16():      # Liebespaar im Herz
    L = wein(39, 1.05, y=380, k=.7); h = E(.8, mitte=(540, 430), weg=lambda t: (0, 0, 1 + .035 * math.sin(t * 6), 0, 1)); h.f([(540, 740), (250, 470), (230, 260), (380, 150), (540, 260), (700, 150), (850, 260), (830, 470)], (244, 176, 160)); L.append(h); e = E(1.0, mitte=(540, 650), weg=wipp(.012, 2))
    for v in (-1, 1): f = form(540 + v * 92, 390, .72, v > 0); e.f(f([(-60, -90), (0, -120), (56, -96), (72, -40), (92, 6), (74, 22), (78, 60), (40, 92), (20, 130), (110, 220), (130, 380), (-190, 380), (-150, 200), (-50, 130), (-74, 40)]), RISS)
    f = form(448, 390, .72); zyl = [(-74, -92), (-66, -260), (60, -270), (62, -100)]; e.f(f(zyl), RISS, False); e.s(f([(-120, -88), (0, -106), (100, -100)]), 22, RISS, True, False); g = form(632, 390, .72, True); e.f(g(kreis(-50, -110, 60)), RISS); e.f(g([(-190, -120), (0, -190), (130, -120), (0, -100)]), RISS); e.f(g(kreis(-60, -170, 34)), WEIN_); L.append(e); return L
def dame(e, f, hut_=True):
    mann(e, f, 1, "offen", "froh", -10, (150, 70, 110), (110, 62, 44), HE, "frau")
    if hut_: e.f(f([(-260, -150), (-120, -230), (0, -250), (140, -230), (270, -150), (130, -110), (0, -100), (-130, -110)]), PFL); e.f(f([(-110, -170), (-90, -270), (0, -300), (100, -270), (110, -170)]), mal(PFL, 1.3)); [e.f(f(kreis(x, -200 + 12 * math.sin(x), 34)), c) for x, c in ((-70, WEIN_), (0, (240, 200, 120)), (70, WEIN_))]
def s17():
    L = pflaume(41, 1.1, y=380, k=.75); d = E(.95, mitte=(760, 900), weg=wipp(.02, 2.5)); dame(d, form(770, 420, .78)); L.append(d); e = E(1.0); kamera(e, form(260, 430, 1.0)); L.append(e); f = E(1.2, True, mitte=(420, 300), weg=lambda t: (0, 0, 1, 0, max(0, 1 - ((t + .5) % 1.3) / .4))); f.schein(400, 260, 900, (255, 250, 230), 1.0); L.append(f); return L
def s18():      # zwölf Uhr
    L = messing(43, 1.1, y=520, k=.7); strahlen(L, 540, 540, (248, 210, 130)); e = E(1.0); e.f(kreis(540, 540, 380, n=60), TINTE); e.f(kreis(540, 540, 360, n=60), MESS2); e.f(kreis(540, 540, 330, n=60), PAPIER); [e.text((540 + 270 * math.sin(i * math.pi / 6), 540 - 270 * math.cos(i * math.pi / 6)), t_, FB(74), TINTE) for i, t_ in enumerate("XII I II III IIII V VI VII VIII IX X XI".split())]; L.append(e)
    for r, w, a0, a1 in ((170, 30, -1.05, 0), (250, 20, -12.57, 0)): z = E(1.05, mitte=(540, 540), weg=lambda t, a0=a0: (0, 0, 1, a0 * (1 - weich(t / 2.2)), 1)); z.f([(540 - w * .5, 570), (540 - w * .7, 540 - r * .6), (540, 540 - r), (540 + w * .7, 540 - r * .6), (540 + w * .5, 570)], TINTE, False); z.f(kreis(540, 540, 28), WEIN_); L.append(z)
    return L
def s19():
    L = absinth(45, .85); b = E(.7); tuerf(b, 420, 160, 900, 1180, (120, 74, 58)); kasten(b, 470, 250, 850, 400, TINTE); kasten(b, 478, 258, 842, 392, PAPIER); b.text((660, 322), "Fotograf", FB(88), TINTE); L.append(b); e = E(1.0, mitte=(330, 1100), weg=lambda t: (0, 0, 1, .012 * math.sin(t * 12), 1)); waerter(e, form(270, 720, .84), "gross", "ernst", 14); L.append(e); h = E(1.1, mitte=(560, 900), weg=lambda t: (-22 * abs(math.sin(t * 9)), 0, 1, -.03 * abs(math.sin(t * 9)), 1)); arm(h, [(330, 1420), (480, 1150), (590, 930)], 110, UNI); h.f(kreis(610, 860, 72, 78), SCHWARZ); h.f(kreis(610, 860, 65, 71), HR["h"]); [finger(h, [(580 + i * 30, 800), (590 + i * 30, 856)], 31, HR["h"]) for i in range(4)]; L.append(h); return L
def s20():
    L = pflaume(47, 1.1); 
    for v, x, c, hr in ((-1, 300, (146, 96, 70), (60, 40, 36)), (1, 780, (70, 104, 120), (176, 120, 66))): e = E(1.0 + .02 * v, mitte=(x, 1100), weg=lambda t, v=v: (12 * math.sin(t * 6 + v), 0, 1, .02 * math.sin(t * 6 + v), 1)); f = form(x, 560, .88); mann(e, f, 1, "offen", "ernst", 0, c, hr, HR); schnauz(e, f, mal(hr, 1.2), 80, 1.3); e.f(f([(-170, 520), (170, 520), (200, 1200), (-200, 1200)]), (214, 206, 196), False); L.append(e)
    h = E(1.1, mitte=(540, 900), weg=lambda t: (0, -12 * abs(math.sin(t * 3)), 1, 0, 1)); [hand_offen(h, x, 930, v, HR, c, (0, 420), .85) for x, v, c in ((130, 1, (146, 96, 70)), (450, -1, (146, 96, 70)), (640, 1, (70, 104, 120)), (950, -1, (70, 104, 120)))]; L.append(h); return L
def s21():      # Tag und Nacht drehen sich über dem Louvre
    L = [grund((52, 62, 110), (30, 26, 60), 49, .3)]; d = E(.3, mitte=(540, 640), weg=lambda t: (0, 0, 1, -.6 + 2.0 * t, 1)); d.f([(540 + 1300 * math.cos(a), 640 + 1300 * math.sin(a)) for a in np.linspace(0, math.pi, 20)], (240, 196, 112), False); d.f(kreis(540, 1040, 120, n=36), (255, 240, 180)); [d.s([(540 + 150 * math.cos(a), 1040 + 150 * math.sin(a)), (540 + 200 * math.cos(a), 1040 + 200 * math.sin(a))], 16, (255, 240, 180)) for a in np.arange(10) * .628]; d.f(kreis(540, 240, 110, n=36), (240, 238, 220)); d.f(kreis(590, 220, 96, n=36), (52, 62, 110)); [stern(d, x, y, 30) for x, y in ((250, 330), (330, 130), (800, 160), (850, 400), (700, 60), (160, 520))]; L.append(d)
    b = E(.6); kasten(b, -80, 1000, 1160, 2000, (70, 56, 84)); L.append(b); e = E(1.0); louvre(e, form(540, 800, .82)); L.append(e); return L
def s22():
    L = nachtb(51, 1.2, y=560, k=.6); g = E(.8); [g.s([(x, -40), (x, 1300)], 24, (30, 26, 40), False, False) for x in range(60, 1080, 96)]; [g.s([(-40, y), (1120, y)], 28, (30, 26, 40), False, False) for y in (150, 1080)]; [g.f([(x - 22, 160), (x, 90), (x + 22, 160)], MESS, False) for x in range(60, 1080, 96)]; L.append(g); e = E(1.0, mitte=(540, 250), weg=lambda t: (0, 0, 1, .16 * math.cos(t * 3) * math.exp(-t * .5), 1)); [e.s([(540, 250), (540 + v * 260, 420)], 10, (200, 190, 170), False, False) for v in (-1, 1)]; e.f(kreis(540, 250, 18), MESS); kasten(e, 196, 412, 884, 838, TINTE); kasten(e, 208, 424, 872, 826, PAPIER); e.s([(230, 446), (850, 446), (850, 804), (230, 804), (230, 446)], 7, WEIN_, False, False); e.text((540, 548), "Montags", FB(130), TINTE); e.text((540, 700), "geschlossen", FB(120), WEIN_); L.append(e); return L
def stiege(L, c=(108, 84, 112), tiefe=.6): b = E(tiefe); [(b.f([(-80 + i * 150, 560 + i * 90), (1160, 560 + i * 90), (1160, 2000), (-80 + i * 150, 2000)], mal(c, 1 - .07 * i), False), kasten(b, -80 + i * 150, 560 + i * 90, 1160, 572 + i * 90, mal(c, 1.4))) for i in range(8)]; L.append(b)
def s23():      # Der Dieb auf der Treppe
    L = nachtb(53, 1.1, x=250, y=300, k=.7, c=(200, 220, 255)); w = E(.4); kasten(w, 110, 120, 390, 500, (170, 200, 220)); w.s([(250, 120), (250, 500)], 14, TINTE, False, False); w.s([(110, 310), (390, 310)], 14, TINTE, False, False); L.append(w); b = E(.6); [(kasten(b, -80 + i * 170, 620 + i * 76, 1160, 2000, mal((112, 88, 120), 1 - .08 * i)), kasten(b, -80 + i * 170, 620 + i * 76, 1160, 634 + i * 76, (176, 146, 170))) for i in range(7)]; L.append(b)
    d = E(1.0, mitte=(520, 900), weg=lambda t: (-90 + 75 * t, -40 + 34 * t - 16 * abs(math.sin(t * 6)), 1, .02 * math.sin(t * 6), 1)); f = form(500, 560, 1.0)
    for w_, c in ((14, (232, 196, 120)), (0, RISS)):
        d.s(f([(-30, 160), (-70, 290), (-110, 390)]), 62 + w_, c, True, False); d.s(f([(30, 160), (90, 270), (80, 380)]), 62 + w_, c, True, False); d.s(f([(-116, 388), (-60, 392)]), 34 + w_, c, True, False); d.s(f([(76, 380), (134, 384)]), 34 + w_, c, True, False); k = w_ * .5; d.f(f([(-80 - k, -110 - k), (70 + k, -110 - k), (110 + k, 190 + k), (-110 - k, 190 + k)]), c, False); d.f(f(kreis(10, -180, 62 + k, 70 + k)), c); d.f(f([(-70 - k, -200), (-30, -262 - k), (50, -262 - k), (90 + k, -206), (130 + k, -188), (60, -180), (-60, -184)]), c)
    rahmen(d, form(596, 560, .42, dreh=.12)); d.s(f([(-30, -70), (20, 40), (130, 50)]), 50, RISS, True, False); d.f(f(kreis(140, 48, 28)), HR["h"]); ft(d, f, 12, -176, "?", 90, (232, 196, 120)); L.append(d); return L
def s24():      # Portal mit Schild, Tage werden abgestrichen
    L = absinth(55, .85); b = E(.7); [tuerf(b, x, 130, x + 330, 1180, (70, 92, 104)) for x in (200, 550)]; L.append(b); e = E(1.0, mitte=(540, 300), weg=wipp(.02, 2.4)); e.s([(420, 560), (540, 470), (660, 560)], 10, (220, 200, 160)); kasten(e, 190, 556, 890, 880, TINTE); kasten(e, 200, 566, 880, 870, PAPIER); e.text((540, 640), "GESCHLOSSEN", FB(92), WEIN_); L.append(e)
    for i in range(7): z = E(1.02, mitte=(540, 300), weg=lambda t, i=i: (0, 0, 1, .02 * math.sin(t * 2.4), weich((t - .3 - i * .22) / .08))); x = 290 + i * 80; z.s([(x + 10, 730), (x - 6, 820)] if i != 4 else [(x - 330, 800), (x + 10, 750)], 17, TINTE, False, True); L.append(z)
    return L
def s25():      # Taschenlampen
    L = nachtb(57, .8, y=500, k=.35); daecher(L, 640, (50, 52, 92), .3, 11)
    for i, (x, a) in enumerate(((250, -.3), (820, .3))): s = E(.9, True, mitte=(x, 900), weg=lambda t, i=i, a=a: (0, 0, 1, a + .4 * math.sin(t * 2 + i * 2), 1)); s.strahl([(x - 14, 900), (x + 14, 900), (x + 250, -260), (x - 250, -260)], (255, 240, 180), 1.0, 14); L.append(s)
    for x, v in ((250, 1), (820, -1)): e = E(1.0, mitte=(x, 1100), weg=lambda t, v=v: (14 * math.sin(t * 2.4 + v), 0, 1, 0, 1)); polizist(e, form(x, 740, .82), "eng", "ernst", 14 * v, v); L.append(e)
    m = E(1.05); polizist(m, form(540, 860, .9), "gross"); L.append(m); return L
def zeitung(e, f, bild=True):
    e.f(f([(-370, -450), (370, -450), (382, 470), (-358, 470)]), (60, 40, 56), False); e.f(f([(-370, -460), (370, -460), (370, 460), (-370, 460)]), (238, 228, 204), False); ft(e, f, 0, -400, "DIE NEUESTE ZEITUNG", 50, (90, 76, 84)); e.s(f([(-340, -360), (340, -360)]), 7 * f.s, TINTE, False, False); ft(e, f, 0, -290, "MONA LISA", 122, TINTE); ft(e, f, 0, -180, "GESTOHLEN!", 112, WEIN_)
    q = form(*f([(-160, 130)])[0], f.s * .62, dreh=math.atan2(*(lambda a: (a[1][1] - a[0][1], a[1][0] - a[0][0]))(f([(0, 0), (1, 0)])))); rahmen(e, q, leer=(196, 186, 170)); ft(e, f, -160, 130, "?", 260, TINTE); [e.s(f([(40, y), (330, y)]), 9 * f.s, (140, 126, 124), False, False) for y in range(-70, 420, 38)]
def s26():
    L = wein(59, .95, k=.7); e = E(1.0, mitte=(540, 560), weg=lambda t: (0, 0, .15 + .85 * weich(t / .7), -9 * (1 - weich(t / .7)), 1)); zeitung(e, form(540, 580, .96, dreh=.03)); L.append(e); return L
def s27():      # Weltkugel, Zeitungen im Umlauf
    L = nachtb(61, 1.1, k=.7); [stern(L[0 - 1], 0, 0, 0) for _ in ()]; g = E(.9); g.f(kreis(540, 560, 300, n=60), TINTE); p = g.f(kreis(540, 560, 288, n=60), (84, 140, 166)); L.append(g); La = (150, 176, 96); k = E(.92, mitte=(540, 560))
    for P in ([(420, 330), (560, 300), (650, 360), (600, 440), (520, 430), (470, 470), (400, 420)], [(500, 500), (620, 490), (680, 570), (610, 740), (540, 700), (520, 600)], [(290, 420), (350, 440), (360, 560), (320, 680), (270, 600)], [(720, 380), (800, 470), (820, 560), (740, 560), (700, 460)]): k.in_(p, P, La)
    k.in_(p, [(650, 200), (700, 560), (640, 900), (900, 900), (900, 200)], (30, 40, 70, 255) and (52, 88, 116)); L.append(k)
    for i in range(5):
        e = E(1.05, mitte=(540, 560), weg=lambda t, i=i: (400 * math.cos(t * 1.7 + i * 1.257), 300 * math.sin(t * 1.7 + i * 1.257), 1, .3 * math.sin(t * 2 + i), 1)); f = form(540, 560, .24); e.f(f([(-370, -300), (370, -300), (370, 320), (-370, 320)]), TINTE, False); e.f(f([(-350, -280), (350, -280), (350, 300), (-350, 300)]), (240, 230, 206), False); ft(e, f, 0, -170, "GESTOHLEN", 118, WEIN_); [e.s(f([(-300, y), (300, y)]), 26 * f.s, (130, 116, 120), False, False) for y in (-40, 50, 140, 230)]; L.append(e)
    return L
def s28():      # Türen öffnen sich
    L = messing(63, 1.1, y=560, k=.9); b = E(.4); kasten(b, 200, 130, 880, 1180, (255, 226, 150)); L.append(b); m = E(.6); leerstelle(m, 540, 480, 120, 170, .6); L.append(m); r = E(.8); kasten(r, -80, -40, 200, 2000, (122, 86, 92)); kasten(r, 880, -40, 1160, 2000, (122, 86, 92)); kasten(r, -80, -40, 1160, 130, (122, 86, 92)); kasten(r, 176, 100, 904, 130, MESS); L.append(r)
    for v in (-1, 1): d = E(1.0, weg=lambda t, v=v: (v * 330 * weich((t - .5) / 1.8), 0, 1, 0, 1)); x = 200 if v < 0 else 550; tuerf(d, x, 130, x + 330, 1180, (70, 92, 104)); L.append(d)
    return L
def s29():      # Warteschlange bis zum Louvre
    L = absinth(65, 1.05, y=300, k=.7); b = E(.5); b.f([(-80, 540), (1160, 540), (1160, 2000), (-80, 2000)], (196, 176, 130), False); L.append(b); l = E(.6); louvre(l, form(540, 430, .56)); L.append(l); r = np.random.default_rng(6); C = [PFL, WEIN_, (60, 96, 120), (190, 130, 60), (90, 110, 70), (110, 70, 60)]; Q = []
    for i in range(34): u = i / 33; y = 620 + 560 * u ** 1.2; Q.append((540 + (90 + 330 * u) * math.sin(u * 9.5), y, .14 + .52 * u))
    for j in range(2):
        e = E(1.0 + .02 * j, weg=lambda t, j=j: (0, -7 * abs(math.sin(t * 5 + j)), 1, 0, 1)); [figur(e, x, y, s, C[(i * 5) % 6], ((70, 48, 42), (180, 130, 80), (50, 38, 38))[i % 3], i % 3 == 0) for i, (x, y, s) in enumerate(Q) if (i < 17) == (j == 0)]; L.append(e)
    return L
def s30():
    L = []; wand(L, 1.05, 67); L.append(licht(540, 440, 560, (255, 226, 160), .5)); b = E(.7); leerstelle(b, 540, 410, 200, 270, 1.0); L.append(b); C = [PFL, (60, 96, 120), (190, 130, 60), (90, 110, 70), (110, 70, 60)]; e = E(1.0, weg=lambda t: (0, -9 * abs(math.sin(t * 3)), 1, 0, 1)); [figur(e, x, y, s, C[i % 5], ((70, 48, 42), (180, 130, 80), (206, 200, 196))[i % 3], i % 2 == 0) for i, (x, y, s) in enumerate(((160, 1180, .92), (350, 1150, .86), (540, 1170, .84), (730, 1150, .88), (920, 1180, .92), (250, 1300, 1.05), (460, 1310, 1.05), (650, 1310, 1.08), (850, 1300, 1.05)))]; L.append(e); return L
def s31():
    L = absinth(69, .85, y=520); e = E(1.0, mitte=(540, 1100), weg=wipp(.006, 1.6)); kafka(e, form(540, 640, 1.18), "gross", -5); L.append(e)
    k = E(1.1, mitte=(880, 380), weg=lambda t: (-10 * math.sin(t), -46 * t, 1, .1 * math.sin(t * 9), 1)); k.f(kreis(890, 560, 34, 54), (70, 40, 44)); k.f(kreis(890, 500, 24, 22), TINTE); k.s([(890, 520), (890, 610)], 5, TINTE, False, False); [k.s([(890 + v * 26, 530 + i * 28), (890 + v * 62, 512 + i * 32), (890 + v * 74, 536 + i * 34)], 8, TINTE, False, False) for v in (-1, 1) for i in range(3)]; [k.s([(890 + v * 8, 486), (890 + v * 26, 446)], 6, TINTE) for v in (-1, 1)]; L.append(k); return L
def s32():      # brennende Fußspuren
    L = nachtb(71, .85, y=700, k=.3); b = E(.5); b.f([(-80, 330), (1160, 330), (1160, 2000), (-80, 2000)], (52, 44, 76), False); L.append(b)
    for i, (x, y, s) in enumerate(((600, 1040, 1.3), (430, 850, 1.05), (610, 690, .84), (480, 560, .66), (590, 460, .5))):
        T0 = .25 * i; l = E(.95, True, mitte=(x, y), flacker=.3, weg=lambda t, T0=T0: (0, 0, 1, 0, weich((t - T0) / .15))); l.schein(x, y, 230 * s, (255, 140, 50), .8); L.append(l); f = form(x, y, s, i % 2 == 0, .12 if i % 2 else -.12)
        for w_, c, k in ((0, (250, 140, 46), 1.0), (1, (255, 224, 130), .6)): e = E(1.0 + .02 * w_, mitte=(x, y + 30), weg=lambda t, i=i, T0=T0, w_=w_: (5 * math.sin(t * 9 + i), 0, .97 + .06 * math.sin(t * 13 + i + w_), 0, weich((t - T0) / .15))); [e.f(f([(a + dx * k, b_ + dy * k) for dx, dy in P]), c) for a, b_, P in ((0, 0, [(-62, 40), (-70, -40), (-50, -80), (-34, -150), (-10, -90), (14, -170), (30, -90), (56, -120), (66, -30), (54, 40), (0, 56)]), )]; w_ or None; L.append(e)
        t_ = E(1.05, mitte=(x, y), weg=lambda t, T0=T0: (0, 0, 1, 0, weich((t - T0) / .15))); t_.f(f([(-36, 40), (-46, -10), (-34, -56), (0, -70), (36, -54), (44, -8), (30, 40), (0, 50)]), (54, 20, 30)); t_.f(f([(-26, 62), (28, 62), (26, 106), (0, 118), (-26, 106)]), (54, 20, 30)); L.append(t_)
    return L
def s33():
    L = pflaume(73, 1.1); 
    for x, v in ((130, 1), (950, -1)): p = E(.9, mitte=(x, 1100), weg=wipp(.008, 2, x)); polizist(p, form(x, 560, .84), "eng", "ernst", 14 * v, v); L.append(p)
    e = E(1.0, mitte=(540, 1100), weg=wipp(.01, 3)); apoll(e, form(540, 600, 1.02), "gross", "ernst"); [arm(e, [(540 + v * 330, 1400), (540 + v * 330, 1130), (540 + v * 140, 1010)], 110, (96, 100, 72)) for v in (-1, 1)]; [[finger(e, [(540 + v * (150 - i * 6), 990 + i * 8), (540 + v * (106 - i * 26), 900 + i * 10)], 30, HZ["h"]) for i in range(4)] for v in (-1, 1)]; [e.f(kreis(540 + v * 130, 995, 50, 46), HZ["h"]) for v in (-1, 1)]; handschellen(e, form(540, 1040, .86)); L.append(e); return L
def s34():      # Bekannter mit Figuren im Mantel
    L = absinth(75, .9); e = E(1.0, mitte=(540, 1100), weg=wipp(.008, 2.4)); f = form(540, 480, .96); mann(e, f, 1, "eng", "froh", 13, (118, 78, 92), (176, 120, 66), HE); schnauz(e, f, (150, 96, 56), 70, 1.4); e.s(f([(-120, -120), (0, -140), (120, -120)]), 40, (70, 50, 60)); melone(e, f, (96, 70, 60)); L.append(e)
    for v in (-1, 1): m = E(1.05, mitte=(540, 700), weg=lambda t, v=v: (-v * 150 * (1 - weich(t / .7)), 0, 1, 0, 1)); m.f([(540 + v * 90, 690), (540 + v * 300, 720), (540 + v * 440, 860), (540 + v * 450, 1340), (540 + v * 60, 1340)], WEIN_, False); m.s([(540 + v * 90, 690), (540 + v * 60, 1340)], 20, (118, 78, 92), False, False); [kopfchen(m, form(540 + v * 260, y, .62)) for y in (850, 1060)]; [finger(m, [(540 + v * 480, 980 + i * 34), (540 + v * 410, 980 + i * 34)], 34, HE["h"]) for i in range(4)]; L.append(m)
    return L
def s35():      # Regal im Museum, eine Figur verschwindet
    L = []; wand(L, .95, 77, False); b = E(.8); [(kasten(b, 100, y, 980, y + 34, MESS2), kasten(b, 100, y, 980, y + 10, MESS)) for y in (550, 930)]; [kopfchen(b, form(x, y - 160, .92), c) for x, y, c in ((240, 550, (196, 170, 128)), (540, 550, (170, 160, 150)), (840, 550, (206, 160, 110)), (240, 930, (176, 150, 120)), (840, 930, (190, 170, 140)))]; b.f([(470, 922), (610, 922), (600, 932), (480, 932)], (70, 20, 34), False); L.append(b)
    h = E(1.05, mitte=(540, 770), weg=lambda t: (330 * weich((t - .7) / 1.4), 420 * weich((t - .7) / 1.4), 1, .15 * weich((t - .7) / 1.4), 1)); kopfchen(h, form(540, 770, .92)); handschuh(h, 640, 800, -1, 1.1, HE["h"], (118, 78, 92)); L.append(h); return L
def s36():
    L = messing(79, .9); e = E(1.0, mitte=(300, 1100), weg=wipp(.012, 3)); apoll(e, form(300, 800, .92), "offen", "auf", 14); L.append(e); b = E(1.05, mitte=(420, 660), weg=lambda t: (0, 0, .2 + .8 * weich((t - .5) / .3), 0, weich((t - .5) / .1))); sprech(b, 420, 130, 1000, 600, 450, 720); kopfchen(b, form(850, 370, 1.0)); f = form(620, 330, .6); b.f(f([(-150, 340), (-130, 220), (-50, 170), (-90, 60), (-100, -60), (-60, -150), (30, -160), (96, -90), (96, 40), (50, 170), (130, 220), (150, 340)]), RISS); b.text((620, 330), "?", FB(150), MESS); L.append(b); return L
def s37():      # Picasso vor kantigem Grund
    L = [grund((120, 110, 90), (60, 50, 60), 81, .3)]; r = np.random.default_rng(12); C = [(196, 156, 96), (120, 140, 120), (92, 112, 142), (160, 110, 84), (214, 190, 140), (96, 76, 92)]
    for j in range(2):
        b = E(.4 + .2 * j, mitte=(540, 600), weg=lambda t, j=j: (0, 0, 1, (.03 - .06 * j) * math.sin(t * 1.2), 1))
        for i in range(17): x, y = r.uniform(0, 1080), r.uniform(60, 1150); a = r.uniform(0, 6.28); P = [(x + r.uniform(110, 230) * math.cos(a + q), y + r.uniform(110, 230) * math.sin(a + q)) for q in (0, 2.1, 4.0)]; b.f(P, C[(i + j) % 6], False); b.s(P + P[:1], 6, (50, 38, 46), False, False)
        L.append(b)
    e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 120 * (1 - weich(t / .3)), 1, .006 * math.sin(t * 2), 1)); picasso(e, form(540, 600, 1.24), "gross", "ernst"); L.append(e); return L
def s38():
    L = nachtb(83, .75, y=420, k=.3); strahler(L, 540, 1000, 420, .8); l = E(1.0, mitte=(540, -40), weg=wipp(.05, 2)); l.s([(540, -60), (540, 90)], 12, TINTE, False, False); l.f([(400, 190), (480, 80), (600, 80), (680, 190)], ABS, False); l.f(kreis(540, 190, 138, 22), (255, 248, 200)); L.append(l); e = E(1.0, mitte=(540, 1100), weg=lambda t: (6 * math.sin(t * 9), 0, 1, 0, 1)); f = form(540, 580, .98); picasso(e, f, "gross", "schmerz", 0); [e.f(f([(x, y - 26), (x + 14, y + 6), (x, y + 20), (x - 14, y + 6)]), (170, 216, 236)) for x, y in ((-140, -70), (142, -40), (-150, 40))]; L.append(e); t_ = E(1.05); t_.f([(60, 1010), (1020, 1010), (1120, 1130), (-40, 1130)], (120, 74, 58), False); kasten(t_, -40, 1130, 1120, 2000, (70, 42, 46)); L.append(t_)
    for x, v in ((60, 1), (1020, -1)): h = E(1.1, mitte=(x, 900), weg=lambda t, v=v: (v * 14 * math.sin(t * 6), 0, 1, 0, 1)); arm(h, [(x - v * 200, 1000), (x, 900), (x + v * 120, 800)], 110, UNIP); h.f(kreis(x + v * 160, 776, 54), HR["h"]); finger(h, [(x + v * 170, 764), (x + v * 290, 730)], 34, HR["h"]); L.append(h)
    return L
def s39():
    L = puder(85, .95); 
    for x, fn, v in ((290, apoll, 1), (780, picasso, -1)): e = E(1.0, mitte=(x, 1100), weg=lambda t, v=v: (15 * math.sin(t * 5 + v), 0, 1, 0, 1)); fn(e, form(x, 640, .92), "offen", "ernst"); L.append(e)
    k = E(1.08, mitte=(540, 260), weg=wipp(.03, 2.4)); rahmen(k, form(540, 260, .5)); L.append(k); q = E(1.1, mitte=(540, 260), weg=lambda t: (0, 0, 1 + .8 * (1 - weich((t - 1.0) / .2)), 0, weich((t - 1.0) / .08))); kreuz(q, 540, 260, 170, (214, 40, 44), 44); L.append(q); return L
def s40():
    L = absinth(87, 1.05, k=.75); strahlen(L, 540, 560, (190, 206, 124)); e = E(1.0, mitte=(540, 560), weg=lambda t: (0, 20 * math.sin(t * 3), 1, .12 * math.sin(t * 2.4), 1)); handschellen(e, form(540, 560, 1.7, dreh=.1), True); L.append(e); k = E(1.05, mitte=(840, 860), weg=wipp(.12, 4)); k.s([(700, 860 + 0), (900, 860)], 26, MESS, False, False); k.s([(950 + 52 * math.cos(a), 860 + 52 * math.sin(a)) for a in np.linspace(0, 6.4, 20)], 24, MESS, True, False); [kasten(k, x, 860, x + 22, 916, MESS) for x in (706, 748)]; L.append(k); return L
def s41():
    L = messing(89, 1.05, k=.8); e = E(1.0, mitte=(540, 560), weg=lambda t: (0, 0, 1 + 1.2 * (1 - weich(t / .35)), 0, weich(t / .1))); abdruck(e, form(540, 560, 1.36), WEIN_); L.append(e); return L
def s42():      # Glasscheibe und Rahmen auf der Treppe
    L = nachtb(91, 1.1, x=700, y=400, k=.6); b = E(.6); [(kasten(b, -80, 1000 - i * 130, 1160 - i * 0, 1130 - i * 130, mal((112, 88, 120), .7 + .1 * i)), kasten(b, -80, 1000 - i * 130, 1160, 1014 - i * 130, (186, 156, 180))) for i in range(4)]; L.append(b); r = E(.9); rahmen(r, form(290, 640, 1.0, dreh=-.1), leer=(60, 44, 70)); L.append(r); g = E(1.0); f = form(720, 640, 1.15, dreh=.08); g.f(f([(-190, -270), (190, -270), (190, 270), (-190, 270)]), (150, 196, 206), False); g.f(f([(-178, -258), (178, -258), (178, 258), (-178, 258)]), (196, 226, 226), False); [g.f(f([(a, -258), (a + 50, -258), (a - 130, 258), (a - 180, 258)]), (226, 244, 240), False) for a in (0, 120)]; abdruck(g, form(740, 660, .42, dreh=.08), WEIN_); L.append(g)
    k = E(1.1, mitte=(740, 660), weg=lambda t: (0, 0, 1 + .05 * math.sin(t * 6), 0, weich((t - .9) / .2))); k.s([(740 + 150 * math.cos(a), 650 + 160 * math.sin(a)) for a in np.linspace(0, 6.4, 30)], 15, (232, 60, 56), True, False); L.append(k); return L
def karte(e, f, name, c=TINTE, druck=True): e.f(f([(-200, -260), (212, -260), (212, 272), (-200, 272)]), (50, 30, 46), False); e.f(f([(-206, -266), (206, -266), (206, 266), (-206, 266)]), PAPIER, False); ft(e, f, 0, -210, name, 62, c); e.s(f([(-170, -166), (170, -166)]), 6 * f.s, WEIN_, False, False); druck and abdruck(e, form(*f([(0, 50)])[0], .5 * f.s), (92, 76, 110))
def s43():
    L = pflaume(93, 1.1); e = E(.95, mitte=(540, 1100), weg=lambda t: (0, 0, 1, .01 * math.sin(t * 2), 1)); polizist(e, form(540, 470, .92), "eng", "ernst", 0); L.append(e); a = E(1.05, mitte=(290, 900), weg=wipp(.03, 3)); karte(a, form(280, 900, .92, dreh=-.05), "Tatort", WEIN_); [finger(a, [(90, 1060 + i * 34), (170, 1050 + i * 34)], 34, HR["h"]) for i in range(3)]; L.append(a); b = E(1.05, mitte=(800, 900), weg=wipp(.03, 3, 2)); f = form(800, 900, .92, dreh=.05); karte(b, f, "Handwerker", TINTE, False); [finger(b, [(990, 1060 + i * 34), (910, 1050 + i * 34)], 34, HR["h"]) for i in range(3)]; L.append(b); n = E(1.1, mitte=(800, 930), weg=lambda t: (0, 0, 1 + .9 * (1 - weich((t - .7) / .18)), 0, weich((t - .7) / .08))); n.s([(640, 900), (950, 830), (964, 960), (652, 1030), (640, 900)], 11, ZINN, False, False); n.text((802, 928), "nie geprüft", FB(66), ZINN, dreh=12.5); L.append(n); return L
def daumenhoch(e, x, y, C, aermel, s=1.0): arm(e, [(x, y + 420), (x, y + 240), (x, y + 70)], 104 * s, aermel); e.f(kreis(x, y, 74 * s, 70 * s), SCHWARZ); finger(e, [(x - 34 * s, y - 20), (x - 34 * s, y - 130 * s)], 46 * s, C["h"]); e.f(kreis(x, y, 67 * s, 63 * s), C["h"]); [finger(e, [(x + 52 * s, y - 36 * s + i * 28 * s), (x - 14 * s, y - 34 * s + i * 28 * s)], 27 * s, C["h"]) for i in range(4)]
def s44():      # Handwerker halten die Daumen hin
    L = messing(95, .95)
    for i, (x, c, hr, w) in enumerate(((190, (92, 112, 142), (60, 40, 36), 0), (890, (150, 92, 70), (176, 120, 66), 1), (540, (222, 214, 200), (110, 74, 52), 2))):
        e = E(.95 + .04 * (i == 2), mitte=(x, 1100), weg=wipp(.012, 2.4, i)); f = form(x, 560, .8); mann(e, f, 1, "offen", ("froh", "ernst", "froh")[i], 0, c, hr, HR); schnauz(e, f, mal(hr, 1.1), (92, 70, 104)[i], (1.0, 1.4, .8)[i]); e.f(f([(-134, -96), (-150, -170), (-60, -230), (60, -234), (150, -170), (134, -96)]), mal(c, .7)); e.f(f([(-150, -100), (0, -80), (150, -100), (120, -66), (0, -52), (-120, -66)]), mal(c, .45)); daumenhoch(e, x, 960, HR, c, 1.0); L.append(e)
    return L
def s45():      # Wohnungstür im Lichtkegel
    L = nachtb(97, .8, y=560, k=.3); b = E(.6); tuerf(b, 350, 260, 730, 1090, (128, 66, 60)); kasten(b, -80, 1090, 1160, 2000, (54, 38, 56)); L.append(b); strahler(L, 540, 1130, 420, .9); s = E(1.0, mitte=(540, 400), weg=lambda t: (0, 0, 1 + .06 * math.sin(t * 7), 0, 1)); s.text((540, 420), "?", FB(230), (255, 226, 130)); L.append(s)
    for v in (-1, 1): p = E(1.1, mitte=(540, 600), weg=lambda t, v=v: (-v * 60 * (1 - weich(t / .8)), 0, 1, 0, 1)); f = form(540 + v * 420, 760, 1.0); p.s(f([(-190, 900), (-170, 260), (-60, 170), (60, 170), (170, 260), (190, 900)]), 14, (120, 140, 200), True, False); p.f(f(kreis(0, 60, 103, 123)), (120, 140, 200)); p.f(f([(-111, 4), (-105, -127), (105, -127), (111, 4), (v * -182, 20)]), (120, 140, 200), False); p.f(f([(-190, 900), (-170, 260), (-60, 170), (60, 170), (170, 260), (190, 900)]), RISS); p.f(f(kreis(0, 60, 96, 116)), RISS); p.f(f([(-104, 0), (-98, -120), (98, -120), (104, 0), (v * -170, 14)]), RISS, False); L.append(p)
    return L
def s46():
    L = absinth(99, .8); b = E(.6); kasten(b, 520, 100, 1040, 1300, (92, 54, 52)); kasten(b, 556, 136, 1004, 1300, (250, 204, 120)); L.append(b); d = E(.95, mitte=(780, 1100), weg=wipp(.01, 2)); dieb(d, form(780, 560, .74), rand=(150, 84, 52)); L.append(d)
    for x, y, s in ((120, 540, .72), (380, 640, .82)): e = E(1.0 + s * .05, mitte=(x, 1100), weg=wipp(.01, 2.4, x)); polizist(e, form(x, y, s), "offen", "ernst", 14); L.append(e)
    return L
def s47():      # Notizblock
    L = pflaume(101, 1.1); e = E(1.0, mitte=(540, 700)); f = form(500, 600, 1.0, dreh=-.05); blatt(e, f, 330, 430); [e.s(f([(x, -460), (x, -400)]), 14, (150, 150, 164), False, False) for x in range(-280, 300, 70)]; ft(e, f, 0, -330, "Befragung", 96, WEIN_)
    for i, t_ in enumerate(("Bild gesehen?", "Verdächtig?")): ft(e, f, -30, -170 + i * 230, t_, 80, TINTE, 0, FK)
    L.append(e)
    for i in range(2): z = E(1.02, mitte=(540, 600), weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .4 - .6 * i) / .1))); ft(z, f, -10, -70 + i * 230, "Nein.", 100, (60, 90, 150), 0, FK); L.append(z)
    h = E(1.1, mitte=(700, 800), weg=lambda t: (30 * math.sin(t * 7) , 120 * weich((t - .7) / .5) + 10 * math.sin(t * 11), 1, 0, 1)); h.s([(610, 640), (780, 830)], 28, (226, 170, 60), False, False); h.f([(590, 616), (624, 634), (606, 652)], TINTE, False); arm(h, [(1180, 1250), (1000, 1060), (850, 880)], 120, UNIP); h.f(kreis(816, 850, 66, 62), HR["h"]); [finger(h, [(820, 810 + i * 28), (730, 776 + i * 28)], 32, HR["h"]) for i in range(3)]; L.append(h); return L
def s48():      # Blick unter das Bett
    L = nachtb(103, .9, y=700, k=.35); b = E(.7); kasten(b, -80, 1060, 1160, 2000, (96, 64, 62)); L.append(b); e = E(1.0); H_ = (136, 84, 60); [kasten(e, x, 330, x + 44, 1070, H_) for x in (90, 946)]; kasten(e, 90, 400, 134, 640, H_); e.f([(120, 560), (240, 500), (900, 520), (960, 600), (960, 700), (120, 700)], WEIN_); e.f([(130, 560), (170, 470), (330, 470), (360, 560)], FELLW); [e.s([(x, 570), (x + 8, 690)], 8, mal(WEIN_, .6)) for x in range(420, 940, 90)]; kasten(e, 100, 690, 980, 740, mal(H_, .8)); L.append(e); l = E(1.05, True, mitte=(300, 960), weg=lambda t: (0, 0, 1, .06 * math.sin(t * 3), 1)); l.strahl([(420, 930), (420, 970), (1040, 1060), (1040, 800)], (255, 236, 170), 1.0, 12); L.append(l)
    p = E(1.1, mitte=(250, 1000), weg=lambda t: (16 * math.sin(t * 2.4), 0, 1, 0, 1)); f = form(270, 930, .66, dreh=.5); polizist(p, f, "gross", "ernst", 14, koerper=False); p.s([(-60, 1130), (110, 1070), (210, 1060)], 190, UNIP, True, False); p.f(kreis(420, 1010, 34), HR["h"]); p.s([(390, 990), (450, 950)], 40, (190, 196, 206), False, False); L.append(p); return L
def s49():
    L = puder(105, .85, y=420, k=.7); daecher(L, 780, (120, 84, 116), .3, 14); b = E(.5); b.f([(-80, 860), (1160, 860), (1160, 2000), (-80, 2000)], (150, 116, 122), False); L.append(b)
    for i, x in enumerate((380, 700)):
        e = E(1.0, mitte=(540, 860), weg=lambda t, i=i: (0, -60 * weich(t / 2.5) - 12 * abs(math.sin(t * 5.5 + i)), 1 - .17 * weich(t / 2.5), .02 * math.sin(t * 5.5 + i), 1)); f = form(x, 1130, 1.35); figur(e, x, 1130, 1.35, UNIP, (60, 42, 40)); e.f(f([(-60, -480), (-54, -552), (54, -552), (60, -480)]), UNIP, False); e.f(f([(-60, -492), (60, -492), (62, -474), (-62, -474)]), (214, 218, 224), False); e.f(f([(-40, -410), (-120, -360), (-140, -210), (140, -210), (120, -360), (40, -410)]), mal(UNIP, .8)); L.append(e)
    return L
def s50():      # Dachkammer, das Bild leuchtet im Koffer
    L = nachtb(107, .9, y=600, k=.3); b = E(.5); b.f([(-80, 300), (300, -40), (780, -40), (1160, 300), (1160, 2000), (-80, 2000)], (120, 92, 110), False); kasten(b, 640, 160, 860, 380, (60, 80, 130)); b.s([(750, 160), (750, 380)], 12, (70, 46, 60), False, False); b.f(kreis(800, 230, 30), (244, 236, 200)); kasten(b, -80, 1010, 1160, 2000, (84, 56, 60)); L.append(b); m = E(.8); kasten(m, 60, 560, 260, 1010, (50, 44, 58)); kasten(m, 130, -40, 180, 560, (50, 44, 58)); kasten(m, 90, 760, 230, 880, (250, 140, 60)); L.append(m); s = E(.9, True, mitte=(600, 740), weg=lambda t: (0, 0, 1, 0, .6 + .4 * math.sin(t * 4))); s.schein(620, 740, 560, (255, 210, 110), .9); L.append(s)
    e = E(1.0); K_ = (130, 80, 56); kasten(e, 330, 470, 930, 1020, mal(K_, .5)); kasten(e, 350, 490, 910, 1000, (60, 34, 40)); rahmen(e, form(630, 745, .78), w=30); e.s([(330, 470), (930, 470), (930, 1020), (330, 1020), (330, 470)], 26, K_, False, False); [e.f(kreis(x, y, 20), MESS) for x in (330, 930) for y in (470, 1020)]; kasten(e, 590, 444, 670, 500, MESS); L.append(e); return L
def s51():      # Gegenüberstellung
    L = [grund((206, 196, 160), (120, 100, 96), 109, .3)]; b = E(.4); [(b.s([(0, y), (1080, y)], 5, (140, 122, 116), False, False), b.text((60, y - 34), z, FB(50), (120, 100, 100))) for y, z in ((260, "180"), (420, "170"), (580, "160"), (740, "150"))]; L.append(b)
    for i, (x, y, s) in enumerate(((210, 640, .62), (540, 540, .7), (870, 620, .62))): e = E(1.0, mitte=(x, 1100), weg=lambda t, i=i: (0, 0, 1 + .05 * (int(t * 2.4) % 3 == i), 0, 1)); dieb(e, form(x, y, s), c=((52, 32, 66), (30, 24, 40), (40, 50, 64))[i]); L.append(e)
    return L
def s52():
    L = wein(111, .95); e = E(1.0, mitte=(540, 900), weg=wipp(.012, 2)); f = form(540, 740, 1.0); e.f(f([(-265, -430), (265, -430), (290, -400), (290, 520), (-290, 520), (-290, -400)]), TINTE, False); e.f(f([(-262, -400), (262, -400), (262, 520), (-262, 520)]), (244, 236, 218), False); rahmen(e, form(540, 480, .34), leer=FLECK); L.append(e)
    for i, (t_, y, c) in enumerate((("Der Wärter!", 700, UNI), ("Picasso?", 830, (72, 100, 146)), ("Dein Tipp …", 960, WEIN_))): k = E(1.05, mitte=(540, y), weg=lambda t, i=i: (0, 40 * (1 - weich((t - .3 - .4 * i) / .25)), 1, 0, weich((t - .3 - .4 * i) / .2))); k.f([(310, y - 52), (770, y - 52), (784, y), (770, y + 52), (310, y + 52), (296, y)], c, False); k.text((540, y - 4), t_, FB(68), FELLW); L.append(k)
    return L
def s53():      # versiegelter Umschlag
    L = nachtb(113, 1.15, k=.7); strahlen(L, 540, 560, (74, 100, 158)); e = E(1.0, mitte=(540, 600), weg=lambda t: (0, 8 * math.sin(t * 2), .3 + .7 * weich(t / .4), .03 * math.sin(t * 2.2), 1)); f = form(540, 580, 1.0); e.f(f([(-390, -250), (400, -250), (400, 270), (-390, 270)]), TINTE, False); e.f(f([(-390, -260), (390, -260), (390, 260), (-390, 260)]), PAPIER, False); e.f(f([(-390, 260), (0, -20), (390, 260)]), mal(PAPIER, .86), False); e.f(f([(-390, -260), (390, -260), (0, 80)]), mal(PAPIER, .94), False); e.s(f([(-390, -260), (0, 80), (390, -260)]), 8, (150, 120, 100), False, False); e.f(f([(100 * math.cos(a) * (1 + .07 * math.sin(a * 5)), 80 + 100 * math.sin(a) * (1 + .07 * math.cos(a * 4))) for a in np.linspace(0, 6.28, 24)[:-1]]), WEIN_); e.f(f(kreis(0, 80, 74)), mal(WEIN_, 1.25)); ft(e, f, 0, 76, "2", 130, mal(WEIN_, .5)); ft(e, f, 0, -180, "Teil 2", 110, TINTE, 0, FK); L.append(e); return L
def s54():
    L = messing(115, .85, k=.8); strahlen(L, 540, 520, (246, 204, 122)); e = E(1.0, mitte=(540, 1100), weg=lambda t: (0, 0, 1, .03 * math.sin(t * 4), 1)); dieb(e, form(540, 600, 1.16), rand=(110, 50, 60)); L.append(e); return L
def s55():      # Schlussbild: Dieb hinter dem Rahmen
    L = []; wand(L, 1.0, 117); L.append(licht(540, 640, 760, (255, 220, 150), .45)); d = E(.95, mitte=(540, 900), weg=lambda t: (0, 90 * (1 - weich((t - .4) / .7)), 1, .012 * math.sin(t * 3), 1)); dieb(d, form(540, 500, .72), False); [d.f(form(540, 500, .72)([(v * 26, 0), (v * 52, -16), (v * 82, 0), (v * 52, 14)]), (255, 236, 170)) for v in (-1, 1)]; L.append(d); e = E(1.0, mitte=(540, 860), weg=wipp(.014, 2.4)); rahmen(e, form(540, 860, .96)); [[finger(e, [(540 + v * 290, 780 + i * 36), (540 + v * 196, 780 + i * 36)], 36, (236, 230, 220)) for i in range(4)] for v in (-1, 1)]; L.append(e); return L


PLAN = [("s01", None, "", "hart"), ("s02", "ohne dass es", "", "hart"), ("s03", "Im August", "staub", "tinte"), ("s04", "aus dem Louvre in", "", "hart"), ("s05", "Dabei hatte der", "", "hart"), ("s06", "so etwas sei", "", "schlag"), ("s07", "Genauso gut", "staub", "hart"), ("s08", "Türme von", "", "hart"),
        ("s09", "An einem Dienstagmorgen", "", "tinte"), ("s10", "Er will in", "staub", "hart"), ("s11", "An der Wand sind", "", "schlag"), ("s12", "Der Wärter bleibt", "", "hart"), ("s13", "Er vermutet", "", "hart"), ("s14", "denn dort werden", "", "hart"), ("s15", "Béroud macht", "", "hart"), ("s16", "Wenn Frauen", "gold", "hart"), ("s17", "dann sind sie", "", "hart"),
        ("s18", "Erst als das", "", "tinte"), ("s19", "fragt der Wärter", "", "hart"), ("s20", "Die Fotografen haben", "", "hart"), ("s21", "Da ist die", "", "blende"), ("s22", "denn montags", "", "hart"), ("s23", "und genau da", "staub", "hart"),
        ("s24", "Der Louvre macht", "", "tinte"), ("s25", "Die Polizei sucht", "", "hart"), ("s26", "und der Diebstahl", "", "hart"), ("s27", "auf der ganzen", "", "hart"), ("s28", "Als das Museum", "staub", "blende"), ("s29", "Tausende Menschen", "", "hart"), ("s30", "um die leere", "staub", "hart"), ("s31", "Einer von ihnen", "", "hart"),
        ("s32", "Dann glaubt", "glut", "tinte"), ("s33", "Sie verhaftet", "", "schlag"), ("s34", "weil ein Bekannter", "", "hart"), ("s35", "aus dem Louvre mitgenommen", "staub", "hart"), ("s36", "Und Apollinaire", "", "hart"), ("s37", "Er heißt", "", "schlag"), ("s38", "Auch der wird", "", "hart"), ("s39", "Mit der Mona", "", "hart"), ("s40", "und man muss", "", "hart"),
        ("s41", "Dabei hat der", "", "schlag"), ("s42", "auf dem Glas", "", "hart"), ("s43", "Die Polizei vergleicht", "", "hart"), ("s44", "mit den Abdrücken", "", "hart"), ("s45", "Und jetzt kommt", "staub", "tinte"), ("s46", "Die Polizisten waren", "", "hart"), ("s47", "Sie haben ihn", "", "hart"), ("s48", "haben sich umgesehen", "staub", "hart"), ("s49", "wieder gegangen", "", "hart"), ("s50", "Die Mona Lisa war", "gold", "blende"),
        ("s51", "Wer war das", "", "schlag"), ("s52", "Schreib deinen", "", "hart"), ("s53", "Die Auflösung", "gold", "hart"), ("s54", "und der Grund", "", "hart"), ("s55", "mindestens so", "gold", "hart")]
ZITATE = [("Genauso gut", "stehlen", "Théophile Homolle", "Direktor der französischen Museen"), ("Wenn Frauen", "Fotografen", "Louis Béroud", "zum Wärter im Louvre")]
TITEL = ("s04", [("DER MONA-LISA-RAUB", 170, "GARABD.TTF", 72, 4, False), ("TEIL 1", 262, "GARABD.TTF", 60, 9, True)]); SCHLUSS = [("Wer war der Dieb?", 170, "GARAIT.TTF", 100, 0, False), ("TEIL 2 FOLGT", 270, "GARABD.TTF", 56, 6, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"neunzehnhundertelf": "1911"}; STICH = (1.0, .99, 1.0)
