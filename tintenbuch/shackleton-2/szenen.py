"""Shackleton, Teil 2: Sturmindigo, Gischtweiß, Koralle und Morgenrosa. Eigene Dinge: die James Caird, Riesenwelle, Seekarte, Sextant, Würfel, Gletscher, Vogelscheuchen, Badewanne, Rettungsdampfer, Wrack. Karten sind vereinfacht; Grundfiguren aus Teil 1."""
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

def neu(oben, unten, s=3, h=1.0, x=540, y=560, r=820, c=(255, 226, 170), k=.55): return [grund(mal(oben, h), mal(unten, h), s, .34), licht(x, y, r, c, k)]
def sprech(e, x0, y0, x1, y1, zx, zy, c=FELLW): e.f([(x0 + 30, y0), ((x0 + x1) / 2, y0 - 12), (x1 - 30, y0), (x1 + 6, (y0 + y1) / 2), (x1 - 30, y1), ((x0 + x1) / 2, y1 + 10), (x0 + 30, y1), (x0 - 6, (y0 + y1) / 2)], c); m = min(max(zx, x0 + 90), x1 - 90); e.f([(m - 46, y1 - 14), (m + 46, y1 - 14), (zx, zy)], c, False)
def schein_(L, x, y, r=520, k=.9, t=.9, c=(255, 214, 120)): l = E(t, True, mitte=(x, y), weg=lambda q: (0, 0, 1, 0, .75 + .25 * math.sin(q * 4))); l.schein(x, y, r, c, k); L.append(l)
def boden(L, y, c, t=.6): b = E(t); kasten(b, -80, y, 1160, 2000, c); kasten(b, -80, y, 1160, y + 12, mal(c, 1.4)); L.append(b)
def P_(L, tiefe=1.0, mitte=(540, 700), weg=None, **k): e = E(tiefe, mitte=mitte, weg=weg, **k); L.append(e); return e
auf_ = lambda t0=0, d=.3: (lambda t: (0, 0, .3 + .7 * weich((t - t0) / d), 0, weich((t - t0) / (d * .5))))
def umschlag(e, f, siegel=ZINN): e.f(f([(-206, -126), (214, -126), (214, 142), (-206, 142)]), (52, 32, 44), False); e.f(f([(-210, -136), (210, -136), (210, 136), (-210, 136)]), PAPIER, False); e.s(f([(-206, -130), (0, 30), (206, -130)]), 9 * f.s, (150, 124, 110), False, False); e.f(f(kreis(0, 24, 36)), siegel); e.f(f(kreis(0, 24, 22)), mal(siegel, .7))
def schild(e, f, t, b=250, h=62, g=88, col=TINTE): e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.s(f([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 8 * f.s, TINTE, False, False); ft(e, f, 0, -4, t, g, col)

# ── Farben dieser Folge ──
EIS, EIS2, EIS3, EIS4 = (230, 232, 242), (160, 176, 212), (88, 104, 156), (30, 38, 78)
LODEN, OCKER, BRAUN, ROST, MOOS = (70, 92, 140), (224, 168, 84), (112, 70, 56), (222, 96, 76), (122, 134, 92)
BEIN, BEIN2, KALT, ZELT = (236, 228, 204), (156, 148, 124), (222, 170, 140), (206, 164, 92)
WOLLE, SEGEL, RUMPF, PETROL, TIEFSEE = (238, 230, 214), (244, 228, 200), (36, 34, 46), (36, 50, 112), (20, 26, 66)
MESS, ROT_, PFLAUM = (226, 178, 86), (206, 56, 44), (92, 58, 92)
WEISS = (240, 236, 226)
polarn = lambda s=3, h=1.0, **a: neu((44, 52, 112), (20, 20, 54), s, h, **dict(dict(c=(170, 180, 255), k=.35), **a))
tag = lambda s=5, h=1.0, **a: neu((212, 216, 238), (140, 148, 200), s, h, **dict(dict(c=(255, 246, 236), k=.3), **a))
rot = lambda s=7, h=1.0, **a: neu((246, 170, 138), (146, 84, 128), s, h, **a)
holz = lambda s=9, h=1.0, **a: neu((150, 88, 74), (58, 32, 48), s, h, **dict(dict(c=(255, 206, 150)), **a))
see = lambda s=11, h=1.0, **a: neu((96, 124, 196), (30, 42, 102), s, h, **dict(dict(c=(214, 222, 255), k=.35), **a))
grau = lambda s=13, h=1.0, **a: neu((116, 116, 158), (42, 42, 78), s, h, **dict(dict(c=(214, 214, 240), k=.35), **a))
ocker = lambda s=15, h=1.0, **a: neu((240, 190, 116), (160, 92, 78), s, h, **a)
HS = dict(h=(240, 200, 172), s=(178, 120, 102), t=(48, 32, 42), l=(164, 80, 74), b=(48, 34, 32))
HM = dict(h=(232, 184, 154), s=(168, 108, 92), t=(50, 32, 40), l=(150, 72, 66), b=(70, 50, 42))
JACKEN = ((70, 100, 96), (150, 92, 56), (92, 70, 88), (112, 118, 78), (62, 78, 104), (134, 64, 58)); MUETZEN = (ROST, OCKER, (96, 134, 128), (150, 60, 56), (222, 212, 186), MOOS); BAERTE = ((66, 46, 38), (150, 84, 44), (34, 30, 36), (120, 96, 70), (90, 60, 44), (176, 132, 78))


# ── Aus früheren Folgen übernommen ──
def wellen(e, y, c=(38, 100, 134), seed=1, h=(150, 210, 220)): kasten(e, -80, y, 1160, 2000, c); r = np.random.default_rng(seed); [e.s([(x, yy), (x + 40, yy - 12), (x + 80, yy), (x + 120, yy - 10)], 8, h) for x, yy in ((r.uniform(-20, 1000), y + 24 + i * 26) for i in range(14))]
def wolke(e, x, y, s=1.0, c=WEISS): [e.f(kreis(x + a * s, y + b * s, r * s, r * .72 * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 80), (70, 4, 66), (0, 24, 90))]
gang = lambda v=60, a=8, w=7: (lambda t: (v * t, -abs(a * math.sin(t * w)), 1, 0, 1))
def schneefeld(e, y, col=EIS2, kante=EIS, dunkel=EIS3, seed=2, n=26, neig=0):
    """Windgepresster Schnee mit harten Kanten (Sastrugi)"""
    r = np.random.default_rng(seed); e.f([(-80, y + neig), (250, y - 12), (560, y + 8), (860, y - 10), (1160, y - neig), (1160, 2000), (-80, 2000)], col)
    for i in range(n):
        u = (i + 1) / n; yy = y + 14 + u ** 1.5 * 520; x = r.uniform(-120, 1000); l = r.uniform(110, 270) * (.5 + u); h = 8 + 26 * u
        e.f([(x, yy), (x + l * .4, yy - h), (x + l, yy - h * .2), (x + l * .55, yy + h * .3)], kante if i % 3 else mal(kante, .85)); e.f([(x + l * .1, yy + 2), (x + l, yy - h * .2), (x + l * 1.1, yy + h * .5), (x + l * .4, yy + h * .6)], dunkel)
def sturm(L, n=4, v=1500, k=16, col=(222, 236, 240), al=120, seed=1, tiefe=1.3, dick=1.0):
    """Waagerechter Schneesturm, endlos"""
    r = np.random.default_rng(seed)
    for j in range(n):
        vv = v * (1 + .17 * j); e = E(tiefe + .05 * j, weg=lambda t, j=j, vv=vv: (1200 - (t * vv + j * 2400 / n) % 2400, .16 * ((t * vv + j * 2400 / n) % 2400) - 190, 1, 0, 1))
        for i in range(k): x, y, l = r.uniform(0, 1000), r.uniform(-60, 1500), r.uniform(90, 380); e.s([(x, y), (x - l * .5, y + l * .10), (x - l, y + l * .13)], r.uniform(3, 9) * dick, col + (al,))
        L.append(e)
def polar(e, f, farbe=LODEN, kopf=(0, -186), hals=(0, -136), arm1=((-38, -84), (-30, -24)), arm2=((38, -84), (34, -24)), bein1=((-18, 78), (-24, 160)), bein2=((18, 78), (24, 160)), blick=1, seil=None, licht=EIS, schal=None):
    """Mann im Polarzeug von der Seite, Hüfte bei (0, 0)"""
    s = f.s; d = mal(farbe, .45); hx, hy = hals; kx, ky = kopf; b = blick
    if seil: e.s([f([(0, -30)])[0], seil], 6 * s, BEIN2, False, False)
    def glied(p, w, c): e.s(f(p), w * s, c, len(p) > 2, False); [e.f(f(kreis(q[0], q[1], w * .5, n=12)), c) for q in p]
    glied([(hx, hy + 20), arm1[0], arm1[1]], 32, d); e.f(f(kreis(*arm1[1], 20, 18, 10)), mal(BRAUN, .6))
    for g, c, c2 in ((bein1, mal(d, .8), mal(BEIN2, .6)), (bein2, mal(farbe, .75), BEIN2)): glied([(0, 6), g[0], g[1]], 36, c); x, y = g[1]; e.f(f([(x - b * 20, y - 22), (x + b * 18, y - 22), (x + b * 40, y + 4), (x + b * 42, y + 18), (x - b * 20, y + 18)]), c2)
    m = (bein1[0][0] + bein2[0][0]) * .35; p = e.f(f([(hx - 18, hy - 4), (hx - 50, hy + 16), (-46, -50), (-50, 20), (m - 56, 66), (m + 56, 66), (50, 20), (46, -50), (hx + 50, hy + 16), (hx + 18, hy - 4)]), farbe)
    e.in_(p, f([(hx + b * 8, hy - 40), (b * 8, 0), (b * 4, 90), (-b * 200, 90), (-b * 200, hy - 40)]), d, False); e.s(f([(-46, -14), (0, -6), (46, -14)]), 13 * s, BEIN2, True, False); e.s(f([(hx - b * 26, hy + 10), (hx + b * 6, (hy - 10) * .5), (b * 40, -14)]), 11 * s, BEIN2, True, False)
    k = e.f(f([(kx - b * 34, ky + 34), (kx - b * 46, ky - 4), (kx - b * 34, ky - 44), (kx + b * 4, ky - 54), (kx + b * 34, ky - 40), (kx + b * 40, ky - 8), (kx + b * 32, ky + 34), (kx, ky + 50)]), farbe); e.in_(k, f(kreis(kx - b * 34, ky + 4, 32, 60)), d)
    e.f(f([(kx + b * 14, ky - 28), (kx + b * 36, ky - 26), (kx + b * 42, ky - 6), (kx + b * 48, ky + 6), (kx + b * 38, ky + 12), (kx + b * 32, ky + 30), (kx + b * 12, ky + 26), (kx + b * 6, ky)]), KALT); e.f(f([(kx + b * 12, ky + 12), (kx + b * 36, ky + 12), (kx + b * 32, ky + 38), (kx + b * 12, ky + 34)]), (120, 116, 106)); e.f(f([(kx + b * 16, ky - 16), (kx + b * 42, ky - 15), (kx + b * 41, ky - 3), (kx + b * 17, ky - 3)]), SCHWARZ)
    if schal: e.s(f([(hx - b * 26, hy - 2), (hx, hy + 8), (hx + b * 28, hy - 4)]), 20 * s, schal, True, False); e.s(f([(hx - b * 22, hy), (hx - b * 70, hy - 6), (hx - b * 120, hy - 26)]), 16 * s, schal)
    glied([(hx, hy + 22), arm2[0], arm2[1]], 32, farbe); e.f(f(kreis(*arm2[1], 20, 18, 10)), BRAUN)
    if licht: e.s(f([(hx - 40, hy + 8), (hx - 10, hy - 4), (hx + 30, hy + 6)]), 8 * s, licht); e.s(f([(kx - 34, ky - 38), (kx, ky - 54), (kx + 30, ky - 42)]), 9 * s, licht)
def zieht(e, f, farbe, b=1, phase=0, **k):
    a = dict(kopf=(b * 96, -146), hals=(b * 66, -106), arm1=((b * 30, -46), (b * 66, 6)), arm2=((b * 96, -50), (b * 128, -8)), bein1=((-b * 20, 72), (-b * 84, 132)), bein2=((b * 52, 62), (b * 36, 150)), blick=b)
    if phase: a.update(bein1=((b * 10, 78), (-b * 30, 150)), bein2=((b * 24, 76), (b * 8, 156)))
    a.update(k); polar(e, f, farbe, **a)
def schlitten(e, f, b=1):
    s = f.s; e.s(f([(-b * 260, 60), (b * 210, 60), (b * 280, 30), (b * 300, -10)]), 16 * s, BRAUN, True, False); [e.s(f([(x, 56), (x, 10)]), 12 * s, BRAUN, False, False) for x in (-200, -70, 70, 190)]; e.s(f([(-240, 10), (240, 10)]), 14 * s, BRAUN, False, False)
    for x, w, h, c in ((-230, 150, 90, ZELT), (-76, 160, 130, LODEN), (90, 130, 80, OCKER)): p = e.f(f([(x, 4), (x + 4, -h), (x + w * .5, -h - 14), (x + w - 4, -h), (x + w, 4)]), c); e.in_(p, f([(x + w * .55, 20), (x + w * .5, -h - 40), (x + w + 40, -h - 40), (x + w + 40, 20)]), mal(c, .45), False); e.s(f([(x + w * .3, -h - 8), (x + w * .34, 4)]), 6 * s, BEIN2, False, False); e.s(f([(x + 4, -h), (x + w * .5, -h - 15), (x + w - 4, -h)]), 13 * s, EIS)
def zelt(e, f, col=ZELT, licht=0, eingang=True, schnee=.0, seite=1, innen=None):
    """Pyramidenzelt; licht: von innen erleuchtet"""
    s = f.s; c = col if not licht else tuple(int(a * (1 - licht) + b * licht) for a, b in zip(col, (230, 150, 62)))
    for x in (-34, 6, 40): e.s(f([(0, -440), (x, -520)]), 12 * s, BRAUN, False, False)
    p = e.f(f([(0, -470), (-120, -270), (-230, -90), (-300, 20), (300, 20), (230, -90), (120, -270)]), c); e.in_(p, f([(seite * 6, -500), (seite * 60, -200), (seite * 90, 40), (seite * 400, 40), (seite * 400, -500)]), mal(c, .5), False)
    for x in (-190, -90, 90, 200): e.s(f([(x * .05, -440), (x * .5, -220), (x, 14)]), 8 * s, mal(c, .35))
    e.rillen(p, .1, 26 * s, 6 * s, SCHWARZ, 1.0 if seite > 0 else 0, .5, 5)
    if eingang: e.f(f(kreis(-20, -70, 74, 84)), innen or SCHWARZ); e.s(f([(-20 + 78 * math.cos(a), -70 + 88 * math.sin(a)) for a in np.linspace(0, 6.283, 30)]), 11 * s, mal(c, .4), False, False)
    if schnee: e.f(f([(-420, 40), (-330, -60 * schnee), (-200, -130 * schnee), (-60, -40 * schnee), (120, -90 * schnee), (260, -150 * schnee), (360, -40 * schnee), (440, 40)]), EIS); e.f(f([(-380, 46), (-200, -40 * schnee), (0, 6), (240, -60 * schnee), (420, 46)]), EIS2)


# ── Landschaft ──
def polarlicht(L, seed=1, k=1.0, y=420):
    """Südlicht: weiche, wehende Vorhänge"""
    r = np.random.default_rng(seed)
    for j, c in enumerate(((90, 226, 150), (70, 200, 170), (196, 96, 150))):
        e = P_(L, .12 + .03 * j, (540, y), lambda t, j=j: (34 * math.sin(t * .7 + j * 2), 10 * math.sin(t * .9 + j), 1 + .03 * math.sin(t + j), .02 * math.sin(t * .6 + j), .85 + .15 * math.sin(t * 1.6 + j)), unschaerfe=9); a, b, d = r.uniform(0, 6), r.uniform(.0040, .0062), 80 * j
        for i, x in enumerate(range(-160, 1240, 26)): yy = y - 60 - d + 90 * math.sin(x * b + a) + 36 * math.sin(x * .013 + a * 2); h = 210 + 80 * math.sin(x * .021 + j); e.f([(x, yy - h), (x + 21, yy - h + 16), (x + 25, yy), (x + 2, yy + 8)], c + (int((84 + 46 * math.sin(i * 1.7)) * k),), False)
def sterne(L, n=26, seed=2, y1=560): e = P_(L, .08); r = np.random.default_rng(seed); [stern(e, r.uniform(20, 1060), r.uniform(20, y1), r.uniform(5, 13), (226, 240, 224)) for _ in range(n)]
def eisfeld(L, y, k=1.0, seed=2, t=.6, n=24, neig=0): e = P_(L, t, (540, y)); schneefeld(e, y, mal(EIS2, k), mal(EIS, k), mal(EIS3, k), seed, n, neig); return e
def eisberg(e, x, y, b, h, k=1.0): e.f([(x - b, y), (x - b * .8, y - h * .5), (x - b * .4, y - h * .62), (x - b * .15, y - h), (x + b * .3, y - h * .8), (x + b * .5, y - h * .42), (x + b, y)], mal(EIS, k), False); e.f([(x - b * .15, y - h), (x + b * .3, y - h * .8), (x + b * .5, y - h * .42), (x + b, y), (x + b * .1, y), (x + b * .02, y - h * .45)], mal(EIS2, k), False); e.f([(x + b * .3, y - h * .8), (x + b * .5, y - h * .42), (x + b, y), (x + b * .55, y)], mal(EIS3, k), False)
def scholle(e, x, y, r, seed=1, b=.62, k=1.0, dick=22):
    """Eisscholle schräg von oben"""
    q = np.random.default_rng(seed); P = [(x + r * q.uniform(.86, 1.06) * math.cos(a), y + r * b * q.uniform(.86, 1.06) * math.sin(a)) for a in np.arange(9) * .698 + q.uniform(0, .5)]
    e.f([(a, c + dick) for a, c in P], mal(EIS3, k), False); p = e.f(P, mal(EIS, k), False); e.in_(p, [(x + r * .2, y - r), (x + r * .4, y + r), (x + 2 * r, y + r), (x + 2 * r, y - r)], mal(EIS2, k * 1.18), False); [e.s([(x + r * u, y + r * b * v), (x + r * (u + .16), y + r * b * (v - .06)), (x + r * (u + .3), y + r * b * v)], 6, mal(EIS2, k)) for u, v in ((-.6, -.1), (-.3, .4), (.1, -.4))]
def wasser_(L, y, c=PETROL, seed=1, t=.5, h=(120, 190, 186)): e = P_(L, t, (540, y), lambda t: (14 * math.sin(t * .9), 5 * math.sin(t * 1.7), 1.04, 0, 1)); wellen(e, y, c, seed, h); return e
def woge(L, y, c, tiefe, w=1.0, ph=0.0, h=46, l=300, schaum=True):
    """Bewegte Wellenreihe"""
    e = P_(L, tiefe, (540, y), lambda t: (30 * math.sin(t * w + ph), 20 * math.sin(t * w * 1.4 + ph), 1.08, .012 * math.sin(t * w + ph), 1)); X_ = np.arange(-260, 1360, 20); Y = y - h * np.abs(np.sin(X_ * math.pi / l + ph)) ** 1.6
    e.f([(a, b) for a, b in zip(X_, Y)] + [(1360, 2000), (-260, 2000)], c, False)
    if schaum: e.s([(a, b) for a, b in zip(X_, Y)], 11, EIS, False, False); [e.s([(x, y + 40 + (i % 3) * 46), (x + 60, y + 24 + (i % 3) * 46), (x + 130, y + 44 + (i % 3) * 46)], 8, mal(c, 1.6)) for i, x in enumerate(range(-200, 1240, 170))]
    return e
def riss(e, pts, w=30, c=TIEFSEE): e.s([(x, y + 8) for x, y in pts], w + 16, EIS3, False); e.s(pts, w, c, False)


# ── Das Schiff ──
def endurance(e, f, segel=True, wasser=True, bruch=False, name=False):
    """Dreimaster mit Schornstein, Bug rechts, Wasserlinie bei y 40, rund 1000 breit und 760 hoch"""
    s = f.s; M = ((215, 720), (-40, 740), (-275, 620)); H2 = (112, 76, 52)
    if not bruch:
        for x, h in M: [e.s(f([(x, -h * .92), (x + d, -120)]), 4 * s, (92, 88, 84), False, False) for d in (-120, -70, 70, 120)]
        e.s(f([(215, -700), (600, -236)]), 4 * s, (92, 88, 84), False, False)
    for i, (x, h) in enumerate(M):
        if bruch: h = (330, 560, 250)[i]
        e.s(f([(x, -90), (x, -h)]), 20 * s, H2, False, False); e.s(f([(x - 5, -90), (x - 5, -h)]), 6 * s, mal(H2, 1.6), False, False)
        if bruch: e.s(f([(x, -h), (x + (150, 40, -130)[i], -h + (170, 190, 130)[i])]), 16 * s, H2, False, False)
    if not bruch:
        for y, b in ((-240, 150), (-400, 130), (-540, 104), (-650, 76)):
            if segel and y > -650: h = 128 if y < -300 else 140; q = e.f(f([(215 - b * .84, y - h), (215 + b * .84, y - h), (215 + b + 26, y - h * .4), (215 + b, y), (215 - b, y), (215 - b + 26, y - h * .4)]), SEGEL); e.in_(q, f([(255, y - 300), (245, y + 40), (500, y + 40), (500, y - 300)]), mal(SEGEL, .68), False)
            e.s(f([(215 - b, y), (215 + b, y)]), 12 * s, H2, False, False)
        for x, h, b in ((-40, 700, 200), (-275, 580, 170)):
            if segel: q = e.f(f([(x - 8, -h * .66), (x - b * .7, -h * .84), (x - b, -170), (x - 8, -160)]), SEGEL, False); e.in_(q, f([(x - b * .4, -900), (x - b * .4, 0), (x + 40, 0), (x + 40, -900)]), mal(SEGEL, .74), False); e.f(f([(x - 12, -h * .70), (x - b * .62, -h * .86), (x - 12, -h * .98)]), mal(SEGEL, .9), False)
            e.s(f([(x, -h * .66), (x - b * .74, -h * .86)]), 11 * s, H2, False, False); e.s(f([(x, -160), (x - b - 16, -166)]), 11 * s, H2, False, False)
        if segel: e.f(f([(250, -600), (590, -232), (300, -170)]), mal(SEGEL, .92), False); e.f(f([(250, -600), (590, -232), (430, -300)]), mal(SEGEL, .7), False)
    e.f(f([(-186, -100), (-180, -270), (-116, -270), (-110, -100)]), OCKER, False); e.f(f([(-142, -100), (-142, -270), (-116, -270), (-110, -100)]), mal(OCKER, .6), False); e.f(f([(-186, -286), (-110, -286), (-112, -246), (-184, -246)]), SCHWARZ, False)
    [e.f(f([(a, -190), (b, -190), (b, -100), (a, -100)]), (150, 104, 66), False) for a, b in ((-380, -300), (20, 120))]; [e.f(f([(x, -168), (x + 24, -168), (x + 24, -140), (x, -140)]), (255, 214, 130), False) for x in (-366, -334, 34, 76)]
    e.s(f([(400, -150), (610, -240)]), 20 * s, H2, False, False)
    p = e.f(f([(-420, -150), (-400, -20), (-350, 70), (300, 70), (372, -20), (436, -168), (300, -124), (0, -106), (-300, -118)]), RUMPF); e.in_(p, f([(-600, -4), (600, -4), (600, 200), (-600, 200)]), (112, 52, 44), False); e.s(f([(-408, -112), (-300, -84), (0, -72), (300, -90), (412, -128)]), 13 * s, MESS, True, False); e.rillen(p, .03, 24 * s, 5 * s, (96, 92, 100), 0, .6, 4)
    if name: ft(e, f, 0, -34, "ENDURANCE", 62, MESS)
    if bruch: [e.s(f(q), 14 * s, (120, 110, 104), False) for q in ([(-60, -100), (-30, -40), (-70, 0), (-40, 60)], [(180, -100), (150, -50), (190, 0)])]
def boot(e, f, leute=6, segel=False, name=None):
    """Rettungsboot von der Seite, 460 breit"""
    s = f.s
    if segel: e.s(f([(20, -40), (20, -360)]), 13 * s, BRAUN, False, False); q = e.f(f([(30, -350), (190, -90), (30, -80)]), SEGEL, False); e.f(f([(8, -330), (8, -80), (-150, -90)]), mal(SEGEL, .8), False)
    for i in range(leute): x = -150 + i * 300 / max(1, leute - 1); c = JACKEN[i % 6]; e.f(f([(x - 34, 0), (x - 32, -56), (x - 14, -76), (x + 14, -76), (x + 32, -56), (x + 34, 0)]), c); e.f(f(kreis(x, -98, 22, 25)), KALT); e.f(f([(x - 24, -100), (x - 20, -128), (x, -136), (x + 20, -128), (x + 24, -100)]), MUETZEN[i % 6]); e.s(f([(x - 14, -82), (x, -76), (x + 14, -82)]), 9 * s, BAERTE[i % 6])
    p = e.f(f([(-250, -50), (-210, 40), (-150, 66), (150, 66), (210, 40), (256, -62), (130, -32), (-130, -30)]), (228, 218, 190)); e.in_(p, f([(-300, 20), (300, 20), (300, 100), (-300, 100)]), (150, 140, 124), False); e.s(f([(-246, -42), (-130, -20), (130, -22), (250, -52)]), 13 * s, BRAUN, True, False); e.s(f([(-226, 6), (0, 22), (226, 2)]), 5 * s, (120, 104, 90))
def ruder(e, f): [e.s(f([(x, -40), (x - 60, 120)]), 11 * f.s, (170, 120, 76), False, False) for x in (-110, 0, 110)]


# ── Menschen ──
def bart(e, f, c, seite=1, mund="ernst", voll=True):
    s = f.s; b = e.f(f([(-114, 6), (-96, 60), (-62, 92), (-28, 80), (0, 88), (28, 80), (62, 92), (96, 60), (114, 6), (120, 110), (88, 196), (40, 232), (0, 242), (-40, 232), (-88, 196), (-120, 110)]), c); e.in_(b, f([(seite * 36, 0), (seite * 46, 300), (seite * 300, 300), (seite * 300, 0)]), mal(c, .55)); [e.s(f([(x, 150 + abs(x) * -.2), (x * 1.05, 215 - abs(x) * .4)]), 6 * s, mal(c, 1.5)) for x in (-80, -52, -24, 6, 34)]
    if mund == "froh": q = e.f(f([(-46, 104), (0, 116), (46, 104), (30, 138), (0, 148), (-30, 138)]), (50, 14, 20)); e.in_(q, f([(-60, 90), (60, 90), (40, 124), (-40, 124)]), (246, 240, 226), False)
    elif mund == "auf": e.f(f(kreis(0, 128, 24, 24)), (50, 14, 20))
    elif mund == "schmerz": e.s(f([(-38, 138), (0, 114), (38, 138)]), 12 * s, SCHWARZ)
    else: e.s(f([(-36, 122), (0, 118), (36, 122)]), 11 * s, SCHWARZ)
def muetze(e, f, c, seite=1):
    p = e.f(f([(-126, -72), (-138, -150), (-98, -232), (0, -264), (98, -232), (138, -150), (126, -72), (0, -96)]), c); e.in_(p, f([(seite * 40, -300), (seite * 60, 0), (seite * 300, 0), (seite * 300, -300)]), mal(c, .58), False); [e.s(f([(x * .3, -258), (x, -180), (x * 1.05, -110)]), 6 * f.s, mal(c, .6)) for x in (-90, -46, 0, 46, 90)]
    q = e.f(f([(-136, -124), (0, -148), (136, -124), (136, -66), (0, -92), (-136, -66)]), mal(c, 1.2), False); [e.s(f([(x, -132 + abs(x) * .16), (x, -84 + abs(x) * .16)]), 5 * f.s, mal(c, .7), False, False) for x in range(-120, 121, 24)]
def person(e, f, i=0, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True, bart_=True, C=HM, eis=False):
    """Mann der Mannschaft Nummer i mit Wollmütze und Bart"""
    if koerper: hals(e, f, C); gewand(e, f, JACKEN[i % 6], seite, mal(WOLLE, .92)); e.f(f([(-104, 176), (0, 226), (104, 176), (128, 246), (0, 318), (-128, 246)]), MUETZEN[(i + 2) % 6]); e.s(f([(-110, 226), (0, 286), (110, 226)]), 7 * f.s, mal(MUETZEN[(i + 2) % 6], .6))
    kopf(e, f, C, seite, augen, mund, blickx, 1.0)
    if bart_: bart(e, f, BAERTE[i % 6], seite, mund)
    muetze(e, f, MUETZEN[i % 6], seite)
    if eis and bart_: [e.f(f([(x - 7, 190 - abs(x) * .5), (x + 7, 190 - abs(x) * .5), (x, 244 - abs(x) * .3)]), EIS, False) for x in (-70, -44, -18, 10, 36, 62)]; [e.f(f(kreis(x, y, 7)), EIS) for x, y in ((-90, -84), (-30, -106), (40, -100), (94, -80), (-60, 80), (56, 86))]
SHAAR = (52, 38, 38)
def shack(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True, mantel=(70, 84, 74)):
    """Ernest Shackleton: dunkler Scheitel, breites Kinn, Rollkragen aus heller Wolle"""
    s = f.s
    if koerper:
        gewand(e, f, mantel, seite, mal(mantel, .8)); q = e.f(f([(-110, 210), (110, 210), (168, 470), (180, 1400), (-180, 1400), (-168, 470)]), WOLLE, False); e.in_(q, f([(seite * 40, 200), (seite * 60, 1400), (seite * 300, 1400), (seite * 300, 200)]), mal(WOLLE, .68), False); [e.s(f([(-150, y), (-70, y + 18), (0, y), (70, y + 18), (150, y)]), 7 * s, mal(WOLLE, .62)) for y in range(350, 1100, 62)]
        for v in (-1, 1): e.f(f([(v * 96, 214), (v * 206, 252), (v * 232, 420), (v * 180, 720), (v * 140, 470)]), mal(mantel, 1.35 if v != seite else .7), False)
        e.f(f([(-92, 120), (92, 120), (112, 250), (0, 284), (-112, 250)]), WOLLE); e.f(f([(seite * 30, 130), (seite * 92, 120), (seite * 112, 250), (seite * 34, 280)]), mal(WOLLE, .68), False); [e.s(f([(x, 196), (x * 1.16, 262)]), 5 * s, mal(WOLLE, .6), False, False) for x in range(-80, 81, 20)]
    kopf(e, f, HS, seite, augen, mund, blickx, 1.05); e.s(f([(-16, 168), (0, 176), (16, 168)]), 7 * s, HS["s"])
    for v in (-1, 1): e.f(f([(v * 126, -120), (v * 106, -64), (v * 108, 6), (v * 128, 0), (v * 140, -60)]), SHAAR)
    p = e.f(f([(-126, -50), (-142, -130), (-96, -200), (-16, -216), (14, -204), (40, -222), (106, -198), (142, -130), (126, -50), (110, -112), (62, -146), (12, -168), (-40, -142), (-104, -108)]), SHAAR); e.rillen(p, .5, 20 * s, 6 * s, mal(SHAAR, 2.0), 0, .6, 5); e.s(f([(12, -166), (14, -206)]), 7 * s, HS["s"], False, False)
def worsley(e, f, augen="offen", mund="froh", blickx=0, seite=1):
    s = f.s; c = (38, 62, 80); hals(e, f, HM); gewand(e, f, c, seite, WOLLE); [e.f(f([(v * 58, 200), (v * 160, 240), (v * 150, 420), (v * 30, 640), (v * 20, 420)]), mal(c, 1.5 if v != seite else .7), False) for v in (-1, 1)]; [e.f(f(kreis(v * 74, y, 15)), MESS) for v in (-1, 1) for y in (560, 660, 760)]; e.f(f([(-26, 300), (26, 300), (20, 560), (0, 600), (-20, 560)]), TINTE, False)
    kopf(e, f, HM, seite, augen, mund, blickx, 1.0); [e.f(f([(v * 122, -100), (v * 102, -60), (v * 104, 10), (v * 126, 4)]), (110, 70, 46)) for v in (-1, 1)]
    p = e.f(f([(-130, -110), (-190, -190), (-150, -262), (0, -288), (150, -262), (190, -190), (130, -110)]), WOLLE); e.in_(p, f([(seite * 50, -300), (seite * 50, 0), (seite * 300, 0), (seite * 300, -300)]), mal(WOLLE, .66), False); e.f(f([(-134, -168), (134, -168), (130, -100), (-130, -100)]), c, False); e.f(f([(-134, -112), (0, -92), (134, -112), (112, -66), (0, -44), (-112, -66)]), SCHWARZ); e.f(f(kreis(0, -146, 30, 32)), MESS); e.f(f(kreis(0, -146, 16, 18)), ROST)
def mcnish(e, f, augen="offen", mund="ernst", blickx=0, seite=1): person(e, f, 1, augen, mund, blickx, seite, True, False); bart(e, f, (164, 152, 140), seite, mund); muetze(e, f, (92, 104, 92), seite)
def stehmann(e, x, y, s=1.0, i=0, pose="steht", hinten=False, col=None):
    """Ganzer Mann, Füße bei y, rund 520 hoch. pose: steht, jubelt, zeigt, kickt"""
    f = form(x, y, s); c = col or JACKEN[i % 6]; b2 = (60, 60, 66)
    for v in (-1, 1):
        k = pose == "kickt" and v > 0; a = [(v * 32, -210), (v * 36 + (60 if k else 0), -110), (v * 38 + (130 if k else 0), -20 - (54 if k else 0))]; e.s(f(a), 54 * s, b2 if v < 0 else mal(b2, .7), True, False); q = a[-1]; e.f(f([(q[0] - 30, q[1] - 26), (q[0] + 28, q[1] - 26), (q[0] + 38, q[1] + 20), (q[0] - 34, q[1] + 20)]), BRAUN)
    A = dict(steht=([(-70, -384), (-112, -300), (-98, -220)], [(70, -384), (112, -300), (98, -220)]), jubelt=([(-70, -384), (-134, -470), (-112, -590)], [(70, -384), (134, -470), (112, -590)]), zeigt=([(-70, -384), (-112, -300), (-98, -220)], [(70, -384), (150, -400), (240, -420)]), kickt=([(-70, -384), (-150, -360), (-200, -410)], [(70, -384), (130, -320), (190, -350)]))[pose]
    for v, a in zip((-1, 1), A): e.s(f(a), 42 * s, c if v < 0 else mal(c, .7), True, False); e.f(f(kreis(*a[-1], 25, 27)), BRAUN)
    p = e.f(f([(-38, -424), (-88, -396), (-92, -270), (-96, -184), (96, -184), (92, -270), (88, -396), (38, -424)]), c); e.in_(p, f([(30, -500), (34, -100), (200, -100), (200, -500)]), mal(c, .62), False); e.s(f([(-92, -252), (92, -252)]), 15 * s, BEIN2, False, False)
    e.f(f(kreis(0, -466, 50, 56)), HM["h"] if not hinten else BAERTE[i % 6])
    if not hinten: e.f(f([(-50, -474), (-28, -446), (0, -452), (28, -446), (50, -474), (42, -420), (0, -398), (-42, -420)]), BAERTE[i % 6]); [e.f(f(kreis(v * 19, -474, 7)), SCHWARZ) for v in (-1, 1)]
    e.f(f([(-54, -486), (-52, -528), (0, -556), (52, -528), (54, -486), (0, -496)]), MUETZEN[i % 6]); e.s(f([(-55, -490), (0, -502), (55, -490)]), 17 * s, mal(MUETZEN[i % 6], 1.25), True, False); e.s(f([(-46, -412), (0, -396), (46, -412)]), 24 * s, MUETZEN[(i + 2) % 6], True, False)
def reihe(L, y, n, s, t=.9, x0=60, x1=1020, pose="steht", hinten=False, seed=0, weg=None): e = P_(L, t, (540, y), weg); [stehmann(e, x, y + (i % 2) * 14 * s, s, i + seed, pose, hinten) for i, x in enumerate(np.linspace(x0, x1, n))]; return e


# ── Tiere und Dinge ──
def husky(e, x, y, s=1.0, col=(112, 116, 116), gang_=1.0):
    """Schlittenhund, Blick nach rechts, Pfoten bei y"""
    f = form(x, y, s); d = mal(col, .6); W_ = (238, 234, 222); g = gang_
    e.s(f([(-150, -190), (-214, -230), (-216, -300), (-160, -310)]), 46 * s, col, True)
    for a, c in (([(-120, -150), (-150 - 50 * g, -80), (-130 - 100 * g, -8)], d), ([(110, -150), (140 + 50 * g, -80), (130 + 110 * g, -20)], d), ([(-130, -150), (-120 + 40 * g, -80), (-140 + 60 * g, -8)], W_), ([(110, -150), (100 - 20 * g, -80), (110 - 70 * g, -8)], W_)): e.s(f(a), 40 * s, c, True, False); q = f(a[-1:])[0]; e.f(kreis(q[0] + 8 * s, q[1], 25 * s, 16 * s), c)
    p = e.f(f([(-176, -150), (-170, -226), (-60, -236), (80, -250), (170, -240), (180, -150), (90, -104), (-60, -122)]), col); e.in_(p, f([(-200, -150), (0, -140), (220, -170), (220, -80), (-200, -80)]), W_, False); e.s(f([(130, -210), (196, -286)]), 84 * s, col, True, False)
    h = e.f(f([(150, -300), (180, -352), (240, -350), (274, -312), (336, -296), (338, -270), (286, -252), (210, -240), (160, -256)]), col); e.in_(h, f([(200, -286), (260, -300), (360, -310), (360, -230), (180, -230)]), W_, False); [e.f(f(q), k, False) for q, k in (([(172, -330), (176, -410), (214, -346)], d), ([(206, -340), (226, -414), (248, -338)], col))]; e.f(f(kreis(334, -288, 13, 11)), SCHWARZ); e.f(f(kreis(262, -314, 9)), (130, 210, 220)); e.f(f(kreis(262, -314, 5)), SCHWARZ); e.f(f([(280, -256), (308, -258), (300, -216), (284, -218)]), (226, 116, 112)); [e.s(f(q), 17 * s, ROST, True, False) for q in ([(104, -252), (128, -180), (108, -112)], [(120, -190), (-170, -196)])]
def pinguin(e, f, blickx=0, auf=False):
    s = f.s; e.f(f([(-60, 300), (-14, 290), (-10, 322), (-84, 322)]), OCKER); e.f(f([(60, 300), (14, 290), (10, 322), (84, 322)]), OCKER); [e.f(f([(v * 116, -60), (v * 176, 60), (v * 182, 170), (v * 120, 110)]), RUMPF) for v in (-1, 1)]
    p = e.f(f(sp([(0, -250), (66, -236), (96, -170), (112, -70), (142, 60), (136, 200), (90, 296), (0, 308)])), RUMPF); q = e.f(f(sp([(0, -76), (60, -90), (92, 40), (92, 190), (54, 270), (0, 280)])), (242, 238, 222)); e.in_(q, f([(34, -200), (44, 400), (200, 400), (200, -200)]), (184, 190, 178), False); [e.f(f([(v * 40, -150), (v * 84, -170), (v * 92, -104), (v * 56, -84)]), (238, 178, 70)) for v in (-1, 1)]
    for v in (-1, 1): e.f(f(kreis(v * 36, -184, 22, 24)), (246, 240, 228)); e.f(f(kreis(v * 36 + blickx, -182, 11)), SCHWARZ)
    e.f(f([(-24, -158), (24, -158), (0, -112 if not auf else -132)]), OCKER, False); auf and e.f(f([(-18, -124), (18, -124), (0, -98)]), mal(OCKER, .75), False)
def robbe(e, f, blickx=0):
    c = (128, 130, 124); s = f.s; e.f(f([(330, 120), (430, 40), (470, 70), (420, 130), (470, 180), (410, 196), (330, 160)]), mal(c, .6)); p = e.f(f([(-190, -190), (-100, -240), (-10, -210), (40, -110), (170, -40), (330, 90), (360, 170), (200, 210), (-120, 210), (-220, 120), (-240, -40), (-240, -130)]), c); e.in_(p, f([(-260, 60), (0, 90), (380, 150), (380, 260), (-260, 260)]), mal(c, .58)); [e.f(f(kreis(x, y, 12, 9)), mal(c, .6)) for x, y in ((60, -30), (120, 20), (20, 40), (190, 60), (90, 80))]; e.f(f([(-150, 90), (-70, 100), (-40, 210), (-180, 214)]), mal(c, .45))
    for v in (-1, 1): e.f(f(kreis(-120 + v * 48, -140, 25, 28)), SCHWARZ); e.f(f(kreis(-126 + v * 48 + blickx, -150, 8)), (255, 255, 250))
    [e.f(f(kreis(-120 + v * 22, -80, 30, 24)), mal(c, 1.4)) for v in (-1, 1)]; e.f(f([(-138, -104), (-102, -104), (-120, -82)]), SCHWARZ); [e.s(f([(-120 + v * 30, -80 + k * 8), (-120 + v * 110, -92 + k * 22)]), 4 * s, WOLLE) for v in (-1, 1) for k in (0, 1, 2)]
ANT = [(-352, -352), (-306, -262), (-236, -160), (-170, -130), (-110, -190), (-60, -270), (60, -330), (200, -310), (320, -230), (390, -90), (400, 60), (340, 190), (230, 290), (90, 330), (10, 312), (-10, 230), (-80, 170), (-140, 200), (-210, 180), (-280, 90), (-310, -10), (-276, -100), (-318, -190), (-384, -330)]
def antarktis(e, f): e.f(f([(x + 14, y + 24) for x, y in ANT]), mal(TIEFSEE, .8)); p = e.f(f(ANT), EIS); e.in_(p, f([(120, -400), (60, 400), (500, 400), (500, -400)]), mal(EIS, .84), False); e.s(f(ANT + ANT[:1]), 8 * f.s, EIS3, True, False); berge_ = ((180, -120), (230, 60), (120, 150), (-190, 20)); [e.f(f([(x - 40, y), (x, y - 56), (x + 40, y)]), EIS2, False) for x, y in berge_]
def strichweg(e, pts, col=ROT_, w=16, n=12): q = kurve(pts, False); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; P = lambda u: (np.interp(u * c[-1], c, q[:, 0]), np.interp(u * c[-1], c, q[:, 1])); [e.s([P(i / n), P((i + .6) / n)], w, col, False, False) for i in range(n)]
def monat(L, t, y=190, g=92, t0=.1, b=None): e = P_(L, 1.12, (540, y), auf_(t0)); b = b or .27 * g * len(t) + 40; f = form(540, y, 1.0, False, -.015); schild(e, f, t, b, 72, g); [e.f(f([(x - 13, 68), (x + 13, 68), (x, 68 + l)]), EIS, False) for x, l in ((-b * .8, 46), (-b * .62, 26), (-b * .1, 34), (b * .3, 24), (b * .7, 50))]
def fuesse(e, x, y, s=1.0):
    for v in (-1, 1): f = form(x + v * 150 * s, y, s, v < 0); e.f(f([(-80, -420), (76, -420), (80, -120), (-80, -120)]), (70, 74, 78), False); e.f(f([(30, -420), (76, -420), (80, -120), (36, -120)]), (40, 42, 50), False); [e.s(f([(-86, yy), (0, yy + 14), (86, yy)]), 30 * s, BEIN2, True, False) for yy in (-150, -190)]; p = e.f(f([(-86, -130), (84, -130), (110, -50), (170, 0), (176, 50), (-92, 50), (-96, -20)]), BRAUN); e.in_(p, f([(-120, 14), (200, 14), (200, 80), (-120, 80)]), SCHWARZ, False); [e.s(f([(-10, yy), (76, yy + 10)]), 9 * s, BEIN, False, False) for yy in (-100, -70, -40)]


def uhr(e, f, z=None):
    e.f(f(kreis(0, 0, 252, n=50)), MESS); e.f(f(kreis(0, 0, 226, n=50)), PAPIER); e.f(f(kreis(0, -290, 46)), MESS); e.f(f(kreis(0, -290, 24)), TIEFSEE); [e.s(f([(172 * math.cos(a), 172 * math.sin(a)), (206 * math.cos(a), 206 * math.sin(a))]), 13 * f.s, TINTE, False, False) for a in np.arange(12) * .5236]
def insel(L, k=1.0, y=800):
    e = P_(L, .5); e.f([(40, y), (90, y - 240), (180, y - 330), (240, y - 500), (330, y - 430), (420, y - 620), (520, y - 520), (610, y - 580), (700, y - 380), (800, y - 420), (900, y - 220), (1010, y - 160), (1060, y)], mal((92, 88, 92), k), False); e.f([(420, y - 620), (520, y - 520), (610, y - 580), (700, y - 380), (800, y - 420), (900, y - 220), (1010, y - 160), (1060, y), (560, y), (500, y - 240)], mal((58, 58, 66), k), False)
    [e.f(q, mal(EIS, k), False) for q in ([(240, y - 500), (330, y - 430), (300, y - 360), (250, y - 400), (196, y - 340)], [(420, y - 620), (520, y - 520), (490, y - 440), (430, y - 490), (370, y - 440)], [(610, y - 580), (672, y - 440), (610, y - 470), (560, y - 420), (550, y - 548)], [(800, y - 420), (862, y - 296), (800, y - 330), (746, y - 296), (730, y - 390)], [(120, y - 120), (300, y - 260), (380, y - 100), (460, y), (100, y)])]; return e
def strand(L, y=800, k=1.0): b = P_(L, .6); kasten(b, -80, y, 1160, 2000, mal((104, 100, 98), k)); r = np.random.default_rng(4); [b.f(kreis(r.uniform(-20, 1100), y + 20 + u * 330, 22 + 40 * u, 12 + 20 * u), mal((132, 126, 120) if i % 2 else (82, 80, 84), k)) for i, u in enumerate(np.linspace(0, 1, 60))]
def schiffoben(e, f):
    """Schiff von oben, Bug nach oben"""
    s = f.s; p = e.f(f(sp([(0, -260), (44, -190), (62, -60), (62, 150), (40, 220), (0, 230)])), RUMPF); q = e.f(f(sp([(0, -226), (32, -170), (48, -50), (48, 144), (28, 206), (0, 212)])), (186, 132, 82)); [e.s(f([(-48, y), (48, y)]), 5 * s, BRAUN, False, False) for y in range(-140, 200, 28)]; [e.s(f([(-w, y), (w, y)]), 12 * s, BRAUN, False, False) for y, w in ((-120, 110), (0, 90), (130, 80))]; [e.f(f(kreis(0, y, 13)), (60, 40, 32)) for y in (-120, 0, 130)]; e.f(f(kreis(0, 66, 22)), OCKER); e.f(f(kreis(0, 66, 13)), SCHWARZ)


# ══ Teil 2: eigene Dinge ══
WOLKE, KARTE, MOND = (92, 98, 138), (236, 222, 188), (238, 234, 210)
def himmelnacht(L, seed=2, n=26): sterne(L, n, seed, 560); m = P_(L, .1); m.f(kreis(850, 250, 78, n=40), MOND); m.f(kreis(872, 238, 60, n=40), mal(MOND, .9)); schein_(L, 850, 250, 420, .5, .11, (190, 196, 255))
def mannschaft(e, f, xs, k=1.0, i0=0):
    for j, x in enumerate(xs): i = (j + i0) % 6; c = JACKEN[i]; e.f(f([(x - 36 * k, 0), (x - 32 * k, -62 * k), (x - 14 * k, -84 * k), (x + 14 * k, -84 * k), (x + 32 * k, -62 * k), (x + 36 * k, 0)]), c); e.f(f(kreis(x, -106 * k, 24 * k, 27 * k)), KALT); e.f(f([(x - 24 * k, -104 * k), (x, -90 * k), (x + 24 * k, -104 * k), (x + 18 * k, -76 * k), (x, -68 * k), (x - 18 * k, -76 * k)]), BAERTE[i]); e.f(f([(x - 27 * k, -108 * k), (x - 22 * k, -140 * k), (x, -148 * k), (x + 22 * k, -140 * k), (x + 27 * k, -108 * k), (x, -116 * k)]), MUETZEN[i]); [e.f(f(kreis(x + v * 9 * k, -106 * k, 3.5 * k)), SCHWARZ) for v in (-1, 1)]
def caird(e, f, leute=6, segel=True, name=True):
    """Die James Caird: zwei Masten, Segeltuchdeck, heller Rumpf mit rotem Streifen; Bug rechts, rund 620 breit, 400 hoch"""
    s = f.s
    for x, h in ((90, 400), (-190, 250)): e.s(f([(x, -40), (x, -h)]), 15 * s, BRAUN, False, False)
    if segel:
        q = e.f(f([(82, -385), (76, -150), (-84, -138), (-62, -320)]), SEGEL, False); e.in_(q, f([(20, -500), (10, 0), (200, 0), (200, -500)]), mal(SEGEL, .8), False); e.s(f([(-70, -322), (94, -392)]), 11 * s, BRAUN, False, False)
        q = e.f(f([(104, -380), (318, -118), (112, -140)]), mal(SEGEL, .93), False); e.in_(q, f([(200, -500), (180, 0), (400, 0), (400, -500)]), mal(SEGEL, .7), False); q = e.f(f([(-196, -240), (-198, -110), (-300, -104), (-280, -200)]), mal(SEGEL, .88), False)
    if leute: mannschaft(e, f, [(-150 + i * 300 / max(1, leute - 1)) for i in range(leute)], .92)
    p = e.f(f([(-300, -78), (-262, 36), (-190, 78), (200, 78), (276, 28), (336, -104), (210, -48), (0, -34), (-190, -40)]), (232, 226, 206)); e.in_(p, f([(-400, 26), (400, 20), (400, 120), (-400, 120)]), mal((232, 226, 206), .56), False); e.s(f([(-296, -66), (-190, -28), (0, -22), (210, -36), (330, -92)]), 17 * s, ROST, True, False); e.rillen(p, .02, 26 * s, 4 * s, (120, 112, 110), 0, .5, 4)
    if name: ft(e, f, 0, 14, "JAMES CAIRD", 50, TINTE)
def brecher(e, f, c=None, hell=None):
    """Riesige brechende Welle, überschlägt sich nach rechts"""
    c = c or (48, 70, 138); hell = hell or (128, 158, 214); s = f.s
    p = e.f(f([(-900, 700), (-640, 240), (-400, -120), (-150, -360), (110, -430), (300, -360), (370, -230), (310, -130), (230, -200), (140, -200), (80, -80), (140, 120), (400, 290), (900, 420), (900, 900), (-900, 900)]), c)
    e.in_(p, f([(-200, -300), (60, -340), (140, -200), (80, -80), (140, 120), (400, 290), (900, 420), (900, 900), (-200, 900), (-260, 200)]), mal(c, .6)); [e.s(f(q), 17 * s, hell) for q in ([(-560, 260), (-300, -80), (-30, -290)], [(-440, 300), (-210, 0), (0, -210)], [(-300, 360), (-120, 100), (20, -90)], [(-160, 400), (-20, 220), (70, 60)])]
    [e.f(f(kreis(x, y, r, r * .8)), EIS) for x, y, r in ((-140, -370, 42), (-60, -404, 52), (30, -428, 58), (120, -430, 64), (210, -404, 64), (290, -350, 60), (340, -270, 52), (336, -190, 46), (280, -144, 36), (220, -190, 26))]; [e.f(f(kreis(x, y, r)), EIS) for x, y, r in ((410, -300, 15), (430, -200, 19), (380, -100, 13), (320, -60, 16), (240, -100, 11), (210, -490, 13), (60, -500, 11))]
def gischt(L, x, y, n=16, seed=1, v=420, t=1.1):
    """Spritzer, die immer wieder hochgehen"""
    r = np.random.default_rng(seed)
    for j in range(4):
        q = [(r.uniform(-240, 240), r.uniform(-60, 60), r.uniform(8, 24)) for _ in range(n // 4 + 1)]; e = P_(L, t, (x, y), lambda u, j=j: (0, -v * (((u * .9 + j / 4) % 1) - ((u * .9 + j / 4) % 1) ** 2) * 1.6, .6 + .7 * ((u * .9 + j / 4) % 1), 0, 1 - ((u * .9 + j / 4) % 1) ** 2)); [e.f(kreis(x + a, y + b, c), EIS) for a, b, c in q]
def huerde(L, n, t0=.05):
    """Rot-weiße Hürde mit Nummer"""
    e = P_(L, 1.12, (540, 210), lambda t: (0, -260 * (1 - weich((t - t0) / .3)), 1, .012 * math.sin(t * 2), 1)); [kasten(e, 540 + v * 330 - 14, 130, 540 + v * 330 + 14, 380, BRAUN) for v in (-1, 1)]; kasten(e, 166, 132, 914, 288, TINTE); kasten(e, 174, 140, 906, 280, PAPIER); [e.f([(x, 140), (x + 56, 140), (x + 16, 280), (x - 40, 280)], ROT_, False) for x in (216, 322, 764, 870 - 20)]; kasten(e, 330, 140, 750, 280, PAPIER); e.text((540, 206), f"Hürde {n}", FB(118), TINTE)
def karte(L, s=1):
    """Seekarte auf Papier"""
    L += [grund(KARTE, mal(KARTE, .72), s, .16), licht(540, 560, 800, (255, 240, 200), .12)]; e = P_(L, .3); [e.s([(x, -50), (x, 1950)], 4, (176, 166, 156), False, False) for x in range(60, 1100, 160)]; [e.s([(-50, y), (1130, y)], 4, (176, 166, 156), False, False) for y in range(80, 1900, 160)]; return e
SG = [(-360, -190), (-280, -230), (-190, -170), (-100, -196), (-30, -120), (60, -134), (130, -50), (220, -30), (300, 80), (390, 190), (340, 236), (240, 176), (150, 140), (60, 64), (-40, 50), (-110, -24), (-160, -30), (-230, -90), (-320, -130)]
def georgien(e, f, k=1.0): e.f(f([(x + 12, y + 16) for x, y in SG]), mal(KARTE, .55), False); p = e.f(f(SG), mal(MOOS, k), False); [(e.f(f([(x - 40, y + 20), (x, y - 50), (x + 40, y + 20)]), mal(EIS2, .9), False), e.f(f([(x - 14, y - 24), (x, y - 50), (x + 14, y - 24), (x, y - 14)]), EIS, False)) for x, y in ((-270, -150), (-150, -100), (-30, -30), (90, 0), (190, 70), (290, 150))]; e.s(f(SG + SG[:1]), 7 * f.s, TINTE, False, False)
def nadel(e, x, y, c=ROT_, s=1.0): e.s([(x, y), (x, y - 90 * s)], 9 * s, TINTE, False, False); e.f(kreis(x, y - 104 * s, 30 * s), c); e.f(kreis(x - 9 * s, y - 113 * s, 9 * s), (255, 220, 210))
def haus(e, x, y, b, h, c=ROST, licht_=True): e.f([(x - b, y), (x - b, y - h), (x + b, y - h), (x + b, y)], c, False); e.f([(x + b * .4, y), (x + b * .4, y - h), (x + b, y - h), (x + b, y)], mal(c, .6), False); e.f([(x - b - 16, y - h), (x - b * .0, y - h * 1.75), (x + b + 16, y - h)], EIS, False); e.f([(x, y - h * 1.75), (x + b + 16, y - h), (x + b * .4, y - h)], EIS2, False); licht_ and [kasten(e, x + d - 14, y - h * .7, x + d + 14, y - h * .32, (255, 220, 130)) for d in (-b * .55, b * .05)]
def gebirge(L, y, k=1.0, t=.4, seed=3, h=480, c=(70, 74, 116)):
    """Schroffe Berge mit Schneekappen"""
    e = P_(L, t); r = np.random.default_rng(seed)
    for i, x in enumerate(np.linspace(-40, 1120, 6)):
        hh = h * r.uniform(.6, 1.0); b = r.uniform(170, 240); e.f([(x - b, y), (x - b * .4, y - hh * .6), (x, y - hh), (x + b * .45, y - hh * .55), (x + b, y)], mal(c, k), False); e.f([(x, y - hh), (x + b * .45, y - hh * .55), (x + b, y), (x + b * .1, y), (x + b * .12, y - hh * .5)], mal(c, k * .6), False); e.f([(x - b * .3, y - hh * .7), (x, y - hh), (x + b * .34, y - hh * .66), (x + b * .16, y - hh * .58), (x + b * .02, y - hh * .7), (x - b * .12, y - hh * .54)], mal(EIS, k), False)
    return e
def dampfer(e, f, c=(44, 46, 74)):
    """Kleines Rettungsschiff mit Schornstein, Bug rechts, 640 breit"""
    s = f.s; [e.s(f([(x, -60), (x, -h)]), 14 * s, BRAUN, False, False) for x, h in ((170, 380), (-230, 300))]; e.s(f([(170, -370), (330, -90)]), 4 * s, BEIN2, False, False); e.f(f([(-70, -150), (-70, -300), (14, -300), (14, -150)]), OCKER, False); e.f(f([(-76, -326), (20, -326), (20, -276), (-76, -276)]), SCHWARZ, False); e.f(f([(-150, -60), (-150, -170), (110, -170), (110, -60)]), (226, 214, 190), False); e.f(f([(40, -60), (40, -170), (110, -170), (110, -60)]), (160, 146, 140), False); [e.f(f(kreis(x, -116, 17)), (255, 220, 130)) for x in (-112, -56, 0)]
    p = e.f(f([(-330, -84), (-300, 20), (-250, 74), (250, 74), (310, 0), (356, -116), (220, -66), (-200, -60)]), c); e.in_(p, f([(-400, 24), (400, 24), (400, 100), (-400, 100)]), (136, 54, 52), False); e.s(f([(-326, -76), (-200, -48), (220, -52), (350, -106)]), 13 * s, MESS, True, False)
def rauch_(L, x, y, v=-60, t=1.0, s=1.0, c=(150, 148, 168)):
    for j in range(5): e = P_(L, t, (x, y), lambda u, j=j: (v * 3 * ((u * .4 + j / 5) % 1), -230 * s * ((u * .4 + j / 5) % 1), .4 + 1.5 * ((u * .4 + j / 5) % 1), 0, .8 * (1 - ((u * .4 + j / 5) % 1)))); e.f(kreis(x, y, 44 * s, 38 * s), c)
def wuerfel(e, f, oben="?", vorn="5", c=PAPIER):
    """Würfel schräg von oben"""
    s = f.s; e.f(f([(-140, -60), (0, -130), (140, -60), (140, 110), (0, 190), (-140, 110)]), SCHWARZ, False); e.f(f([(-132, -58), (0, -122), (132, -58), (0, 10)]), c, False); e.f(f([(-132, -46), (-5, 20), (-5, 180), (-132, 106)]), mal(c, .8), False); e.f(f([(132, -46), (5, 20), (5, 180), (132, 106)]), mal(c, .55), False)
    for x, y in ((-44, -58), (44, -58), (0, -58), (0, -94), (0, -22)): e.f(f(kreis(x, y, 15, 9)), ROT_)
    [e.f(f(kreis(x, y, 12, 16)), TINTE) for x, y in ((-100, 2), (-34, 110), (-68, 56))]; [e.f(f(kreis(x, y, 12, 16)), TINTE) for x, y in ((36, 46), (100, 12), (36, 128), (100, 92))]
def sextant(e, f, c=MESS):
    s = f.s; e.s(f([(230 * math.cos(a), 230 * math.sin(a)) for a in np.linspace(.9, 2.25, 20)]), 40 * s, c, False, False); [e.s(f([(0, -40), (230 * math.cos(a), 230 * math.sin(a))]), 24 * s, c, False, False) for a in (.92, 2.23)]; e.s(f([(-96, 96), (96, 96)]), 16 * s, c, False, False); e.s(f([(0, -50), (30, 250)]), 18 * s, mal(c, 1.3), False, False); e.f(f(kreis(0, -46, 34)), mal(c, .7)); e.f(f(kreis(0, -46, 18)), EIS); e.f(f([(-190, 10), (-60, 10), (-60, 56), (-190, 56)]), TINTE, False); [e.s(f([(212 * math.cos(a), 212 * math.sin(a)), (240 * math.cos(a), 240 * math.sin(a))]), 5 * s, TINTE, False, False) for a in np.linspace(.95, 2.2, 14)]
HD = dict(h=(170, 124, 100), s=(112, 78, 68), t=(34, 24, 36), l=(120, 62, 58), b=(34, 26, 30))
def wild(e, f, i=0, augen="gross", mund="ernst", blickx=0, seite=1, koerper=True):
    """Nach Monaten im Eis: verfilztes Haar, langer Bart, rußiges Gesicht, zerrissene Jacke"""
    s = f.s; c = BAERTE[(i * 2) % 6]; r = np.random.default_rng(i + 5)
    if koerper: hals(e, f, HD); gewand(e, f, mal(JACKEN[i % 6], .8), seite, mal(BEIN2, .7)); [e.f(f([(x, y), (x + 54, y + 16), (x + 46, y + 78), (x + 8, y + 60)]), mal(BEIN2, .8), False) for x, y in ((-230, 400), (110, 460))]
    for a in np.linspace(2.6, 6.8, 15): l = r.uniform(210, 290); e.f(f([(110 * math.cos(a - .16), -60 + 130 * math.sin(a - .16)), (l * math.cos(a), -50 + l * math.sin(a) * .96), (110 * math.cos(a + .16), -60 + 130 * math.sin(a + .16))]), c, False)
    kopf(e, f, HD, seite, augen, mund, blickx); [e.f(f(kreis(x, y, a, b)), mal(HD["s"], .7)) for x, y, a, b in ((-70, 46, 26, 14), (40, -108, 34, 12), (74, 52, 20, 12))]; bart(e, f, c, seite, mund)
    for x in np.linspace(-96, 96, 9): e.f(f([(x - 20, 180), (x + 20, 180), (x * 1.25, 250 + r.uniform(20, 90) - abs(x) * .4)]), mal(c, r.uniform(.75, 1.15)), False)
    e.f(f([(-124, -40), (-132, -130), (-80, -196), (0, -210), (80, -196), (132, -130), (124, -40), (92, -120), (60, -84), (30, -132), (-6, -92), (-40, -134), (-72, -90), (-98, -124)]), mal(c, .9), False)
def scheuche(e, x, y, s=1.0, i=0):
    """Vogelscheuche"""
    f = form(x, y, s); e.s(f([(0, 560), (0, -200)]), 26 * s, BRAUN, False, False); e.s(f([(-250, -40), (250, -40)]), 22 * s, BRAUN, False, False); r = np.random.default_rng(i); c = JACKEN[(i * 2 + 1) % 6]
    for v in (-1, 1): [e.s(f([(v * 200, -40), (v * r.uniform(260, 300), -40 + r.uniform(-50, 70))]), 9 * s, (236, 196, 96)) for _ in range(7)]
    p = e.f(f([(-60, -100), (-210, -84), (-220, 10), (-110, 20), (-120, 300), (-70, 260), (-40, 320), (0, 270), (50, 330), (80, 270), (120, 310), (110, 20), (220, 10), (210, -84), (60, -100)]), c, False); e.in_(p, f([(30, -200), (40, 400), (300, 400), (300, -200)]), mal(c, .6), False); e.f(f([(-70, 120), (-20, 110), (-16, 170), (-74, 176)]), OCKER, False); [e.f(f(kreis(0, yy, 9)), SCHWARZ) for yy in (-40, 20, 80)]
    [e.s(f([(0, -130), (110 * math.cos(a), -170 + 120 * math.sin(a))]), 9 * s, (236, 196, 96)) for a in np.linspace(-.3, 3.5, 15)]; q = e.f(f(kreis(0, -200, 82, 92)), (214, 184, 132)); e.in_(q, f([(20, -320), (34, -60), (200, -60), (200, -320)]), (150, 118, 86), False)
    [e.s(f([(v * 34 - 15, -230 + w * 15), (v * 34 + 15, -230 - w * 15)]), 9 * s, SCHWARZ, False, False) for v in (-1, 1) for w in (-1, 1)]; e.s(f([(-40, -160), (0, -148), (40, -160)]), 9 * s, SCHWARZ); [e.s(f([(xx, -166), (xx, -142)]), 5 * s, SCHWARZ, False, False) for xx in (-24, 0, 24)]; e.f(f([(-126, -262), (0, -284), (126, -262), (0, -246)]), mal(c, .5)); e.f(f([(-66, -268), (-50, -360), (20, -376), (62, -268)]), mal(c, .5))
def steilkueste(L, y, k=1.0, t=.5): return gebirge(L, y, k, t, 8, 520, (82, 84, 120))


# ── Einstellungen ──
def s01():      # winziges Boot, riesige Welle
    L = polarn(1, 1.5, y=420, x=800, k=.6); himmelnacht(L, 3, 14); woge(L, 760, (44, 60, 122), .4, 1.1, 0, 70, 340); w = P_(L, .8, (400, 800), lambda t: (18 * t - 20, -14 * t, 1.1, .012 * t, 1)); brecher(w, form(380, 740, 1.0)); woge(L, 960, (38, 52, 112), .95, 1.3, 1, 50, 300); b = P_(L, 1.0, (700, 900), lambda t: (8 * math.sin(t * 2), 16 * math.sin(t * 2.6), 1, -.16 + .07 * math.sin(t * 2.2), 1)); caird(b, form(700, 900, .84)); woge(L, 1030, TIEFSEE, 1.1, 1.5, .4, 50, 280); gischt(L, 420, 980, 14, 2); return L
def s02():      # Rettungsring für 28
    L = see(2, 1.1); woge(L, 700, (52, 78, 150), .5, 1.0, .5, 50); e = P_(L, 1.0, (540, 640), lambda t: (0, 14 * math.sin(t * 2.2), .4 + .6 * weich(t / .25), .05 * math.sin(t * 1.7), 1)); e.f(kreis(540, 630, 342, n=60), TINTE); e.f(kreis(540, 620, 332, n=60), PAPIER); [e.f([(540 + r * math.cos(a + d), 620 + r * math.sin(a + d)) for r, d in [(334, x) for x in np.linspace(-.24, .24, 8)] + [(190, x) for x in np.linspace(.24, -.24, 8)]], ROT_, False) for a in (.785, 2.356, 3.927, 5.498)]; e.f(kreis(540, 620, 190, n=50), TINTE); e.f(kreis(540, 620, 180, n=50), (40, 56, 116)); e.text((540, 590), "28", FB(230), PAPIER); e.text((540, 712), "Männer", FB(70), PAPIER); woge(L, 990, PETROL, 1.06, 1.3, 1, 46); return L
def s03():      # Shackleton, Titel
    L = rot(3, .95, y=620, k=.7); strahlen(L, 540, 640, (246, 180, 150), .05); woge(L, 900, (70, 62, 120), .5, 1.0, 0, 56); e = P_(L, 1.0, (540, 1000), wipp(.01, 1.8)); shack(e, form(540, 650, 1.06), "eng", "ernst", 0, mantel=(66, 76, 122)); return L
def s04():      # das Schiff sinkt, unter Wasser gesehen
    L = [grund((74, 122, 184), (10, 14, 44), 4, .25)]; l = E(.2, True); l.strahl([(380, -50), (700, -50), (980, 1200), (200, 1200)], (150, 190, 255), .5); L.append(l); d = P_(L, .3); [d.f([(x - 200, -40), (x - 150, 60 + h), (x, 90 + h), (x + 150, 50 + h), (x + 210, -40)], (190, 206, 236), False) for x, h in ((20, 40), (1060, 50), (300, -10), (800, 0))]; e = P_(L, 1.0, (540, 640), lambda t: (0, 110 * t - 120, 1, .05 * t, 1)); endurance(e, form(560, 680, .72, False, .55), False, bruch=True)
    r = np.random.default_rng(1)
    for j in range(4): b = P_(L, 1.05, weg=lambda t, j=j: (10 * math.sin(t * 3 + j), 200 - ((t * 260 + j * 200) % 800), 1, 0, .8)); [b.s([(x + a * math.cos(q), y + a * math.sin(q)) for q in np.linspace(0, 6.3, 16)], 5, (200, 224, 255), False, False) for x, y, a in [(r.uniform(260, 860), r.uniform(200, 900), r.uniform(8, 26)) for _ in range(7)]]
    return L
def huette(e, f):
    """Unterkunft aus zwei umgedrehten Booten auf Steinmauern"""
    s = f.s; kas = f([(-330, 0), (-320, -90), (320, -90), (330, 0)]); e.f(kas, (96, 90, 104), False); r = np.random.default_rng(3); [e.f(f(kreis(x, -24 - 42 * (i % 2), 34, 22)), (130, 124, 138) if i % 3 else (80, 76, 92)) for i, x in enumerate(np.linspace(-300, 300, 15))]; e.f(f([(-50, 0), (-50, -84), (50, -84), (50, 0)]), SCHWARZ, False); e.f(f([(-40, 0), (-40, -70), (10, -76), (20, 0)]), (255, 190, 90), False)
    p = e.f(f([(-380, -84), (-320, -170), (-200, -216), (200, -216), (320, -170), (390, -84)]), (226, 216, 196)); e.in_(p, f([(-400, -120), (400, -130), (400, -60), (-400, -60)]), (150, 140, 140), False); [e.s(f([(-340, y), (0, y - 12), (340, y)]), 5 * s, (130, 120, 120)) for y in (-116, -148, -180)]
def s05():      # die Leute auf der Insel
    L = grau(5, 1.1); insel(L, .95, 720); wasser_(L, 700, (46, 62, 122), 5, .5); strand(L, 840, .9); e = P_(L, .95); huette(e, form(600, 880, .86)); rauch_(L, 780, 680, 30, .96, .7); q = P_(L, 1.0, (400, 1000), wipp(.006, 2)); [stehmann(q, x, y, .62, i) for i, x, y in ((0, 150, 1030), (3, 300, 1060), (4, 860, 1050), (1, 470, 1080), (2, 720, 1080))]; return L
def s06():      # April 1916: Boot ins Wasser
    L = rot(6, .95, y=560, k=.6); woge(L, 740, (78, 74, 136), .5, 1.0, 0, 46); strand(L, 950, .8); e = P_(L, 1.0, (640, 900), lambda t: (34 * t - 20, 7 * math.sin(t * 3), 1, -.05 + .02 * math.sin(t * 2), 1)); caird(e, form(650, 880, .9), 0); m = P_(L, 1.04, (200, 1000), lambda t: (34 * t - 20, 5 * abs(math.sin(t * 5)), 1, .05, 1)); [stehmann(m, x, y, .84, i, "zeigt") for i, x, y in ((0, 110, 1090), (2, 250, 1120))]; monat(L, "April 1916", 190, 100, .1); return L
def s07():      # sechs Gesichter im Boot
    L = see(7, 1.0); woge(L, 640, (48, 70, 140), .5, 1.0, 0, 50); e = P_(L, 1.0, (540, 900), lambda t: (0, 9 * math.sin(t * 2), 1, .025 * math.sin(t * 1.6), 1)); [person(e, form(x, y, .46), i, "offen", "ernst", b) for i, x, y, b in ((0, 150, 610, 7), (3, 930, 610, -7), (4, 320, 570, 5), (5, 770, 570, -5))]; worsley(e, form(640, 730, .48), "offen", "ernst", -4); shack(e, form(440, 730, .5), "offen", "ernst", 4, mantel=(66, 76, 122))
    p = e.f([(-60, 820), (200, 900), (540, 916), (880, 900), (1140, 800), (1080, 1150), (860, 1250), (220, 1250), (0, 1150)], (232, 226, 206)); e.s([(-60, 826), (200, 910), (540, 926), (880, 910), (1140, 806)], 32, ROST, True, False); [e.s([(10, y), (540, y + 50), (1070, y)], 6, (150, 142, 136)) for y in (970, 1050)]; e.text((540, 1020), "JAMES CAIRD", FB(92), TINTE); woge(L, 1180, PETROL, 1.08, 1.2, 1, 40); return L
def route(L, hin=True):
    k = karte(L, 8); k2 = P_(L, .7); k2.f([(-80, 1300), (-80, 760), (40, 800), (150, 900), (190, 1010), (330, 1120), (600, 1180), (1160, 1200), (1160, 2000), (-80, 2000)], mal(EIS, .96), False); k2.s([(-80, 760), (40, 800), (150, 900), (190, 1010), (330, 1120), (600, 1180), (1160, 1200)], 9, TINTE, False, False); k2.f([(216, 818), (250, 800), (292, 812), (276, 838), (230, 840)], BRAUN); georgien(k2, form(800, 430, .46)); return k2
def s08():      # Karte: nach Südgeorgien
    L = []; k = route(L); k.text((500, 850), "Elephant Island", FB(64), TINTE); k.text((760, 270), "Südgeorgien", FB(80), ROT_); a = kurve([(262, 800), (380, 660), (560, 560), (740, 430)], False); c = [a[int(i * (len(a) - 1) / 12)] for i in range(13)]
    for i in range(11): P_(L, .75, tuple(c[i]), auf_(.15 + i * .1, .1)).s([tuple(c[i]), tuple(c[i] + (c[i + 1] - c[i]) * .62)], 17, ROT_, False, False)
    nadel(P_(L, .9, (262, 810), auf_(.02)), 262, 815, PETROL, 1.1); nadel(P_(L, .9, (760, 420), auf_(1.25)), 760, 420, ROT_, 1.1); return L
def s09():      # Walfangstation
    L = tag(9, .95); gebirge(L, 680, .95, .3, 5, 460); wasser_(L, 860, (52, 78, 148), 3, .5); b = P_(L, .7); b.f([(-80, 900), (-80, 700), (300, 670), (800, 680), (1160, 660), (1160, 850), (700, 880), (300, 900)], mal(EIS2, .9)); [haus(b, x, y, w, h, c) for x, y, w, h, c in ((170, 780, 90, 110, ROST), (420, 760, 110, 130, OCKER), (700, 770, 96, 110, ROST), (940, 780, 86, 120, (120, 96, 150)))]; kasten(b, 540, 440, 584, 760, (120, 74, 70)); kasten(b, 534, 430, 590, 456, TINTE); rauch_(L, 562, 420, 50, .72, .9)
    w = P_(L, 1.0, (560, 1100), lambda t: (0, 130 - 190 * abs(math.sin(t * 1.3)), 1, .06 * math.sin(t * 1.3), 1)); w.f([(520, 1240), (530, 1040), (440, 960), (300, 950), (230, 890), (400, 860), (510, 900), (560, 950), (610, 900), (720, 860), (890, 890), (820, 950), (680, 960), (590, 1040), (600, 1240)], (46, 50, 84)); w.s([(300, 905), (420, 900), (530, 960)], 12, EIS2); woge(L, 1090, PETROL, 1.05, 1.2, 0, 34); return L
def s10():      # Hilfe: offene Tür mit Licht
    L = polarn(10, 1.1); h = P_(L, .8); kasten(h, 60, 240, 1020, 1060, (136, 66, 66)); [kasten(h, 60, y, 1020, y + 9, (90, 40, 50)) for y in range(300, 1060, 62)]; h.f([(-20, 260), (540, 40), (1100, 260), (1100, 330), (540, 120), (-20, 330)], EIS, False); kasten(h, 340, 370, 740, 1060, TINTE); kasten(h, 364, 394, 716, 1060, (255, 206, 110)); schnee_ = P_(L, .9); kasten(schnee_, -80, 1050, 1160, 2000, EIS2); schnee_.f([(364, 1056), (716, 1056), (900, 1500), (180, 1500)], (246, 214, 160), False); schein_(L, 540, 720, 560, .6, .85); e = P_(L, 1.0, (540, 1060), wipp(.012, 2)); stehmann(e, 540, 1080, 1.05, 4, "jubelt"); return L
def s11():      # 1300 Kilometer offene See, von oben
    L = [grund((58, 86, 160), (24, 32, 84), 11, .35)]; r = np.random.default_rng(4); e = P_(L, .4, weg=lambda t: (16 * math.sin(t), 10 * t, 1, 0, 1)); [e.s([(x, y), (x + 50, y - 16), (x + 100, y), (x + 150, y - 12)], 9, (112, 142, 206)) for x, y in zip(r.uniform(-60, 1000, 46), r.uniform(0, 1250, 46))]; b = P_(L, 1.0, (230, 880), lambda t: (34 * t, -28 * t, 1, .08 * math.sin(t * 2), 1)); f = form(230, 860, .62, False, .85); b.f(f(sp([(0, -170), (40, -100), (52, 20), (40, 120), (0, 140)])), PAPIER); b.f(f(sp([(0, -130), (28, -80), (38, 20), (28, 96), (0, 110)])), OCKER); [b.f(f(kreis(x, y, 20)), MUETZEN[i]) for i, (x, y) in enumerate(((0, -84), (-16, -36), (16, -4), (-14, 32), (14, 64), (0, 92)))]; b.s(f([(-120, -30), (110, -60)]), 24, SEGEL)
    z = P_(L, 1.0); a = [(300, 790), (460, 640), (620, 500), (830, 330)]; strichweg(z, a, PAPIER, 13, 12); z.f([(880, 285), (800, 300), (856, 366)], PAPIER, False); schild(P_(L, 1.08, (540, 240), auf_(.9)), form(400, 330, 1.0, False, -.02), "1.300 Kilometer", 340, 70, 92); return L
def s12():      # Hürde 1: winzige Insel unter der Lupe
    L = []; karte(L, 12); k = P_(L, .6); kasten(k, -80, -80, 1160, 2000, (74, 104, 172, 120)); r = np.random.default_rng(2); [k.s([(x, y), (x + 40, y - 12), (x + 80, y)], 7, (190, 206, 236)) for x, y in zip(r.uniform(-20, 1020, 30), r.uniform(420, 1300, 30))]; e = P_(L, 1.0, (540, 740), lambda t: (-210 * (1 - weich(t / 1.5)), 50 * (1 - weich(t / 1.5)), 1, .04 * math.sin(t * 1.5), 1)); e.s([(700, 890), (900, 1120)], 70, TINTE, False, False); e.s([(700, 890), (900, 1120)], 52, BRAUN, False, False); e.f(kreis(540, 710, 262, n=50), TINTE); e.f(kreis(540, 710, 250, n=50), MESS); e.f(kreis(540, 710, 222, n=50), (96, 130, 196)); georgien(e, form(540, 715, .42)); e.s([(390, 590), (450, 530), (520, 510)], 14, EIS); huerde(L, 1); return L
def s13():      # vorbei, und dahinter nur Ozean
    L = []; karte(L, 13); k = P_(L, .6); kasten(k, -80, -80, 1160, 2000, (74, 104, 172, 130)); georgien(k, form(400, 380, .5)); a = [(160, 1020), (330, 830), (560, 650), (760, 470), (960, 270)]; strichweg(P_(L, .7), a, ROT_, 16, 13); b = P_(L, 1.0, (560, 650), lambda t: (150 * t - 210, -150 * t + 200, 1, .05 * math.sin(t * 3), 1)); caird(b, form(600, 690, .42), 6, True, False); q = P_(L, 1.05, (880, 320), auf_(1.5)); q.text((905, 760), "?", FB(330), PAPIER); w = P_(L, .62); [w.s([(x, y), (x + 40, y - 12), (x + 80, y)], 8, (200, 214, 240)) for x, y in ((700, 250), (860, 520), (140, 620), (760, 940), (420, 980), (880, 1060), (120, 200))]; return L
def s14():      # Kapitän Worsley mit Sextant
    L = see(14, 1.1); woge(L, 760, (46, 66, 134), .5, 1.0, 0, 60); e = P_(L, 1.0, (460, 1000), lambda t: (0, 8 * math.sin(t * 2), 1, .025 * math.sin(t * 1.6), 1)); worsley(e, form(430, 580, 1.0), "eng", "ernst", 12); q = P_(L, 1.06, (860, 640), wipp(.05, 1.7)); arm(q, [(960, 1200), (960, 980), (880, 800)], 104, (38, 50, 84)); sextant(q, form(850, 520, .92)); q.f(kreis(872, 764, 60, 54), HM["h"]); [finger(q, [(826, 744 + i * 26), (906, 738 + i * 26)], 26, HM["h"]) for i in range(3)]; return L
def s15():      # Winkel zur Sonne
    L = [grund((246, 196, 128), (196, 112, 110), 15, .25)]; a = P_(L, .4); strahlen(L, 800, 300, (252, 214, 150), .06); sonne(a, 800, 300, 110); woge(L, 900, PETROL, .7, 1.0, 0, 30); b = P_(L, 1.0, (270, 880), lambda t: (0, 8 * math.sin(t * 2), 1, .04 * math.sin(t * 1.7), 1)); caird(b, form(270, 880, .62), 6, True, False); z = P_(L, 1.02, (290, 800), lambda t: (0, 0, 1, 0, weich(t / .3))); [z.s([(290 + 510 * u, 800 - 500 * u), (290 + 510 * (u + .05), 800 - 500 * (u + .05))], 11, TINTE, False, False) for u in np.arange(0, .84, .085)]; z.s([(290, 800), (960, 800)], 11, TINTE, False, False); z.s([(290 + 270 * math.cos(-q), 800 + 270 * math.sin(-q)) for q in np.linspace(0, .775, 20)], 15, ROT_, False, False); z.text((660, 700), "Winkel", FB(84), ROT_); return L
def s16():      # Wolken schließen sich
    L = grau(16, 1.25); strahlen(L, 540, 440, (150, 146, 180), .05); a = P_(L, .2); sonne(a, 540, 440, 130); woge(L, 860, (50, 62, 112), .8, 1.0, 1, 46)
    for v in (-1, 1): e = P_(L, .5 + .02 * v, (540, 440), lambda t, v=v: (v * (70 + 400 * (1 - weich((t - .3) / 1.1))), 0, 1, 0, 1)); [wolke(e, 540 + v * x, y, s, mal(WOLKE, k)) for x, y, s, k in ((360, 300, 2.6, .8), (140, 420, 2.1, 1.1), (420, 520, 2.4, .95), (190, 560, 1.8, 1.25))]
    return L
def s17():      # Ratespiel: Würfel auf der Seekarte
    L = []; karte(L, 17); k = P_(L, .6); georgien(k, form(880, 250, .3)); strichweg(k, [(60, 640), (300, 420), (600, 330), (800, 270)], ROT_, 12, 12); [P_(L, .9 + .05 * j, (x, y), lambda t, j=j, d=d: (d * 420 * (1 - weich(t / .7)), -260 * (1 - weich(t / .7)) * abs(math.cos(t * 9)), 1, d * 3.5 * (1 - weich(t / .7)) + .03 * math.sin(t * 2 + j), 1)) for j, (x, y, d) in enumerate(((370, 480, -1), (690, 520, 1)))]; wuerfel(L[-2], form(370, 480, 1.0, False, -.12)); wuerfel(L[-1], form(690, 520, .95, True, .14)); return L
def s18():      # Hürde 2: das Meer
    L = grau(18, 1.0); sturm(L, 2, 1500, 12, al=100, tiefe=.3); woge(L, 660, (74, 90, 156), .4, 1.3, 0, 90, 380); woge(L, 790, (56, 74, 142), .7, 1.5, 1.2, 100, 340); woge(L, 930, (42, 56, 120), .95, 1.7, 2.1, 90, 300); woge(L, 1070, TIEFSEE, 1.1, 1.9, .6, 70, 280); huerde(L, 2); return L
def s19():      # Shackleton am Steuer bei Nacht
    L = polarn(19, 1.25); sterne(L, 10, 4, 300); woge(L, 820, (36, 48, 106), .5, 1.2, 0, 70); e = P_(L, 1.0, (540, 1000), lambda t: (8 * math.sin(t * 1.3), 10 * math.sin(t * 2), 1, .035 * math.sin(t * 1.4), 1)); shack(e, form(470, 600, 1.0), "offen", "ernst", 14, mantel=(66, 76, 122)); q = P_(L, 1.06, (900, 1000), wipp(.05, 2)); q.s([(560, 1010), (1120, 880)], 44, BRAUN, False, False); griff(q, 830, 950, 1, HS, (66, 76, 122), .9); return L
def nachtsee(L, hoch=0):
    L += polarn(20, .95, k=.2); w = P_(L, .5, (540, 620), lambda t: (0, -hoch * weich(t / 2.3), 1 + (.28 if hoch else 0) * weich(t / 2.3), 0, 1)); w.f([(-300, 640), (200, 600), (560, 590), (900, 606), (1400, 640), (1400, 2000), (-300, 2000)], (26, 32, 78) if not hoch else (38, 52, 112)); return w
def s20():      # heller Streifen am Horizont
    L = []; w = nachtsee(L); schein_(L, 540, 600, 620, .5, .45, (190, 200, 255)); s_ = P_(L, .55, (540, 600), lambda t: (0, 0, 1, 0, .85 + .15 * math.sin(t * 3))); s_.s([(-200, 622), (200, 594), (560, 584), (900, 598), (1280, 622)], 34, (236, 236, 244), True, False); woge(L, 900, (28, 36, 84), .9, 1.1, 1, 50); b = P_(L, 1.0, (540, 900), lambda t: (0, 10 * math.sin(t * 2), 1, .05 * math.sin(t * 1.6), 1)); caird(b, form(540, 890, .62)); woge(L, 980, TIEFSEE, 1.06, 1.3, 0, 44); return L
def s21():      # der Streifen ist Schaum
    L = []; w = nachtsee(L, 330); r = np.random.default_rng(6); X_ = np.linspace(-260, 1340, 44); K = lambda x: 594 + 46 * ((x - 540) / 860) ** 2; [w.f(kreis(x, K(x) + r.uniform(-16, 20), r.uniform(28, 50), r.uniform(22, 38)), EIS) for x in X_]; [w.s([(x, K(x) + 50), (x + r.uniform(-20, 20), 760), (x + r.uniform(-30, 30), r.uniform(840, 1000))], 15, (110, 134, 196)) for x in X_[::2]]; woge(L, 980, (28, 36, 84), .95, 1.3, 1, 50); b = P_(L, 1.0, (540, 960), lambda t: (0, 12 * math.sin(t * 2), 1 - .1 * weich(t / 2), -.06 * t, 1)); caird(b, form(540, 960, .52)); woge(L, 1050, TIEFSEE, 1.08, 1.5, 0, 44); return L
def s22():      # Entsetzen
    L = polarn(22, 1.2, k=.5); strahlen(L, 540, 620, (76, 86, 150), .08); e = P_(L, 1.0, (540, 640), lambda t: (4 * math.sin(t * 19), 0, 1 + .05 * t, 0, 1)); shack(e, form(540, 600, 1.34), "gross", "auf", 0, mantel=(66, 76, 122)); gischt(L, 540, 1000, 16, 5, 500, 1.15); return L
def s23():      # hochgehoben auf den Kamm
    L = polarn(23, 1.35); himmelnacht(L, 7, 12); w = P_(L, .8, (540, 800), lambda t: (0, 190 * (1 - weich(t / 1.8)), 1, 0, 1)); p = w.f([(-300, 1100), (0, 900), (230, 660), (420, 540), (620, 530), (800, 640), (980, 860), (1380, 1060), (1380, 2000), (-300, 2000)], (48, 70, 138)); [w.f(kreis(x, y, r_, r_ * .75), EIS) for x, y, r_ in ((270, 640, 34), (340, 590, 44), (430, 560, 50), (530, 545, 54), (630, 552, 50), (720, 596, 44), (790, 650, 34))]; [w.s(q, 17, (128, 158, 214)) for q in ([(80, 960), (280, 740), (420, 640)], [(960, 960), (800, 760), (680, 660)], [(300, 1000), (430, 820), (500, 700)])]; b = P_(L, 1.0, (530, 480), lambda t: (0, 190 * (1 - weich(t / 1.8)), 1, -.12 + .05 * math.sin(t * 4), 1)); caird(b, form(530, 470, .74)); return L
def s24():      # nach vorn geschleudert
    L = polarn(24, 1.45); strahlen(L, 200, 700, (70, 82, 146), .05); w = P_(L, .8, (200, 800), lambda t: (14 * t, 0, 1.18, 0, 1)); brecher(w, form(210, 820, .9)); b = P_(L, 1.05, (640, 440), lambda t: (-230 + 330 * weich(t / 1.3), 60 - 190 * math.sin(min(1, t / 1.5) * 2.4), 1, .5 * weich(t / 1.3) - .2, 1)); caird(b, form(640, 480, .78)); gischt(L, 560, 760, 20, 8, 600); return L
def s25():      # der Korken
    L = see(25, 1.15); woge(L, 560, (60, 86, 158), .5, 1.6, 0, 70, 300); e = P_(L, 1.0, (540, 520), lambda t: (36 * math.sin(t * 2.3), -60 * abs(math.sin(t * 3)), 1, .5 * math.sin(t * 2.6), 1)); f = form(540, 480, 1.1, False, -.35); p = e.f(f([(-120, -160), (120, -160), (96, 190), (-96, 190)]), (206, 154, 100), False); e.in_(p, f([(40, -200), (30, 220), (200, 220), (200, -200)]), (138, 92, 66), False); e.f(f(kreis(0, -160, 120, 36)), (232, 186, 130)); e.f(f(kreis(0, 190, 96, 28)), (138, 92, 66)); r = np.random.default_rng(3); [e.f(f(kreis(r.uniform(-90, 80), r.uniform(-100, 170), r.uniform(5, 11), 5)), (120, 78, 54)) for _ in range(22)]; w = woge(L, 730, PETROL, 1.05, 1.9, 1, 70, 260); [w.f(kreis(x, 680 + 20 * math.sin(x), 44, 30), EIS) for x in range(-100, 1200, 76)]; gischt(L, 540, 680, 16, 3, 500); return L
def s26():      # halb voll Wasser, aufgeschnitten
    L = grau(26, 1.1); woge(L, 820, (52, 68, 132), .5, 1.1, 0, 46); e = P_(L, 1.0, (540, 800), lambda t: (0, 10 * math.sin(t * 1.8), 1, .035 * math.sin(t * 1.5), 1)); f = form(540, 800, 1.5); [e.s(f([(x, 0), (x, -h)]), 14, BRAUN, False, False) for x, h in ((110, 330),)]; mannschaft(e, form(540, 800, 1.5), [-210, -130, -50, 30, 180, 250][:6], .95)
    e.f(f([(-310, -70), (-270, 60), (-190, 116), (200, 116), (284, 50), (336, -96), (210, -40), (-190, -36)]), (232, 226, 206)); e.f(f([(-276, -36), (-244, 46), (-178, 92), (190, 92), (262, 38), (296, -50), (200, -14), (-180, -10)]), (70, 46, 50)); u = P_(L, 1.02, (540, 830), lambda t: (0, 10 * math.sin(t * 1.8), 1, .035 * math.sin(t * 1.5) - .05 * math.sin(t * 2.6), 1)); u.f(f([(-258, 14), (-130, 4), (0, 18), (130, 6), (272, 14), (256, 40), (188, 88), (-176, 88), (-240, 42)]), (86, 130, 206)); u.s(f([(-256, 14), (-130, 4), (0, 18), (130, 6), (270, 14)]), 15, EIS, True, False); u.f(f([(40, -10), (96, -10), (90, 26), (46, 26)]), OCKER, False); woge(L, 1010, PETROL, 1.08, 1.3, .7, 36); return L
def s27():      # schöpfen
    L = grau(27, .95); sturm(L, 2, 1300, 10, al=90, tiefe=.3); woge(L, 720, (50, 64, 126), .5, 1.4, 0, 70)
    for j, (x, i, v) in enumerate(((290, 3, -1), (800, 0, 1))):
        e = P_(L, 1.0 + .02 * j, (x, 1000), lambda t, v=v, j=j: (0, 10 * math.sin(t * 7 + j * 2), 1, v * .05 * math.sin(t * 7 + j * 2), 1)); person(e, form(x, 560, .8), i, "gross", "schmerz", v * 6); h = P_(L, 1.05 + .02 * j, (x + v * 20, 900), lambda t, v=v, j=j: (0, -70 * max(0, math.sin(t * 7 + j * 2)), 1, v * .25 * math.sin(t * 7 + j * 2), 1)); ex = x - v * 130; arm(h, [(x - v * 200, 760), (x - v * 190, 930), (ex + 40 * v, 960)], 86, JACKEN[i]); p = h.f([(ex - 90, 850), (ex + 90, 850), (ex + 66, 1010), (ex - 66, 1010)], (150, 156, 176), False); h.in_(p, [(ex + 20, 800), (ex + 20, 1100), (ex + 200, 1100), (ex + 200, 800)], (92, 96, 124), False); h.f(kreis(ex, 850, 90, 24), (96, 140, 214)); h.s([(ex - 88, 850), (ex, 730), (ex + 88, 850)], 9, TINTE, True, False); h.f(kreis(ex + v * 76, 930, 44, 40), HM["h"])
    w = P_(L, 1.12); w.f([(-80, 1080), (200, 1060), (540, 1086), (860, 1060), (1160, 1080), (1160, 2000), (-80, 2000)], (70, 104, 180)); w.s([(-80, 1080), (200, 1060), (540, 1086), (860, 1060), (1160, 1080)], 15, EIS, True, False); gischt(L, 200, 800, 12, 4, 500, 1.1); gischt(L, 900, 800, 12, 6, 500, 1.1); return L
def s28():      # Tag 17
    L = ocker(28, .95); e = P_(L, .95, (540, 560)); e.f([(252, 250), (852, 250), (852, 960), (252, 960)], (70, 44, 50), False); e.f([(240, 236), (840, 236), (840, 944), (240, 944)], PAPIER, False); e.f([(240, 236), (840, 236), (840, 392), (240, 392)], ROT_, False); e.text((540, 310), "Tag", FB(124), PAPIER); [e.f(kreis(x, 236, 20), TINTE) for x in (360, 720)]; A = ((1, 0, .22), (6, .22, .42), (11, .42, .62), (17, .62, 99))
    for z_, a, b in A: P_(L, 1.0, (540, 660), lambda t, a=a, b=b: (0, 0, 1 + .16 * (1 - weich((t - a) / .18)), 0, 1 if a <= t < b else 0)).text((540, 640), str(z_), FB(430), TINTE)
    return L
def s29():      # Landung in der Bucht
    L = rot(29, 1.15, y=420, k=.8); a = P_(L, .15); sonne(a, 540, 400, 90); steilkueste(L, 800, 1.0); wasser_(L, 780, (110, 92, 156), 3, .5, (250, 190, 170)); strand(L, 940, .95); e = P_(L, 1.0, (600, 900), lambda t: (-50 * (1 - weich(t / 1.2)), 0, 1, -.06, 1)); caird(e, form(560, 850, .9), 2); m = P_(L, 1.04, (300, 1000), lambda t: (0, -18 * abs(math.sin(t * 5)), 1, 0, 1)); [stehmann(m, x, y, .66, i, p) for i, x, y, p in ((0, 120, 1110, "jubelt"), (5, 960, 1110, "jubelt"))]; return L
def inselkarte(L, s=30): karte(L, s); k = P_(L, .6); kasten(k, -80, -80, 1160, 2000, (74, 104, 172, 110)); georgien(k, form(560, 690, 1.42)); return k
def s30():      # falsche Seite
    L = []; inselkarte(L); b = P_(L, 1.0, (360, 730), auf_(.1)); caird(b, form(270, 850, .44), 6, True, False); kreuz(P_(L, 1.05, (380, 700), auf_(.9, .2)), 372, 690, 62, ROT_, 30); h = P_(L, 1.0, (700, 480), auf_(.5)); haus(h, 700, 500, 84, 96); schild(P_(L, 1.05, (730, 300), auf_(.55)), form(700, 270), "Walfänger", 240, 58, 84); return L
def s31():      # Hürde 3: die Berge
    L = polarn(31, 1.5, k=.5); gebirge(L, 860, 1.0, .3, 4, 560, (104, 110, 166)); gebirge(L, 1000, 1.0, .7, 9, 400, (48, 50, 96)); eisfeld(L, 960, .95, 4, .9); huerde(L, 3); return L
def s32():      # dazwischen: links drei Männer, rechts die Station
    L = rot(32, 1.15, y=480, k=.7); g = P_(L, .7); p = g.f([(-80, 1000), (180, 980), (290, 760), (360, 640), (430, 690), (530, 420), (610, 560), (690, 470), (790, 740), (900, 960), (1160, 980), (1160, 2000), (-80, 2000)], (82, 86, 134), False); g.in_(p, [(530, 420), (610, 560), (690, 470), (790, 740), (900, 960), (1160, 980), (1160, 1300), (640, 1300), (560, 700)], (52, 54, 98), False); [g.f(q, EIS, False) for q in ([(530, 420), (580, 508), (548, 560), (520, 520), (486, 590), (482, 548)], [(690, 470), (742, 606), (700, 580), (668, 610), (650, 514)], [(360, 640), (400, 668), (372, 740), (330, 716), (310, 724)])]; g.f([(560, 640), (640, 620), (700, 800), (760, 960), (600, 1000), (560, 820)], EIS2); [g.s([(580 + i * 22, 680 + i * 64), (650 + i * 24, 664 + i * 64)], 9, EIS3) for i in range(5)]
    m = P_(L, 1.0, (140, 980), wipp(.01, 3)); [stehmann(m, x, 1000 + d, .4, i) for i, x, d in ((0, 70, 0), (2, 150, 8), (4, 230, 0))]; h = P_(L, 1.0); haus(h, 980, 990, 80, 90); rauch_(L, 1020, 830, 20, 1.0, .45); return L
def s33():      # Gletscherspalte, noch nie überquert
    L = [grund((188, 198, 230), (80, 92, 150), 33, .25)]; gebirge(L, 560, 1.0, .3, 11, 360); eisfeld(L, 540, 1.0, 7, .5); g = P_(L, .9); g.f([(430, 560), (560, 556), (600, 700), (700, 840), (660, 1000), (840, 1400), (240, 1400), (360, 1000), (330, 840), (440, 700)], (120, 150, 212), False); g.f([(480, 560), (520, 558), (540, 700), (600, 850), (570, 1000), (690, 1400), (370, 1400), (440, 1000), (410, 850), (490, 700)], (18, 22, 58), False); [g.s(q, 9, EIS) for q in ([(360, 1000), (400, 1100), (380, 1200)], [(660, 1000), (640, 1120), (700, 1240)])]
    q = P_(L, 1.05, (540, 330), auf_(.5)); schild(q, form(540, 250, 1.0, False, .02), "Unbekanntes Land", 380, 68, 88); return L
def s34():      # drei am Seil
    L = rot(34, 1.1, y=480, k=.6); gebirge(L, 760, .9, .3, 12, 480); e0 = P_(L, .7); e0.f([(-80, 1040), (300, 980), (700, 880), (1160, 760), (1160, 2000), (-80, 2000)], mal(EIS, .96), False); e0.s([(-80, 1040), (300, 980), (700, 880), (1160, 760)], 16, EIS3, False, False); [e0.s([(x, y), (x + 120, y - 20), (x + 220, y)], 12, EIS2) for x, y in ((60, 1100), (420, 1040), (760, 980), (200, 1180), (620, 1130))]; e = P_(L, 1.0, (540, 900), lambda t: (34 * t - 30, -12 * t - 6 * abs(math.sin(t * 6)), 1, 0, 1)); [e.s([(a, b), ((a + c) / 2, (b + d) / 2 + 40), (c, d)], 8, BRAUN, True, False) for a, b, c, d in ((250, 850, 530, 770), (530, 770, 820, 690))]; [zieht(e, form(x, y, .98), c, 1, i % 2) for i, (x, y, c) in enumerate(((230, 850, OCKER), (520, 776, (70, 100, 170)), (810, 690, ROST)))]; return L
def s35():      # sechsunddreißig Stunden
    L = polarn(35, 1.0, k=.2); d = P_(L, .1, (540, 760), lambda t: (0, 0, 1, 0, .5 + .5 * math.sin(t * 3.0))); kasten(d, -100, -100, 1180, 2000, (222, 168, 150)); r = P_(L, .2, (540, 900), lambda t: (0, 0, 1, t * 3.0 - 1.2, 1)); sonne(r, 540, 400, 84); r.f(kreis(540, 1400, 72, n=36), MOND); r.f(kreis(566, 1390, 62, n=36), (40, 46, 96)); e0 = P_(L, .7); e0.f([(-80, 960), (260, 900), (540, 920), (860, 880), (1160, 940), (1160, 2000), (-80, 2000)], mal(EIS, .9)); [e0.s([(x, y), (x + 120, y - 20), (x + 220, y)], 12, EIS2) for x, y in ((60, 1010), (420, 1000), (760, 980), (200, 1100), (620, 1090))]; e = P_(L, 1.0, (540, 900), gang(20, 9, 8)); [zieht(e, form(x, 800, .74), c, 1, i % 2) for i, (x, c) in enumerate(((290, OCKER), (520, (70, 100, 170)), (750, ROST)))]; schild(P_(L, 1.1, (540, 190), auf_(.3)), form(540, 200), "36 Stunden", 270, 70, 104); return L
def s36():      # nicht einschlafen
    L = polarn(36, 1.2); e = P_(L, 1.0, (540, 1000), lambda t: (0, 20 * weich(t / 2), 1, .09 * weich(t / 2), 1)); person(e, form(540, 610, 1.14), 1, "zu", "ernst", 0, eis=True); z = P_(L, 1.05, (800, 300), lambda t: (14 * math.sin(t * 2), -26 * t, 1, 0, 1)); [z.text((x, y), "Z", FB(g), EIS) for x, y, g in ((760, 420, 90), (850, 320, 130), (960, 200, 170))]; sturm(L, 2, 900, 12, al=130, tiefe=1.2); return L
def s37():      # Ankunft an der Station, drei Umrisse
    L = rot(37, 1.05, y=520, k=.8); gebirge(L, 700, .8, .3, 6, 380); b = P_(L, .6); kasten(b, -80, 820, 1160, 2000, mal(EIS2, .8)); [haus(b, x, 850, w, h, c) for x, w, h, c in ((390, 90, 130, ROST), (690, 90, 140, (120, 96, 150)))]; schein_(L, 540, 760, 420, .6, .7, (255, 190, 130)); e = P_(L, 1.0, (540, 900), lambda t: (0, -8 * abs(math.sin(t * 5)), .84 + .07 * t, 0, 1))
    for x, y, s in ((240, 1020, .9), (840, 1020, .9), (540, 1070, 1.05)): f = form(x, y, s); c = (30, 26, 48); stehmann(e, x, y, s, 0, "steht", True, c); e.f(f(kreis(0, -480, 64, 76)), c); [e.f(f([(54 * math.cos(a - .25), -480 + 60 * math.sin(a - .25)), (116 * math.cos(a), -480 + 120 * math.sin(a)), (54 * math.cos(a + .25), -480 + 60 * math.sin(a + .25))]), c, False) for a in np.arange(0, 6.28, .48)]; [e.f(f(kreis(v * 20, -484, 9)), (255, 236, 190)) for v in (-1, 1)]; [e.f(f([(x_, -200), (x_ + 40, -200), (x_ + 16, -120)]), c, False) for x_ in (-100, -50, 10, 60)]
    return L
def s38():      # zum Fürchten
    L = ocker(38, .9, k=.6); strahlen(L, 540, 560, (240, 190, 120), .08); e = P_(L, 1.0, (540, 900), wipp(.014, 3)); wild(e, form(210, 640, .72), 1, "gross", "schmerz", 6); wild(e, form(870, 640, .72), 2, "gross", "schmerz", -6); wild(e, form(540, 620, .94), 0, "gross", "ernst", 0); return L
def s39():      # drei Vogelscheuchen
    L = rot(39, 1.15, y=480, k=.8); b = P_(L, .5); b.f([(-80, 900), (300, 840), (760, 850), (1160, 890), (1160, 2000), (-80, 2000)], (150, 100, 60)); r = np.random.default_rng(3); [b.s([(x, y), (x + r.uniform(-24, 24), y - r.uniform(60, 130))], 9, (222, 170, 84)) for x, y in zip(r.uniform(-20, 1100, 80), r.uniform(860, 1060, 80))]
    for j, (x, y, s, i) in enumerate(((210, 560, .76, 1), (870, 560, .76, 2), (540, 520, .92, 0))): e = P_(L, .9 + .05 * j, (x, y + 300), wipp(.035, 2 + j * .4, j * 2)); scheuche(e, x, y, s, i)
    k = P_(L, 1.1, (870, 240), lambda t: (0, -5 * abs(math.sin(t * 5)), 1, 0, 1)); f = form(880, 250, .8); k.f(f([(-90, 10), (-20, -40), (50, -50), (80, -20), (40, 30), (-30, 40), (-130, 40)]), SCHWARZ); k.f(f([(76, -34), (124, -18), (74, -8)]), OCKER, False); k.f(f(kreis(54, -26, 6)), PAPIER); [k.s(f([(x, 30), (x, 62)]), 6, SCHWARZ, False, False) for x in (-10, 16)]; return L
def s40():      # Badewanne
    L = holz(40, 1.2); w = P_(L, .4); [kasten(w, -80, y, 1160, y + 8, (96, 58, 52)) for y in range(100, 1100, 110)]; boden(L, 1060, (104, 66, 58)); e = P_(L, 1.0, (540, 700), wipp(.01, 1.6)); shack(e, form(540, 480, .84), "zu", "froh", 0, koerper=False); p = e.f([(400, 640), (480, 610), (600, 610), (680, 640), (720, 800), (360, 800)], HS["h"]); hals(e, form(540, 480, .84), HS); e.f([(470, 590), (610, 590), (640, 680), (440, 680)], HS["h"], False); shack(e, form(540, 480, .84), "zu", "froh", 0, koerper=False)
    q = P_(L, 1.03, (540, 900)); [q.f(kreis(x, 1080, 46, 40), MESS) for x in (280, 800)]; p = q.f([(130, 730), (950, 730), (900, 960), (800, 1070), (280, 1070), (180, 960)], (226, 226, 236)); q.in_(p, [(620, 700), (600, 1100), (1000, 1100), (1000, 700)], (152, 156, 186), False); q.s([(110, 734), (970, 734)], 42, EIS, False, False); [q.f(kreis(x, y, r, r * .8), (250, 250, 252)) for x, y, r in ((210, 706, 50), (300, 690, 62), (400, 704, 56), (690, 704, 58), (790, 690, 64), (880, 708, 50), (500, 716, 48), (600, 716, 50))]; [rauch_(L, x, 620, 10, 1.05, .6, (222, 210, 214)) for x in (250, 850)]; return L
def s41():      # er denkt an die Insel
    L = polarn(41, 1.15, k=.4); e = P_(L, 1.0, (400, 1000), wipp(.01, 1.5)); shack(e, form(370, 700, .9), "offen", "ernst", 12, mantel=(66, 76, 122)); q = P_(L, 1.04, (770, 380), auf_(.25)); [q.f(kreis(x, y, r), PAPIER) for x, y, r in ((560, 560, 20), (600, 510, 30))]; sprech(q, 470, 130, 1020, 480, 700, 470, PAPIER); [q.f(z_, c, False) for z_, c in (([(530, 420), (620, 270), (680, 330), (760, 200), (850, 320), (910, 290), (970, 420)], (92, 96, 142)), ([(760, 200), (800, 260), (760, 280), (722, 262)], EIS), ([(620, 270), (646, 300), (618, 312), (596, 310)], EIS))]; [stehmann(q, x, 446, .22, i, "jubelt") for i, x in enumerate((590, 660, 730, 800, 870))]; return L
def s42():      # dreimal los
    L = see(42, 1.2, y=420); w = P_(L, .2); wolke(w, 220, 260, 1.5, (190, 204, 238)); woge(L, 820, (60, 84, 156), .6, 1.0, 0, 40); rauch_(L, 440, 480, -90, .95, 1.2); e = P_(L, 1.0, (540, 800), lambda t: (80 * t - 90, 10 * math.sin(t * 2), 1, .03 * math.sin(t * 1.8), 1)); dampfer(e, form(480, 850, 1.12)); woge(L, 970, PETROL, 1.06, 1.3, 1, 40); q = P_(L, 1.1, (850, 300), auf_(.15)); q.text((800, 290), "3 ×", FB(270), PAPIER); return L
def s43():      # Eis versperrt den Weg
    L = grau(43, 1.25); wasser_(L, 760, (50, 66, 126), 4, .5); w = P_(L, .8); [w.f([(x - b, 1000), (x - b * .9, 1000 - h * .7), (x - b * .2, 1000 - h), (x + b * .5, 1000 - h * .84), (x + b, 1000)], mal(EIS, k), False) for x, b, h, k in ((700, 160, 420, .86), (900, 190, 560, 1.0), (1060, 170, 480, .9), (560, 110, 220, .96))]; [w.f([(x, 1000 - h), (x + b * .7, 1000 - h * .84), (x + b, 1000), (x + b * .2, 1000)], EIS2, False) for x, b, h in ((668, 190, 420), (862, 230, 560))]; e = P_(L, 1.0, (260, 900), lambda t: (30 * math.sin(min(1.57, t * 3)) - 20, 6 * math.sin(t * 2), 1, -.03 * math.sin(t * 2), 1)); dampfer(e, form(230, 930, .66)); v = P_(L, 1.04); [scholle(v, x, y, r, i, .4, 1.0, 40) for i, (x, y, r) in enumerate(((120, 1080, 150), (420, 1060, 140), (720, 1070, 170), (1000, 1080, 160)))]
    [kreuz(P_(L, 1.1, (x, 250), auf_(.2 + i * .5, .15)), x, 250, 78, ROT_, 36) for i, x in enumerate((300, 540, 780))]; return L
def s44():      # Fahrrinne beim vierten Versuch
    L = [grund((64, 92, 168), (28, 38, 92), 44, .3)]; r = np.random.default_rng(6)
    for v in (-1, 1): e = P_(L, .8, (540, 640), lambda t, v=v: (v * 90 * weich(t / 2) - v * 40, 0, 1, 0, 1)); [scholle(e, 540 + v * (290 + 210 * (i % 2)), 120 + i * 125, r.uniform(130, 170), i + 20 + v, .8) for i in range(9)]
    b = P_(L, 1.0, (540, 800), lambda t: (0, 190 - 190 * t, 1, .03 * math.sin(t * 3), 1)); f = form(540, 800, .95); [b.s([(540 + v * 20, 930), (540 + v * 70, 1060), (540 + v * 130, 1200)], 13, EIS) for v in (-1, 1)]; b.f(f(sp([(0, -230), (52, -140), (66, 0), (60, 150), (0, 170)])), (44, 46, 74)); b.f(f(sp([(0, -190), (36, -120), (48, 0), (42, 130), (0, 146)])), (206, 150, 100)); b.f(f([(-34, -40), (34, -40), (34, 80), (-34, 80)]), PAPIER, False); b.f(f(kreis(0, 20, 26)), OCKER); b.f(f(kreis(0, 20, 16)), SCHWARZ); q = P_(L, 1.1, (540, 220), auf_(.4)); schild(q, form(540, 200), "4. Versuch", 260, 68, 96); return L
def s45():      # viereinhalb Monate
    L = rot(45, 1.0, k=.5); M_ = ("April", "Mai", "Juni", "Juli", "August")
    for i, m in enumerate(M_): e = P_(L, 1.0 + .03 * i, (540, 500), lambda t, i=i: (0, 0, 1, 0, 1) if i == 4 else (900 * weich((t - .12 - (i) * .3) / .28), -200 * weich((t - .12 - i * .3) / .28), 1, .9 * weich((t - .12 - i * .3) / .28), 1)); d = (i - 2) * 6; L.pop(); L.insert(2, e); e.f([(216 + d, 276), (876 + d, 276), (876 + d, 936), (216 + d, 936)], (80, 46, 70), False); e.f([(204 + d, 262), (864 + d, 262), (864 + d, 922), (204 + d, 922)], PAPIER, False); e.f([(204 + d, 262), (864 + d, 262), (864 + d, 452), (204 + d, 452)], ROT_ if i < 4 else (70, 100, 170), False); e.text((534 + d, 350), m, FB(134), PAPIER); [e.f([(250 + d + c * 84, 500 + q * 92), (310 + d + c * 84, 500 + q * 92), (310 + d + c * 84, 560 + q * 92), (250 + d + c * 84, 560 + q * 92)], (218, 200, 180), False) for q in range(4) for c in range(7)]; (i == 4) and e.s([(250 + d + 84 * 1 + 30 + 52 * math.cos(a), 500 + 3 * 92 + 30 + 52 * math.sin(a)) for a in np.linspace(0, 6.5, 30)], 13, ROT_, False, False)
    return L
def s46():      # Blick durchs Fernglas, er zählt
    L = tag(46, .95); insel(L, .95, 760); wasser_(L, 740, (60, 84, 150), 4, .5); strand(L, 830, .95)
    for i in range(8): x = 200 + i * 98; e = P_(L, .9, (x, 940), auf_(.25 + i * .3, .15)); stehmann(e, x, 960 + (i % 2) * 26, .52, i, "jubelt"); e.f(kreis(x, 596 + (i % 2) * 26, 42), PAPIER); e.text((x, 592 + (i % 2) * 26), str(i + 1), FB(70), ROT_)
    m = P_(L, 1.2, (540, 720), lambda t: (18 * math.sin(t * 1.3), 8 * math.sin(t * 1.9), 1.06, 0, 1)); i_ = Image.new("L", m.im.size, 255); d = ImageDraw.Draw(i_); [d.ellipse([(cx - 400) * 2, 330 * 2, (cx + 400) * 2, 1130 * 2], fill=0) for cx in (400, 680)]; m.im.paste((12, 12, 26, 255), (0, 0), i_); return L
def s47():      # alle da
    L = rot(47, 1.3, y=500, k=.8); strahlen(L, 540, 620, (252, 206, 140), .15); insel(L, .8, 820); strand(L, 800, .95); reihe(L, 900, 6, .6, .8, 90, 990, "jubelt", False, 2, lambda t: (0, -22 * abs(math.sin(t * 6 + 1)), 1, 0, 1)); reihe(L, 1080, 5, .88, 1.0, 120, 960, "jubelt", False, 0, lambda t: (0, -30 * abs(math.sin(t * 6)), 1, 0, 1)); return L
def s48():      # Gruppenbild: 28 von 28
    L = holz(48, 1.2); e = P_(L, .9, (540, 620), wipp(.006, 1.4)); e.f([(96, 200), (984, 200), (984, 1010), (96, 1010)], TINTE, False); e.f([(104, 208), (976, 208), (976, 1002), (104, 1002)], MESS, False); e.f([(140, 244), (940, 244), (940, 966), (140, 966)], (226, 196, 158), False); f = form(540, 0, 1.0)
    for r_ in range(4): mannschaft(e, form(540, 470 + r_ * 128, 1.0), [(i - 3) * 106 + (r_ % 2) * 24 - 12 for i in range(7)], 1.0, r_ * 2 + 1)
    kasten(e, 140, 850, 940, 966, (150, 92, 78)); schild(P_(L, 1.06, (540, 910), auf_(.9)), form(540, 920), "28 von 28", 250, 66, 104); return L
def wrack(e, f): endurance(e, f, False, bruch=True)
def tief(s=49, h=1.0): L = [grund(mal((30, 62, 118), h), mal((8, 12, 36), h), s, .3)]; return L
def s49():      # das Wrack im Scheinwerfer
    L = tief(49, 1.3); b = P_(L, .6); b.f([(-80, 930), (200, 890), (600, 910), (900, 880), (1160, 920), (1160, 2000), (-80, 2000)], (70, 78, 110)); e = P_(L, .9, (440, 860), lambda t: (-16 * t, 0, 1, 0, 1)); wrack(e, form(440, 850, .76, False, .05)); l = E(.95, True); l.strahl([(840, 360), (880, 390), (700, 960), (160, 900)], (200, 220, 255), .9, 30); L.append(l); t_ = P_(L, 1.05, (880, 300), lambda t: (-16 * t, 14 * math.sin(t * 1.4), 1, .03 * math.sin(t), 1)); f = form(880, 320, .9); t_.s([(880, 250), (900, 60), (960, -80)], 9, OCKER, True, False); p = t_.f(f([(-140, -70), (130, -70), (140, 40), (-150, 40)]), (240, 180, 70)); t_.f(f([(-120, 40), (120, 40), (120, 84), (-120, 84)]), (70, 76, 100), False); t_.f(f(kreis(-96, -14, 42)), TINTE); t_.f(f(kreis(-96, -14, 28)), (190, 222, 255)); [t_.f(f(kreis(x, 62, 17)), (255, 250, 220)) for x in (-90, -40)]; t_.s(f([(120, -20), (176, -50)]), 16, TINTE, False, False); t_.f(f(kreis(182, -50, 12, 50)), TINTE); monat_ = P_(L, 1.1, (300, 250), auf_(.9)); schild(monat_, form(330, 250), "2022", 150, 70, 120); return L
def s50():      # drei Kilometer tief
    L = [grund((88, 128, 200), (4, 6, 24), 50, .2)]; h = P_(L, .3); kasten(h, -80, -80, 1160, 250, (200, 212, 236)); s_ = P_(L, .8); wellen(s_, 250, (88, 128, 200, 0), 2); e = P_(L, 1.0, (540, 250), lambda t: (0, 5 * math.sin(t * 2), 1, 0, 1)); dampfer(e, form(380, 220, .42)); z = P_(L, 1.0, (720, 260), lambda t: (0, 0, 1, 0, 1)); z.s([(740, 270), (740, 1030)], 13, PAPIER, False, False); [z.s([(706, y), (774, y)], 11, PAPIER, False, False) for y in (270, 523, 776, 1030)]; [z.text((860, y), t, FB(64), PAPIER) for y, t in ((523, "1 km"), (776, "2 km"), (1030, "3 km"))]; w = P_(L, 1.0); w.f([(-80, 1080), (300, 1060), (700, 1086), (1160, 1060), (1160, 2000), (-80, 2000)], (62, 68, 104)); wrack(w, form(380, 1050, .42)); q = P_(L, 1.1, (740, 300), lambda t: (0, 760 * weich(t / 1.1), 1, 0, 1)); q.f(kreis(740, 270, 30), ROT_); schein_(L, 380, 980, 260, .5, 1.02, (170, 190, 255)); return L
def s51():      # der Name am Heck
    L = tief(51, 1.35); e = P_(L, 1.0, (540, 620)); p = e.f([(100, 330), (540, 290), (980, 330), (950, 620), (820, 900), (540, 1060), (260, 900), (130, 620)], (62, 56, 74)); [e.in_(p, [(0, y), (540, y - 18), (1080, y), (1080, y + 9), (540, y - 9), (0, y + 9)], (34, 30, 48), False) for y in range(380, 1060, 74)]; e.s([(90, 330), (540, 290), (990, 330)], 34, (126, 104, 84), True, False); f = form(540, 0)
    e.text((540, 530), "ENDURANCE", FB(112), (240, 206, 130)); a = [(540 + r * math.sin(i * .6283), 760 - r * math.cos(i * .6283)) for i, r in ((k, 112 if k % 2 == 0 else 46) for k in range(10))]; e.f(a, (240, 206, 130), False)
    for x, y, c in ((150, 400, (236, 220, 214)), (930, 400, (230, 150, 140)), (300, 870, (230, 150, 140)), (800, 840, (236, 220, 214))): e.s([(x, y + 46), (x, y)], 24, mal(c, .7), False, False); [e.s([(x, y), (x + 54 * math.cos(q), y + 54 * math.sin(q))], 10, c) for q in np.linspace(3.3, 6.1, 9)]
    l = E(1.02, True, weg=lambda t: (-420 + 420 * weich(t / 1.2), 0, 1, 0, 1)); l.schein(540, 600, 620, (200, 214, 255), .55); L.append(l); return L
def s52():      # Hand in Hand
    L = ocker(52, 1.05, k=.8); strahlen(L, 540, 560, (246, 200, 120), .08)
    a = P_(L, 1.0, (540, 560), lambda t: (-120 * (1 - weich(t / .35)), 0, 1, .012 * math.sin(t * 7), 1)); b = P_(L, 1.02, (540, 560), lambda t: (120 * (1 - weich(t / .35)), 0, 1, .012 * math.sin(t * 7), 1))
    arm(b, [(1160, 820), (880, 700), (690, 600)], 190, ROST); b.f([(700, 490), (560, 470), (440, 520), (420, 590), (470, 660), (600, 690), (740, 690)], HM["s"]); arm(a, [(-80, 820), (200, 700), (390, 600)], 190, (70, 100, 170)); a.f([(370, 500), (500, 450), (640, 490), (690, 560), (650, 650), (500, 690), (350, 690)], SCHWARZ); a.f([(374, 508), (500, 460), (632, 498), (678, 560), (642, 642), (500, 680), (356, 680)], HM["h"]); [finger(a, [(560, 530 + i * 42), (700 - abs(i - 1) * 10, 540 + i * 40)], 40, HM["h"]) for i in range(4)]; finger(a, [(430, 520), (520, 440), (600, 410)], 48, HM["h"]); finger(b, [(470, 560), (420, 590)], 34, HM["s"]); return L
def s53():      # Heimfahrt in die Sonne
    L = rot(53, 1.35, y=500, k=.9); strahlen(L, 540, 560, (255, 214, 150), .06); a = P_(L, .2); sonne(a, 540, 560, 190, (255, 222, 140)); woge(L, 760, (150, 100, 140), .5, .9, 0, 40, 340); b = P_(L, 1.0, (540, 800), lambda t: (14 * t - 20, 14 * math.sin(t * 1.6), 1, .05 * math.sin(t * 1.3), 1)); caird(b, form(530, 850, 1.1)); woge(L, 960, (84, 66, 124), 1.05, 1.1, 1, 44); return L


PLAN = [("s01", None, "regen", "hart"), ("s02", "soll achtundzwanzig", "", "schlag"), ("s03", "Im ersten Teil", "schnee", "blende"), ("s04", "im Eis der", "", "hart"), ("s05", "Seine Leute sitzen", "schnee", "hart"), ("s06", "Deshalb steigt er", "", "hart"), ("s07", "mit fünf Männern", "", "hart"), ("s08", "Sie wollen nach", "staub", "blende"), ("s09", "Dort gibt es", "", "hart"), ("s10", "und dort gibt", "schnee", "hart"), ("s11", "Bis dahin sind", "", "hart"),
        ("s12", "Die erste Hürde", "", "schlag"), ("s13", "Verfehlen sie sie", "", "hart"), ("s14", "Kapitän Worsley", "", "hart"), ("s15", "den Weg nach", "gold", "hart"), ("s16", "die er fast", "", "hart"), ("s17", "Er nennt das", "staub", "tinte"),
        ("s18", "Die zweite Hürde", "regen", "schlag"), ("s19", "Eines Nachts hält", "schnee", "hart"), ("s20", "einen hellen Streifen", "", "hart"), ("s21", "Es ist der", "", "schlag"), ("s22", "Was dann passiert", "regen", "hart"), ("s23", "Wir spürten", "regen", "hart"), ("s24", "und nach vorn", "regen", "schlag"), ("s25", "wie ein Korken", "", "hart"), ("s26", "Das Boot ist", "regen", "hart"), ("s27", "Sie schöpfen um", "regen", "hart"), ("s28", "Und nach siebzehn", "", "hart"), ("s29", "landen sie wirklich", "gold", "blende"),
        ("s30", "Leider auf der", "", "hart"), ("s31", "Das ist die dritte", "schnee", "schlag"), ("s32", "Zwischen ihnen und", "", "hart"), ("s33", "die noch nie", "schnee", "hart"), ("s34", "Shackleton geht", "schnee", "hart"), ("s35", "Sie laufen sechsunddreißig", "", "hart"), ("s36", "weil sie Angst", "schnee", "hart"), ("s37", "Als sie an", "", "hart"), ("s38", "sehen sie zum", "", "schlag"), ("s39", "Worsley schreibt", "staub", "hart"),
        ("s40", "Shackleton könnte sich", "", "blende"), ("s41", "Aber er denkt", "schnee", "hart"), ("s42", "Dreimal fährt er", "", "hart"), ("s43", "und dreimal versperrt", "schnee", "schlag"), ("s44", "Erst beim vierten", "", "hart"), ("s45", "nach viereinhalb Monaten", "", "hart"), ("s46", "Noch vom Boot", "", "tinte"), ("s47", "Es sind alle", "gold", "schlag"), ("s48", "Von den achtundzwanzig", "staub", "blende"), ("s49", "Und das Schiff", "staub", "tinte"), ("s50", "drei Kilometer tief", "", "hart"), ("s51", "Der Name am", "staub", "hart"), ("s52", "Schick das jemandem", "gold", "blende"), ("s53", "in jeder Lage", "gold", "hart")]
ZITATE = [("Ein heiteres Ratespiel", "Ratespiel", "Kapitän Frank Worsley", "über das Navigieren im Sturm"), ("Wir spürten", "Brandung", "Ernest Shackleton", "über die Riesenwelle"), ("Ein schreckliches Trio", "Vogelscheuchen", "Kapitän Frank Worsley", "über die drei Ankömmlinge")]
TITEL = ("s03", [("SHACKLETON", 170, "GARABD.TTF", 100, 8, False), ("TEIL 2: DAS RETTUNGSBOOT", 266, "GARABD.TTF", 54, 5, False)]); SCHLUSS = [("Alle 28", 150, "GARAIT.TTF", 96, 0, False), ("KAMEN NACH HAUSE", 258, "GARABD.TTF", 70, 6, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"neunzehnhundertsechzehn": "1916", "achtundzwanzig": "28", "dreizehnhundert": "1300", "sechsunddreißig": "36", "zweitausendzweiundzwanzig": "2022"}; STICH = (1.02, 1.0, 1.04)
