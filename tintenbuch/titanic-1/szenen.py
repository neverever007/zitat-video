"""Titanic, Teil 1: Mitternachtsblau, Messing, Lampengelb und Schornsteinocker. Eigene Figuren: Jack Phillips, Kapitän Smith, Funker der Californian, Frederick Fleet, Thomas Andrews; Titanic von der Seite, von vorn und von oben, Californian, Eisberg, Funkgerät, Mastkorb. Karten und Bauplan sind vereinfacht."""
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
EIS, EIS2, EIS3, EIS4 = (206, 228, 240), (126, 166, 204), (56, 90, 142), (22, 40, 82)
LODEN, OCKER, BRAUN, ROST, MOOS = (52, 70, 112), (216, 146, 70), (96, 58, 44), (190, 82, 52), (92, 112, 80)
BEIN2, KALT = (156, 148, 124), (232, 184, 154)
WOLLE, SEGEL = (238, 230, 210), (240, 226, 190)
MESS, BUFF, LAMPE, MAHA, RUMPF = (224, 170, 82), (222, 142, 66), (255, 216, 124), (120, 56, 42), (26, 28, 42)
TIEF, MEER, NAVY, FLASCHE, ROT_ = (12, 26, 62), (28, 66, 118), (38, 52, 98), (36, 92, 80), (206, 54, 44)
WEISS = (240, 236, 226)
nachts = lambda s=3, h=1.0, **a: neu((24, 44, 104), (10, 20, 52), s, h, **dict(dict(c=(120, 170, 240), k=.3), **a))
tags = lambda s=5, h=1.0, **a: neu((120, 176, 214), (214, 214, 196), s, h, **dict(dict(c=(255, 246, 214), k=.35), **a))
messing = lambda s=7, h=1.0, **a: neu((232, 178, 96), (150, 84, 48), s, h, **a)
mahag = lambda s=9, h=1.0, **a: neu((150, 74, 52), (56, 26, 30), s, h, **dict(dict(c=(255, 200, 120)), **a))
flasch = lambda s=11, h=1.0, **a: neu((54, 124, 106), (18, 52, 54), s, h, **dict(dict(c=(230, 250, 210), k=.35), **a))
blaup = lambda s=13, h=1.0, **a: neu((36, 84, 150), (20, 46, 98), s, h, **dict(dict(c=(150, 200, 255), k=.3), **a))
grell = lambda s=15, h=1.0, **a: neu((196, 62, 44), (84, 20, 30), s, h, **dict(dict(c=(255, 170, 100), k=.5), **a))
HS = dict(h=(240, 200, 172), s=(178, 120, 102), t=(48, 32, 42), l=(164, 80, 74), b=(48, 34, 32))
HM = dict(h=(232, 184, 154), s=(168, 108, 92), t=(50, 32, 40), l=(150, 72, 66), b=(70, 50, 42))
HF = dict(h=(244, 208, 184), s=(190, 130, 116), t=(66, 40, 52), l=(190, 62, 66), b=(84, 54, 42))
JACKEN = ((44, 60, 100), (122, 62, 50), (58, 92, 86), (104, 84, 116), (70, 74, 92), (152, 106, 62)); MUETZEN = ((70, 92, 140), ROST, (196, 176, 136), FLASCHE, (150, 60, 56), OCKER); BAERTE = ((66, 46, 38), (150, 84, 44), (34, 30, 36), (120, 96, 70), (90, 60, 44), (176, 132, 78))


# ── Aus früheren Folgen übernommen ──
def wellen(e, y, c=(38, 100, 134), seed=1, h=(150, 210, 220)): kasten(e, -80, y, 1160, 2000, c); r = np.random.default_rng(seed); [e.s([(x, yy), (x + 40, yy - 12), (x + 80, yy), (x + 120, yy - 10)], 8, h) for x, yy in ((r.uniform(-20, 1000), y + 24 + i * 26) for i in range(14))]
def wolke(e, x, y, s=1.0, c=WEISS): [e.f(kreis(x + a * s, y + b * s, r * s, r * .72 * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 80), (70, 4, 66), (0, 24, 90))]
def scholle(e, x, y, r, seed=1, b=.62, k=1.0, dick=22):
    """Eisscholle schräg von oben"""
    q = np.random.default_rng(seed); P = [(x + r * q.uniform(.86, 1.06) * math.cos(a), y + r * b * q.uniform(.86, 1.06) * math.sin(a)) for a in np.arange(9) * .698 + q.uniform(0, .5)]
    e.f([(a, c + dick) for a, c in P], mal(EIS3, k), False); p = e.f(P, mal(EIS, k), False); e.in_(p, [(x + r * .2, y - r), (x + r * .4, y + r), (x + 2 * r, y + r), (x + 2 * r, y - r)], mal(EIS2, k * 1.18), False); [e.s([(x + r * u, y + r * b * v), (x + r * (u + .16), y + r * b * (v - .06)), (x + r * (u + .3), y + r * b * v)], 6, mal(EIS2, k)) for u, v in ((-.6, -.1), (-.3, .4), (.1, -.4))]
def wasser_(L, y, c=MEER, seed=1, t=.5, h=(120, 190, 186)): e = P_(L, t, (540, y), lambda t: (14 * math.sin(t * .9), 5 * math.sin(t * 1.7), 1, 0, 1)); wellen(e, y, c, seed, h); return e
def woge(L, y, c, tiefe, w=1.0, ph=0.0, h=46, l=300, schaum=True):
    """Bewegte Wellenreihe"""
    e = P_(L, tiefe, (540, y), lambda t: (60 * math.sin(t * w + ph), 22 * math.sin(t * w * 1.4 + ph), 1, .012 * math.sin(t * w + ph), 1)); X_ = np.arange(-260, 1360, 20); Y = y - h * np.abs(np.sin(X_ * math.pi / l + ph)) ** 1.6
    e.f([(a, b) for a, b in zip(X_, Y)] + [(1360, 2000), (-260, 2000)], c, False)
    if schaum: e.s([(a, b) for a, b in zip(X_, Y)], 11, EIS, False, False); [e.s([(x, y + 40 + (i % 3) * 46), (x + 60, y + 24 + (i % 3) * 46), (x + 130, y + 44 + (i % 3) * 46)], 8, mal(c, 1.6)) for i, x in enumerate(range(-200, 1240, 170))]
    return e
def boot(e, f, leute=6, segel=False, name=None):
    """Rettungsboot von der Seite, 460 breit"""
    s = f.s
    if segel: e.s(f([(20, -40), (20, -360)]), 13 * s, BRAUN, False, False); q = e.f(f([(30, -350), (190, -90), (30, -80)]), SEGEL, False); e.f(f([(8, -330), (8, -80), (-150, -90)]), mal(SEGEL, .8), False)
    for i in range(leute): x = -150 + i * 300 / max(1, leute - 1); c = JACKEN[i % 6]; e.f(f([(x - 34, 0), (x - 32, -56), (x - 14, -76), (x + 14, -76), (x + 32, -56), (x + 34, 0)]), c); e.f(f(kreis(x, -98, 22, 25)), KALT); e.f(f([(x - 24, -100), (x - 20, -128), (x, -136), (x + 20, -128), (x + 24, -100)]), MUETZEN[i % 6]); e.s(f([(x - 14, -82), (x, -76), (x + 14, -82)]), 9 * s, BAERTE[i % 6])
    p = e.f(f([(-250, -50), (-210, 40), (-150, 66), (150, 66), (210, 40), (256, -62), (130, -32), (-130, -30)]), (228, 218, 190)); e.in_(p, f([(-300, 20), (300, 20), (300, 100), (-300, 100)]), (150, 140, 124), False); e.s(f([(-246, -42), (-130, -20), (130, -22), (250, -52)]), 13 * s, BRAUN, True, False); e.s(f([(-226, 6), (0, 22), (226, 2)]), 5 * s, (120, 104, 90))
def bart(e, f, c, seite=1, mund="ernst", voll=True):
    s = f.s; b = e.f(f([(-114, 6), (-96, 60), (-62, 92), (-28, 80), (0, 88), (28, 80), (62, 92), (96, 60), (114, 6), (120, 110), (88, 196), (40, 232), (0, 242), (-40, 232), (-88, 196), (-120, 110)]), c); e.in_(b, f([(seite * 36, 0), (seite * 46, 300), (seite * 300, 300), (seite * 300, 0)]), mal(c, .55)); [e.s(f([(x, 150 + abs(x) * -.2), (x * 1.05, 215 - abs(x) * .4)]), 6 * s, mal(c, 1.5)) for x in (-80, -52, -24, 6, 34)]
    if mund == "froh": q = e.f(f([(-46, 104), (0, 116), (46, 104), (30, 138), (0, 148), (-30, 138)]), (50, 14, 20)); e.in_(q, f([(-60, 90), (60, 90), (40, 124), (-40, 124)]), (246, 240, 226), False)
    elif mund == "auf": e.f(f(kreis(0, 128, 24, 24)), (50, 14, 20))
    elif mund == "schmerz": e.s(f([(-38, 138), (0, 114), (38, 138)]), 12 * s, SCHWARZ)
    else: e.s(f([(-36, 122), (0, 118), (36, 122)]), 11 * s, SCHWARZ)
def muetze(e, f, c, seite=1):
    p = e.f(f([(-126, -72), (-138, -150), (-98, -232), (0, -264), (98, -232), (138, -150), (126, -72), (0, -96)]), c); e.in_(p, f([(seite * 40, -300), (seite * 60, 0), (seite * 300, 0), (seite * 300, -300)]), mal(c, .58), False); [e.s(f([(x * .3, -258), (x, -180), (x * 1.05, -110)]), 6 * f.s, mal(c, .6)) for x in (-90, -46, 0, 46, 90)]
    q = e.f(f([(-136, -124), (0, -148), (136, -124), (136, -66), (0, -92), (-136, -66)]), mal(c, 1.2), False); [e.s(f([(x, -132 + abs(x) * .16), (x, -84 + abs(x) * .16)]), 5 * f.s, mal(c, .7), False, False) for x in range(-120, 121, 24)]


# ── Schiff, Meer, Eis ──
def sterne(L, n=90, seed=2, y1=760): e = P_(L, .08); r = np.random.default_rng(seed); [e.f(kreis(r.uniform(10, 1070), y1 * r.uniform(0, 1), r.choice([2.6, 3.4, 5.0]), n=8), (226, 234, 250)) for _ in range(n)]; [stern(e, r.uniform(20, 1060), r.uniform(20, y1 * .8), r.uniform(11, 17), (246, 240, 214)) for _ in range(7)]
def titanic(e, f, k=1.0, an=True, rauch=False):
    """Seitenansicht, Bug rechts, Wasserlinie y 60, rund 1060 breit, 490 hoch"""
    s = f.s; W1, W2, B, R_ = mal(WEISS, k), mal(WEISS, k * .68), mal(BUFF, k), mal(RUMPF, k); Lx = LAMPE if an else mal((60, 74, 104), k)
    for x, h in ((408, 500), (-410, 480)): e.s(f([(x, -90), (x - 22, -h)]), 9 * s, mal((150, 104, 66), k), False, False)
    for a, b in (((386, -500), (190, -392)), ((-432, -480), (-230, -392)), ((386, -500), (500, -110)), ((-432, -480), (-490, -90))): e.s(f([a, b]), 2.6 * s, mal((140, 140, 150), k), False, False)
    e.f(f([(376, -350), (408, -350), (404, -310), (382, -310)]), mal(MESS, k), False)
    for x in (-214, -82, 50, 182):
        p = e.f(f([(x - 30, -170), (x + 30, -170), (x + 12, -400), (x - 48, -400)]), B, False); e.in_(p, f([(x + 4, -170), (x + 60, -170), (x + 40, -410), (x - 14, -410)]), mal(B, .62), False); e.f(f([(x - 48, -400), (x + 12, -400), (x + 17, -344), (x - 43, -344)]), SCHWARZ, False)
    for x0, x1, y0, y1 in ((-340, 316, -140, -80), (-300, 276, -186, -140), (210, 272, -226, -186)): p = e.f(f([(x0, y0), (x1, y0), (x1 + 6, y1), (x0 - 6, y1)]), W1, False); e.in_(p, f([(-600, y1 - 14), (600, y1 - 14), (600, y1 + 9), (-600, y1 + 9)]), W2, False)
    for x in range(-290, 260, 50): e.f(f([(x, -200), (x + 34, -200), (x + 28, -184), (x + 6, -184)]), W2, False)
    [e.f(f([(x, -124), (x + 13, -124), (x + 13, -104), (x, -104)]), Lx, False) for x in range(-326, 306, 27)]; [e.f(f([(x, -174), (x + 12, -174), (x + 12, -156), (x, -156)]), Lx, False) for x in range(-286, 262, 27)]; e.f(f([(222, -216), (262, -216), (262, -200), (222, -200)]), Lx, False)
    p = e.f(f([(-532, -92), (-500, -86), (-300, -80), (0, -78), (300, -82), (440, -98), (536, -118), (500, 60), (-462, 60), (-500, 6)]), R_, False); e.s(f([(-528, -84), (-300, -70), (0, -68), (300, -72), (530, -106)]), 7 * s, mal(MESS, k), True, False); e.in_(p, f([(-600, 42), (600, 42), (600, 70), (-600, 70)]), mal((150, 44, 40), k), False); e.rillen(p, .0, 26 * s, 4 * s, mal((84, 90, 120), k), 0, .5, 4)
    [e.f(f(kreis(x, y, 4.6, n=10)), Lx) for y in (-44, -12) for x in range(-450, 460, 29) if (x * 7 + y) % 5]
def qualm(L, x, y, s=1.0, c=(52, 56, 78), t=.5, n=5, v=-1):
    """Rauchfahnen aus den Schornsteinen"""
    for i in range(n): w = P_(L, t, (x, y), lambda q, i=i: (v * 300 * ((q * .28 + i / n) % 1), -70 * ((q * .28 + i / n) % 1), .5 + 1.1 * ((q * .28 + i / n) % 1), 0, .8 * math.sin(math.pi * ((q * .28 + i / n) % 1)))); wolke(w, x, y, s * .62, c)
class Spiegel:
    def __init__(self, f, y): self.f, self.y, self.s = f, y, f.s
    def __call__(self, p): q = self.f(p); q[:, 1] = 2 * self.y - q[:, 1]; return q
def glatt(L, y, c=TIEF, t=.5, glanz=(70, 104, 160), n=26, seed=3): e = P_(L, t, (540, y)); kasten(e, -80, y, 1160, 2000, c); kasten(e, -80, y, 1160, y + 5, glanz); r = np.random.default_rng(seed); [e.s([(x, yy), (x + l, yy)], 3.4, mal(glanz, .75), False) for x, yy, l in ((r.uniform(-40, 1000), y + 14 + r.uniform(0, 1) ** 1.4 * 420, r.uniform(50, 190)) for _ in range(n))]; return e
def berg(e, x, y, b, h, k=1.0):
    """Eisberg mit Graten"""
    q = lambda p, c: e.f([(x + a * b, y - d * h) for a, d in p], mal(c, k), False)
    p = q([(-1, 0), (-.9, .22), (-.66, .34), (-.56, .62), (-.34, .74), (-.16, 1), (.08, .86), (.2, .92), (.42, .6), (.62, .5), (.74, .24), (1, 0)], EIS); q([(-.16, 1), (.08, .86), (.2, .92), (.42, .6), (.62, .5), (.74, .24), (1, 0), (.1, 0), (-.04, .36), (.06, .58)], EIS2); q([(.2, .92), (.42, .6), (.62, .5), (.74, .24), (1, 0), (.5, 0), (.34, .34)], EIS3); q([(-.56, .62), (-.34, .74), (-.42, .4), (-.6, 0), (-.78, 0), (-.66, .34)], EIS2)
    e.rillen(p, 1.1, 46 * h / 500, 7 * h / 500, mal(EIS3, k), 0, .5, 4); e.s([(x - .16 * b, y - h), (x + .06 * b, y - .58 * h), (x - .04 * b, y - .36 * h), (x + .1 * b, y)], 7, mal(WEISS, k), False)
def bug(e, f, k=1.0):
    """Die Titanic von vorn, Kiel bei y 330, Mastspitze -900"""
    s = f.s; W1, W2, B = mal(WEISS, k), mal(WEISS, k * .66), mal(BUFF, k)
    p = e.f(f([(-88, -380), (88, -380), (80, -720), (-80, -720)]), B, False); e.in_(p, f([(24, -380), (100, -380), (100, -740), (20, -740)]), mal(B, .6), False); e.f(f([(-80, -720), (80, -720), (82, -640), (-82, -640)]), SCHWARZ, False)
    for a, b, y0, y1 in ((-236, 236, -330, -230), (-196, 196, -410, -330), (-270, 270, -424, -396)): q = e.f(f([(a, y0), (b, y0), (b, y1), (a, y1)]), W1, False); e.in_(q, f([(70, y0 - 9), (400, y0 - 9), (400, y1 + 9), (70, y1 + 9)]), W2, False)
    [e.f(f([(x, -386), (x + 26, -386), (x + 26, -352), (x, -352)]), LAMPE, False) for x in range(-180, 170, 38)]; [e.f(f([(x, -308), (x + 20, -308), (x + 20, -280), (x, -280)]), LAMPE, False) for x in range(-212, 200, 50)]
    p = e.f(f([(-290, -258), (-150, -268), (0, -300), (150, -268), (290, -258), (232, -60), (140, 130), (52, 330), (-52, 330), (-140, 130), (-232, -60)]), mal((34, 38, 58), k), False); e.in_(p, f([(0, -310), (400, -310), (400, 340), (0, 340)]), mal((14, 16, 28), k), False); e.in_(p, f([(-300, 250), (300, 250), (300, 340), (-300, 340)]), mal((140, 42, 40), k), False)
    e.s(f([(-290, -250), (-150, -256), (0, -288), (150, -256), (290, -250)]), 10 * s, mal(MESS, k), False, False); e.s(f([(0, -296), (0, 330)]), 11 * s, mal((110, 124, 160), k), False, False); e.rillen(p, .0, 40 * s, 6 * s, mal((92, 104, 140), k), 0, .4, 6)
    for v in (-1, 1): e.s(f([(v * 150, -150), (v * 150, -70)]), 13 * s, mal((120, 126, 140), k), False, False); e.s(f([(v * 150 - 34, -96), (v * 150, -66), (v * 150 + 34, -96)]), 13 * s, mal((120, 126, 140), k))
    e.s(f([(0, -290), (0, -900)]), 16 * s, mal((150, 100, 62), k), False, False); [e.s(f([(0, -860), (v * 230, -410)]), 4 * s, mal((130, 130, 140), k), False, False) for v in (-1, 1)]; e.f(f([(-40, -640), (40, -640), (30, -570), (-30, -570)]), mal(MESS, k), False); e.f(f(kreis(0, -760, 11)), LAMPE)
def gischt(L, x, y, s=1.0, t=1.02): e = P_(L, t, (x, y), lambda q: (0, 0, 1 + .05 * math.sin(q * 6), 0, 1)); [e.f([(x, y - 40 * s), (x + v * 130 * s, y - 84 * s), (x + v * 300 * s, y - 20 * s), (x + v * 380 * s, y + 20 * s), (x, y + 34 * s)], EIS) for v in (-1, 1)]; [e.f(kreis(x + v * a * s, y + b * s, r * s), WEISS) for v in (-1, 1) for a, b, r in ((150, -96, 15), (210, -80, 20), (280, -44, 16), (110, -60, 24))]
def dampfer(e, f, k=1.0, c=(66, 42, 48), sch=(196, 96, 70), masten=(-330, -170, 190, 340)):
    """Frachtdampfer mit einem Schornstein, Bug rechts, Wasserlinie 60"""
    s = f.s; [e.s(f([(x, -60), (x, -400)]), 11 * s, mal((130, 90, 60), k), False, False) for x in masten]; [e.s(f([(a, -390), (b, -390)]), 2.6 * s, mal((140, 140, 150), k), False, False) for a, b in zip(masten, masten[1:])]
    p = e.f(f([(-40, -130), (40, -130), (34, -330), (-46, -330)]), mal(sch, k), False); e.f(f([(-46, -330), (34, -330), (36, -276), (-44, -276)]), SCHWARZ, False); e.f(f([(-130, -150), (130, -150), (136, -66), (-136, -66)]), mal(WEISS, k), False); [e.f(f([(x, -126), (x + 22, -126), (x + 22, -98), (x, -98)]), LAMPE, False) for x in range(-112, 110, 42)]
    p = e.f(f([(-440, -84), (-300, -66), (300, -66), (460, -104), (420, 60), (-390, 60)]), mal(c, k), False); e.in_(p, f([(-600, 30), (600, 30), (600, 70), (-600, 70)]), mal((140, 50, 44), k), False); e.s(f([(-436, -74), (-300, -56), (300, -56), (456, -92)]), 8 * s, mal(WEISS, k), True, False)
def funkw(L, x, y, n=4, r=520, c=LAMPE, von=-.6, bis=.6, v=.7, w=13, t=.95, zu=False):
    """Funkwellen: Bögen, die nach außen laufen (zu: auf den Punkt zu)"""
    g = r / min(r, 500 if von == "beide" else 340); r = r / g
    for i in range(n):
        e = P_(L, t, (x, y), lambda q, i=i: (0, 0, .12 + (g - .12) * ((1 - (q * v + i / n) % 1) if zu else (q * v + i / n) % 1), 0, math.sin(math.pi * ((q * v + i / n) % 1)) ** .6))
        for m in ((0, math.pi) if von == "beide" else (0,)): a, b = (-.6, .6) if von == "beide" else (von, bis); e.s([(x + r * math.cos(m + q), y + r * math.sin(m + q)) for q in np.linspace(a, b, 18)], w * 1.7, c)
def uhrb(L, x, y, r, h, m, rand=MESS, sek=True):
    e = P_(L, 1.0, (x, y)); e.f(kreis(x + 10, y + 14, r * 1.14, n=44), SCHWARZ); e.f(kreis(x, y, r * 1.14, n=44), rand); e.f(kreis(x, y, r * 1.03, n=44), mal(rand, .55)); e.f(kreis(x, y, r, n=44), CREM_)
    for i in range(12): a = i * math.pi / 6; u = .74 if i % 3 == 0 else .82; e.s([(x + r * u * math.sin(a), y - r * u * math.cos(a)), (x + r * .93 * math.sin(a), y - r * .93 * math.cos(a))], r * (.055 if i % 3 == 0 else .03), TINTE, False, False)
    for a, l, w in (((h % 12 + m / 60) * math.pi / 6, .5, .085), (m * math.pi / 30, .78, .055)): e.s([(x - r * .12 * math.sin(a), y + r * .12 * math.cos(a)), (x + r * l * math.sin(a), y - r * l * math.cos(a))], r * w, TINTE, False, False)
    if sek: z = P_(L, 1.0, (x, y), lambda t: (0, 0, 1, int(t * 2) * math.pi / 30, 1)); z.s([(x, y + r * .2), (x, y - r * .84)], r * .025, ROT_, False, False); z.f(kreis(x, y, r * .06), ROT_)
CREM_ = (244, 234, 208)
def plak(L, t, y=190, g=92, t0=.1, b=None, col=TINTE, d=-.015): e = P_(L, 1.12, (540, y), auf_(t0)); schild(e, form(540, y, 1.0, False, d), t, b or .255 * g * len(t) + 46, 72, g, col)
def telegramm(e, f, t="EIS", kopf_="Funkspruch", c=CREM_, nr=None):
    """Funkspruchformular 420 x 300"""
    e.f(f([(-202, -140), (222, -140), (222, 162), (-202, 162)]), (30, 24, 40), False); p = e.f(f([(-212, -150), (212, -150), (212, 150), (-212, 150)]), c, False); e.f(f([(-212, -150), (212, -150), (212, -92), (-212, -92)]), MEER, False); ft(e, f, 0, -122, kopf_, 44, CREM_); ft(e, f, 0, -10, t, 116, ROT_); [e.s(f([(-170, y), (170 - (y - 70) * 2, y)]), 6 * f.s, (150, 136, 120), False, False) for y in (76, 108)]
def haken(e, x, y, r, c=(64, 156, 96)): [e.s([(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)], w, k, False, False) for w, k in ((r * .5, SCHWARZ), (r * .36, c))]
def taste(L, x, y, s=1.0, druck=True):
    """Morsetaste, der Hebel geht auf und ab"""
    f = form(x, y, s); e = P_(L, .96); p = e.f(f([(-340, 110), (340, 110), (370, 190), (-370, 190)]), MAHA, False); e.f(f([(-340, 90), (340, 90), (340, 116), (-340, 116)]), mal(MAHA, 1.6), False); [e.f(f([(a, 20), (a + 50, 20), (a + 56, 92), (a - 6, 92)]), mal(MESS, .8), False) for a in (-30, 230)]; e.f(f([(-250, 60), (-190, 60), (-190, 92), (-250, 92)]), MESS, False)
    an = lambda t: 1 if (t * 5.5) % 4 < 1 or 1.6 < (t * 5.5) % 4 < 3.1 else 0
    h = P_(L, 1.0, f([(-5, 30)])[0], (lambda t: (0, 0, 1, -.085 * an(t), 1)) if druck else None); h.s(f([(-250, 14), (270, 14)]), 30 * s, MESS, False, False); h.s(f([(-250, 6), (270, 6)]), 8 * s, mal(MESS, 1.3), False, False); h.f(f(kreis(-5, 20, 26)), mal(MESS, .6)); h.f(f([(-246, 2), (-206, 2), (-204, -40), (-250, -40)]), SCHWARZ, False); h.f(f(kreis(-228, -52, 74, 26)), (48, 40, 52)); h.f(f(kreis(-240, -60, 40, 9)), (110, 100, 116)); return h, f, an
def draht(e, x0, y0, x1, y1): e.s([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 40), (x1, y1)], 7, SCHWARZ, True, False)
def geraet(e, f, k=1.0):
    """Funkgerät: Holzkasten mit Anzeigen, Spule und Messingkugeln, 400 x 420"""
    s = f.s; p = e.f(f([(-200, -210), (200, -210), (200, 210), (-200, 210)]), mal(MAHA, 1.15 * k), False); e.in_(p, f([(120, -300), (300, -300), (300, 300), (150, 300)]), mal(MAHA, .6 * k), False); e.s(f([(-200, -210), (200, -210), (200, 210), (-200, 210), (-200, -210)]), 10 * s, mal(MESS, k), False, False)
    for x in (-96, 84): e.f(f(kreis(x, -110, 70)), mal(MESS, k)); e.f(f(kreis(x, -110, 58)), mal(CREM_, k)); [e.s(f([(x + 42 * math.sin(a), -110 - 42 * math.cos(a)), (x + 52 * math.sin(a), -110 - 52 * math.cos(a))]), 5 * s, TINTE, False, False) for a in np.linspace(-1.6, 1.6, 7)]; e.s(f([(x, -100), (x + (26 if x > 0 else -20), -148)]), 7 * s, ROT_, False, False)
    e.f(f([(-150, 20), (150, 20), (150, 90), (-150, 90)]), mal((196, 104, 58), k), False); [e.s(f([(x, 18), (x, 92)]), 5 * s, mal((96, 46, 32), k), False, False) for x in range(-136, 150, 20)]; [(e.s(f([(v * 110, 190), (v * 110, 150), (v * 34, 150)]), 12 * s, mal(MESS, k), False, False), e.f(f(kreis(v * 30, 150, 20)), mal(MESS, 1.15 * k))) for v in (-1, 1)]


# ── Menschen ──
def uniform(e, f, c=NAVY, seite=1, knoepfe=True):
    s = f.s; gewand(e, f, c, seite, WEISS); e.f(f([(-60, 196), (60, 196), (36, 420), (0, 470), (-36, 420)]), WEISS, False); [e.f(f([(v * 62, 186), (v * 160, 226), (v * 132, 400), (v * 26, 600), (v * 14, 440)]), mal(c, 1.4 if v != seite else .7), False) for v in (-1, 1)]; e.f(f([(-24, 240), (24, 240), (30, 430), (0, 470), (-30, 430)]), SCHWARZ, False); [e.f(f([(v * 4, 232), (v * 78, 180), (v * 88, 214), (v * 30, 270)]), WEISS, False) for v in (-1, 1)]
    knoepfe and [e.f(f(kreis(v * 92, y, 15)), MESS) for v in (-1, 1) for y in (620, 720, 820)]
def scheitel(e, f, c, seite=1):
    s = f.s; [e.f(f([(v * 126, -120), (v * 106, -64), (v * 108, 0), (v * 126, -6), (v * 138, -60)]), c) for v in (-1, 1)]; p = e.f(f([(-124, -50), (-140, -130), (-100, -206), (-30, -226), (40, -222), (106, -198), (140, -130), (124, -50), (108, -112), (70, -138), (0, -150), (-56, -172), (-84, -120)]), c); e.rillen(p, .4, 20 * s, 6 * s, mal(c, 1.9), 0, .6, 5); e.s(f([(-60, -172), (-52, -214)]), 7 * s, HS["s"], False, False)
def hoerer(e, f): s = f.s; e.s(f([(-134, 0), (-140, -110), (-90, -214), (0, -250), (90, -214), (140, -110), (134, 0)]), 26 * s, SCHWARZ, True, False); e.s(f([(-134, 0), (-140, -110), (-90, -214), (0, -250), (90, -214), (140, -110), (134, 0)]), 13 * s, MESS, True, False); [(e.f(f(kreis(v * 136, 0, 34, 56)), SCHWARZ), e.f(f(kreis(v * 140, 0, 22, 44)), (92, 66, 56))) for v in (-1, 1)]
def phillips(e, f, augen="offen", mund="ernst", blickx=0, seite=1, hoer=True, koerper=True):
    """Jack Phillips: jung, dunkler Seitenscheitel, dunkelblaue Uniform mit Messingknöpfen"""
    if koerper: hals(e, f, HS); uniform(e, f, NAVY, seite)
    kopf(e, f, HS, seite, augen, mund, blickx, 1.0); scheitel(e, f, (58, 38, 34), seite); hoer and hoerer(e, f)
def evans(e, f, augen="offen", mund="ernst", blickx=0, seite=1, hoer=True):
    """Funker der Californian: rotblond, Weste über dem Hemd"""
    hals(e, f, HM); gewand(e, f, WEISS, seite, WEISS); [e.f(f([(v * 90, 250), (v * 190, 300), (v * 220, 900), (v * 216, 1400), (0, 1400), (0, 560)]), mal(FLASCHE, 1.2 if v != seite else .7), False) for v in (-1, 1)]; [e.f(f(kreis(0, y, 12)), MESS) for y in (620, 710, 800)]; e.f(f([(-22, 236), (22, 236), (28, 480), (0, 540), (-28, 480)]), ROST, False)
    kopf(e, f, HM, seite, augen, mund, blickx, 1.06); c = (186, 104, 54); p = e.f(f([(-132, -20), (-150, -120), (-104, -204), (-20, -236), (70, -222), (134, -160), (136, -20), (112, -98), (60, -140), (20, -112), (-30, -146), (-80, -106)]), c); e.rillen(p, 1.1, 22 * f.s, 6 * f.s, mal(c, 1.5), 0, .5, 5); hoer and hoerer(e, f)
def smith(e, f, augen="offen", mund="ernst", blickx=0, seite=1):
    """Kapitän Smith: weißer Vollbart, Mütze mit Goldlaub"""
    uniform(e, f, (30, 38, 70), seite); kopf(e, f, HM, seite, augen, mund, blickx, 1.05); bart(e, f, (226, 222, 212), seite, mund); [e.f(f([(v * 120, -70), (v * 104, -50), (v * 104, 24), (v * 118, 20)]), (214, 210, 202) if v != seite else (110, 108, 112)) for v in (-1, 1)]
    p = e.f(f([(-134, -110), (-186, -196), (-150, -254), (0, -276), (150, -254), (186, -196), (134, -110)]), WEISS); e.in_(p, f([(seite * 50, -300), (seite * 50, 0), (seite * 300, 0), (seite * 300, -300)]), mal(WEISS, .64), False); e.f(f([(-138, -170), (138, -170), (134, -100), (-134, -100)]), (30, 38, 70), False); e.f(f([(-138, -112), (0, -90), (138, -112), (116, -62), (0, -40), (-116, -62)]), SCHWARZ); e.s(f([(-96, -82), (0, -60), (96, -82)]), 9 * f.s, MESS); e.f(f(kreis(0, -142, 26, 28)), MESS); e.f(f(kreis(0, -142, 13, 15)), ROT_)
def matrose(e, f, i=0, augen="offen", mund="ernst", blickx=0, seite=1, lang=1400):
    """Ausguck: 0 = Fleet (glatt, blaue Strickmütze), 1 = Lee (Schnurrbart)"""
    hals(e, f, HM); gewand(e, f, (44, 58, 96) if not i else (86, 74, 88), seite, WOLLE, lang); c = ((196, 74, 54), (206, 176, 120))[i]; e.f(f([(-104, 176), (0, 226), (104, 176), (128, 246), (0, 318), (-128, 246)]), c); e.s(f([(-110, 226), (0, 286), (110, 226)]), 7 * f.s, mal(c, .6)); kopf(e, f, HM, seite, augen, mund, blickx, 1.0); [e.f(f([(v * 124, -100), (v * 102, -60), (v * 104, 10), (v * 126, 4)]), (84, 54, 42)) for v in (-1, 1)]
    if i: [e.f(f([(0, 74), (v * 40, 70), (v * 84, 104), (v * 92, 120), (v * 40, 106), (0, 98)]), (96, 62, 44)) for v in (-1, 1)]
    muetze(e, f, ((66, 96, 158), (130, 62, 54))[i], seite)
def andrews(e, f, augen="offen", mund="ernst", blickx=0, seite=1): hals(e, f, HS); uniform(e, f, (104, 84, 70), seite, False); kopf(e, f, HS, seite, augen, mund, blickx, 1.04); scheitel(e, f, (120, 78, 50), seite)
def dame(e, f, augen="offen", mund="froh", blickx=0, seite=1, hut_=True):
    s = f.s; h = (136, 74, 46); e.f(f([(-120, -130), (-166, -30), (-140, 70), (140, 70), (166, -30), (120, -130)]), h); e.f(f([(-50, 120), (50, 120), (62, 240), (-62, 240)]), HF["s"], False); gewand(e, f, (150, 54, 76), seite, CREM_); e.f(f([(-58, 176), (58, 176), (66, 236), (-66, 236)]), CREM_, False); [e.f(f(kreis(130 * math.sin(a), 250 + 150 * math.cos(a), 13)), WEISS) for a in np.linspace(-1.35, 1.35, 13)]
    kopf(e, f, HF, seite, augen, mund, blickx, .96); e.f(f([(-120, -40), (-126, -140), (0, -196), (126, -140), (120, -40), (76, -118), (0, -136), (-76, -118)]), h)
    if hut_: p = e.f(f([(-280, -140), (-160, -190), (0, -204), (160, -190), (280, -140), (150, -112), (0, -126), (-150, -112)]), (74, 52, 104)); e.f(f([(-120, -180), (-106, -280), (0, -310), (106, -280), (120, -180), (0, -196)]), (96, 70, 130)); [e.f(f([(60, -200), (110 + a, -330 - b), (160 + a, -350 - b), (150 + a, -280 - b), (96, -190)]), c) for a, b, c in ((70, -30, mal(WEISS, .8)), (0, 10, WEISS))]; e.f(f(kreis(70, -214, 30)), ROT_)
def herr(e, f, augen="offen", mund="froh", blickx=0, seite=1):
    hals(e, f, HM); uniform(e, f, (40, 36, 48), seite, False); e.f(f([(-60, 232), (0, 252), (60, 232), (60, 284), (0, 266), (-60, 284)]), WEISS); kopf(e, f, HM, seite, augen, mund, blickx, 1.06); [e.f(f([(0, 72), (v * 40, 68), (v * 90, 92), (v * 120, 74), (v * 84, 116), (v * 36, 102), (0, 96)]), (110, 84, 66)) for v in (-1, 1)]; [e.f(f([(v * 126, -110), (v * 106, -64), (v * 108, 10), (v * 130, 4)]), (110, 84, 66)) for v in (-1, 1)]
    p = e.f(f([(-112, -120), (-122, -360), (122, -360), (112, -120)]), (34, 32, 44), False); e.in_(p, f([(-90, -400), (-60, -400), (-56, -100), (-86, -100)]), (104, 100, 124), False); e.f(f([(-114, -180), (114, -180), (112, -130), (-112, -130)]), (120, 40, 48), False); e.f(f([(-184, -128), (0, -150), (184, -128), (150, -98), (0, -110), (-150, -98)]), (34, 32, 44))
def reisend(e, x, y, s, i):
    """Passagier als kleine Figur, Füße bei y, rund 400 hoch"""
    f = form(x, y, s); c = ((150, 54, 76), (44, 60, 100), (58, 92, 86), (122, 84, 56), (96, 70, 130), (70, 74, 92), (190, 130, 70))[i % 7]; fr = i % 3 == 1; h = ((70, 46, 38), (150, 90, 50), (40, 32, 36), (196, 150, 84))[i % 4]
    p = e.f(f([(-34, -290), (-72, -262), (-66, -140), (-96 if fr else -62, 0), (96 if fr else 62, 0), (66, -140), (72, -262), (34, -290)]), c); e.in_(p, f([(22, -400), (26, 20), (200, 20), (200, -400)]), mal(c, .6), False); e.f(f(kreis(0, -330, 42, 48)), HM["h"]); [e.f(f(kreis(v * 16, -332, 6)), SCHWARZ) for v in (-1, 1)]; e.s(f([(-14, -306), (0, -302), (14, -306)]), 5 * s, SCHWARZ)
    e.f(f([(-46, -326), (-44, -372), (0, -390), (44, -372), (46, -326), (26, -356), (-26, -356)]), h)
    if fr: e.f(f([(-86, -362), (0, -384), (86, -362), (0, -350)]), mal(c, 1.35)); e.f(f([(-38, -368), (-30, -410), (30, -410), (38, -368)]), mal(c, 1.35))
    elif i % 2: e.f(f([(-62, -362), (62, -362), (50, -348), (-50, -348)]), (40, 36, 48)); e.f(f([(-40, -360), (-36, -404), (36, -404), (40, -360)]), (40, 36, 48))
    else: e.f(f([(-50, -350), (-46, -390), (30, -396), (66, -352)]), mal(c, .75))


# ── Orte ──
def funkraum(L, s=1, k=1.0, uhr=True):
    L += flasch(s, 1.05 * k); w = P_(L, .3); [w.s([(x, -40), (x, 1500)], 8, mal((28, 76, 68), k), False, False) for x in range(40, 1100, 125)]; kasten(w, -80, 640, 1160, 660, mal(MAHA, 1.2 * k))
    if uhr: w.f(kreis(860, 250, 84), mal(MESS, k)); w.f(kreis(860, 250, 70), mal(CREM_, k)); w.s([(860, 250), (860, 200)], 9, TINTE, False, False); w.s([(860, 250), (822, 268)], 10, TINTE, False, False)
def tisch(L, y=900, t=1.02, c=MAHA): e = P_(L, t); kasten(e, -80, y, 1160, 2000, c); kasten(e, -80, y, 1160, y + 18, mal(c, 1.55)); [e.s([(x, y + 50 + i * 60), (x + 260, y + 44 + i * 60)], 5, mal(c, .6)) for i, x in enumerate((60, 500, 240, 760))]; return e
def korb(L, y=760, s=1.0, weg=None, kl=0, augen=("offen", "offen"), mund=("ernst", "ernst"), blick=(0, 0), t=1.0):
    """Mastkorb mit zwei Männern, Glocke darüber"""
    m = P_(L, t * .96, (540, 1200), weg); m.s([(540, -60), (540, 1900)], 76 * s, (118, 76, 50), False, False); m.s([(524, -60), (524, 1900)], 18 * s, (176, 122, 80), False, False); [m.s([(540, 60), (540 + v * 620, 1700)], 7, (110, 112, 126), False, False) for v in (-1, 1)]
    g = P_(L, t * .97, (540, y - 470 * s), (lambda q: (0, 0, 1, .3 * math.sin(q * 14), 1)) if kl else weg); glocke_(g, form(540, y - 470 * s, .5 * s))
    e = P_(L, t, (540, 1200), weg); [matrose(e, form(540 + v * 142 * s, y - 120 * s, .68 * s), i, augen[i], mund[i], blick[i], 1, 540) for i, v in ((1, 1), (0, -1))]
    p = e.f([(540 - 330 * s, y + 90 * s), (540 + 330 * s, y + 90 * s), (540 + 270 * s, y + 470 * s), (540 - 270 * s, y + 470 * s)], (150, 96, 60), False); e.in_(p, [(640, 0), (1400, 0), (1400, 2000), (620, 2000)], (92, 56, 44), False); [e.s([(540 - (330 - 60 * u) * s, y + (90 + 380 * u) * s), (540 + (330 - 60 * u) * s, y + (90 + 380 * u) * s)], 9 if u else 26, (66, 40, 36) if u else MESS, False, False) for u in (0, .3, .6, .95)]; return e
def glocke_(e, f): s = f.s; e.s(f([(0, -210), (0, -130)]), 22 * s, SCHWARZ, False, False); e.f(f(kreis(0, 128, 34)), mal(MESS, .5)); p = e.f(f([(-40, -140), (40, -140), (92, -60), (104, 40), (150, 110), (-150, 110), (-104, 40), (-92, -60)]), MESS); e.in_(p, f([(30, -200), (50, 200), (300, 200), (300, -200)]), mal(MESS, .55), False); e.s(f([(-150, 104), (0, 116), (150, 104)]), 18 * s, mal(MESS, 1.25), True, False); e.s(f([(-60, -80), (-72, 30)]), 14 * s, (255, 236, 180))
def obenschiff(e, f):
    """Titanic von oben, Bug bei y -400, 180 breit"""
    s = f.s; p = e.f(f([(0, -420), (50, -330), (84, -180), (90, 60), (84, 300), (50, 400), (-50, 400), (-84, 300), (-90, 60), (-84, -180), (-50, -330)]), RUMPF); e.f(f([(0, -396), (40, -320), (70, -180), (76, 60), (70, 290), (40, 380), (-40, 380), (-70, 290), (-76, 60), (-70, -180), (-40, -320)]), (196, 142, 92)); e.f(f([(-56, -190), (56, -190), (56, 250), (-56, 250)]), WEISS, False); e.f(f([(-66, -214), (66, -214), (66, -184), (-66, -184)]), mal(WEISS, .8), False); [(e.f(f(kreis(0, y, 32, 42)), BUFF), e.f(f(kreis(0, y, 21, 29)), SCHWARZ)) for y in (-120, -14, 92, 198)]; [e.f(f(kreis(v * 66, y, 9, 24)), CREM_) for v in (-1, 1) for y in (-130, -70, 170, 230)]; e.s(f([(0, -330), (0, -270)]), 12 * s, BRAUN)
AMERIKA = [(-80, 120), (120, 150), (250, 230), (330, 300), (400, 340), (360, 400), (300, 420), (330, 460), (260, 500), (210, 560), (170, 640), (110, 720), (80, 830), (30, 900), (-80, 930)]
def atlantik(L, s=5):
    L += blaup(s, .95); e = P_(L, .6); [e.s([(x, y), (x + 34, y - 10), (x + 68, y), (x + 102, y - 9)], 6, (70, 124, 184)) for x, y in ((470, 300), (620, 420), (440, 620), (640, 780), (430, 900), (560, 250), (330, 800), (720, 560), (520, 1010))]
    for c, d in ((mal(TIEF, .9), 14), ((226, 186, 112), 0)): e.f([(x + d, y + d) for x, y in AMERIKA], c); e.f([(x + d, y + d) for x, y in ((850, 300), (884, 340), (874, 400), (916, 450), (930, 510), (850, 530), (880, 480), (852, 440), (866, 390), (836, 340))], c); e.f([(x + d, y + d) for x, y in ((780, 420), (826, 400), (836, 450), (796, 480), (768, 460))], c); e.f([(x + d, y + d) for x, y in ((1160, 480), (1010, 510), (960, 570), (880, 580), (930, 650), (920, 740), (820, 760), (820, 890), (910, 930), (1160, 900))], c)
    return e
def fleck(e, x, y, t, c=ROT_, dy=62, g=64): e.f(kreis(x, y, 22), SCHWARZ); e.f(kreis(x, y, 16), c); schild(e, form(x, y + dy, 1), t, .27 * g * len(t) + 20, 40, g)
def bauplan(L, voll=4, t0=.3, dt=.45, weg=None, rot=99, nummern=True):
    """Längsschnitt mit Abteilungen; die vorderen laufen voll"""
    e = P_(L, .9, (540, 640), weg); X0, X1, Y0, Y1 = 60, 1020, 520, 800; pts = [(70, Y0), (1030, Y0 - 24), (990, Y1), (110, Y1), (70, Y1 - 90)]; w = (206, 226, 246)
    for x in (300, 430, 560, 690): e.f([(x, 400), (x + 50, 400), (x + 62, Y0), (x + 2, Y0)], (72, 120, 186), False); e.s([(x, 400), (x + 50, 400), (x + 62, Y0), (x + 2, Y0), (x, 400)], 6, w, False, False)
    e.f([(220, 462), (840, 462), (840, Y0), (220, Y0)], (60, 106, 172), False); e.s([(220, Y0), (220, 462), (840, 462), (840, Y0)], 6, w, False, False); e.f(pts, (30, 64, 122), False); xs = [110 + i * 83 for i in range(11)]
    for i in range(voll): a, b = xs[-1 - i] - 3, (xs[-1 - i] + 83 if i else 1008); c = ROT_ if i >= rot else (84, 176, 232); q = P_(L, .9, (540, 640), (lambda t, i=i: (*(weg(t) if weg else (0, 0, 1, 0, 1))[:4], weich((t - t0 - i * dt) / .25)))); q.f([(a, Y0 + 40), ((a + b) / 2, Y0 + 30), (b, Y0 + 40), (b if i else 984, Y1), (a, Y1)], c, False); nummern and q.text(((a + b) / 2, 655), str(i + 1), FB(92), WEISS)
    r = P_(L, .9, (540, 640), weg); r.s(pts + pts[:1], 9, w, False, False); [r.s([(x, Y0 + 10), (x, Y1)], 6, w, False, False) for x in xs]; return r


# ── Einstellungen ──
def s01():      # Schiff und Eisberg in der Nacht
    L = nachts(1, 1.35, x=300, y=600, k=.5); sterne(L, 110, 2, 800); qualm(L, 330, 560, .8, (44, 54, 92), .4); glatt(L, 850, TIEF); r = P_(L, .9, (300, 850), lambda t: (14 * t, 0, 1, 0, .28)); titanic(r, Spiegel(form(330, 806, .68), 850)); e = P_(L, .9, (300, 800), lambda t: (14 * t, 0, 1, 0, 1)); titanic(e, form(330, 806, .68)); schein_(L, 330, 720, 420, .5, .9); b = P_(L, 1.1, (960, 900), lambda t: (-6 * t, 0, 1 + .02 * t, 0, 1)); berg(b, 900, 960, 330, 720, 1.05); return L
def s02():      # mehr als fünf Funksprüche
    L = mahag(2, 1.05)
    for i, (x, y, d) in enumerate(((300, 330, -.12), (770, 300, .08), (330, 590, .06), (780, 580, -.07), (350, 850, -.05), (760, 850, .1))): e = P_(L, 1.0 + .02 * i, (x, y), lambda t, i=i: (0, -120 * (1 - weich((t - i * .32) / .2)), 1, 0, weich((t - i * .32) / .12))); telegramm(e, form(x, y, .95, False, d))
    return L
def s03():      # Kalenderblatt
    L = messing(3, 1.0); e = P_(L, 1.0, (540, 620), lambda t: (0, 0, 1, .012 * math.sin(t * 2), 1)); f = form(540, 620); e.f(f([(-300, -350), (330, -350), (330, 380), (-300, 380)]), (70, 36, 34), False); e.f(f([(-315, -365), (315, -365), (315, 365), (-315, 365)]), PAPIER, False); e.f(f([(-315, -365), (315, -365), (315, -190), (-315, -190)]), ROT_, False); ft(e, f, 0, -284, "April 1912", 116, PAPIER); ft(e, f, 0, 50, "14", 380, TINTE); ft(e, f, 0, 290, "Sonntag", 104, ROT_); [e.f(f(kreis(v * 180, -350, 20)), SCHWARZ) for v in (-1, 1)]; return L
def s04():      # das größte Schiff der Welt, Titel
    L = tags(4, 1.0, y=500); strahlen(L, 540, 640, (160, 200, 222), .04); [wolke(P_(L, .2, (x, y), lambda t, v=v: (v * 14 * t, 0, 1, 0, 1)), x, y, 1.5) for x, y, v in ((130, 420, 1), (960, 500, -1))]; wasser_(L, 800, (40, 96, 146), 4); e = P_(L, 1.0, (540, 800), lambda t: (0, 5 * math.sin(t * 1.5), .94 + .035 * t, 0, 1)); bug(e, form(540, 880, .55)); gischt(L, 540, 1050, .8); return L
def s05():      # Route
    L = []; e = atlantik(L); fleck(e, 905, 500, "England", MESS, -120); fleck(e, 300, 470, "New York", MESS, 90); q = [(870, 540), (760, 590), (600, 590), (470, 540), (330, 470)]; p = kurve(q, False)
    for i in range(14): a, b = p[int(i / 14 * (len(p) - 1))], p[int((i + .55) / 14 * (len(p) - 1))]; strich_ = P_(L, .62, tuple(a), lambda t, i=i: (0, 0, 1, 0, weich((t - .15 - i * .1) / .08))); strich_.s([tuple(a), tuple(b)], 15, ROT_, False, False)
    c = P_(L, .65, (540, 700), lambda t: (*(p[int(min(.62, t * .3) * (len(p) - 1))] - np.array([540, 720])), 1, 0, 1)); titanic(c, form(540, 700, .22, True)); return L
def s06():      # andere Schiffe melden Eis
    L = tags(6, .9); wasser_(L, 560, (46, 104, 152), 2, .3); wasser_(L, 860, (30, 78, 128), 6, .7)
    for x, y, s, c, sc, t0, v in ((260, 490, .38, (52, 56, 76), (196, 96, 70), .1, 1), (800, 660, .42, (70, 44, 48), (70, 110, 96), .7, -1), (440, 980, .64, (40, 62, 70), (222, 160, 80), 1.3, 1)): e = P_(L, y / 900, (x, y), lambda t, x=x: (0, 6 * math.sin(t * 2 + x), 1, .02 * math.sin(t * 1.6 + x), 1)); dampfer(e, form(x, y, s, v < 0), 1.0, c, sc); q = P_(L, 1.05, (x, y - 200 * s), auf_(t0)); w = 120; sprech(q, x - w, y - 450 * s - 120, x + w, y - 450 * s, x + 6, y - 350 * s); q.text((x, y - 450 * s - 64), "Eis!", FB(96), ROT_)
    return L
def s07():      # Kapitän
    L = tags(7, .95); w = P_(L, .3); [w.s([(x, -40), (x, 760)], 26, WEISS, False, False) for x in (60, 540, 1020)]; kasten(w, -80, 740, 1160, 780, WEISS); wasser_(L, 560, (46, 104, 152), 3, .1); e = P_(L, 1.0, (540, 1000), wipp(.01, 1.6)); smith(e, form(540, 640, 1.08), "offen", "ernst", 6); return L
def s08():      # Maschinentelegraf auf voller Kraft
    L = mahag(8, 1.1, k=.7); e = P_(L, 1.0, (540, 560)); e.f([(470, 820), (610, 820), (640, 1500), (440, 1500)], mal(MESS, .7), False); e.f(kreis(552, 574, 350, n=50), SCHWARZ); e.f(kreis(540, 560, 350, n=50), MESS); e.f(kreis(540, 560, 306, n=50), CREM_)
    for a, t, c in ((-1.32, "Halt", TINTE), (-.5, "Langsam", TINTE), (.46, "Halb", TINTE), (1.24, "Voll", ROT_)): X_, Y = 540 + 222 * math.sin(a), 560 - 222 * math.cos(a); e.text((X_, Y), t, FB(62 if len(t) > 5 else 80), c, dreh=-math.degrees(a) * .55); [e.s([(540 + r0 * math.sin(a + d), 560 - r0 * math.cos(a + d)) for r0 in (110, 300)], 5, (150, 124, 90), False, False) for d in (-.42,) if a > -1.2]
    e.f([(540, 560)] + [(540 + 302 * math.sin(a), 560 - 302 * math.cos(a)) for a in np.linspace(1.9, 4.38, 20)], (222, 200, 160), False); e.text((540, 730), "Tempo", FB(80), MAHA)
    z = P_(L, 1.02, (540, 560), lambda t: (0, 0, 1, .7 + .58 * weich(t / .35) + .02 * math.sin(t * 20), 1)); z.s([(540, 620), (540, 420)], 26, SCHWARZ, False, False); z.s([(540, 620), (540, 426)], 14, ROT_, False, False); z.f(kreis(540, 560, 40), MESS); return L
def s09():      # alle Dampfer fahren so
    L = messing(9, 1.05); strahlen(L, 540, 500, (246, 200, 124), .08)
    for i, (y, s, c, sc) in enumerate(((430, .5, (66, 42, 48), (196, 96, 70)), (660, .58, (40, 62, 70), (70, 110, 96)), (900, .68, (52, 56, 76), (222, 160, 80)))): woge(L, y + 40, mal((34, 84, 132), .8 + .15 * i), .6 + .15 * i, 1.4, i, 26, 240); e = P_(L, .62 + .15 * i, (300, y), lambda t, i=i: (110 * t - 40, 5 * math.sin(t * 5 + i), 1, .01 * math.sin(t * 6), 1)); dampfer(e, form(400 - 60 * i, y, s), 1, c, sc); qualm(L, 330 - 60 * i + 60, y - 250, .7, (92, 70, 70), .7, 3)
    woge(L, 1000, (28, 70, 116), 1.1, 1.5, 2, 30, 260); return L
def s10():      # Auge mit gespiegeltem Eisberg
    L = tags(10, .8); e = P_(L, 1.0, (540, 620)); e.f([(-100, 150), (1180, 150), (1180, 2000), (-100, 2000)], HM["h"], False); e.f([(40, 640), (250, 440), (540, 360), (830, 440), (1040, 640), (830, 800), (540, 860), (250, 800)], SCHWARZ); p = e.f([(76, 640), (270, 468), (540, 394), (810, 468), (1004, 640), (810, 776), (540, 828), (270, 776)], (246, 242, 232)); e.in_(p, kreis(540, 620, 214, n=40), SCHWARZ); e.in_(p, kreis(540, 620, 200, n=40), (70, 130, 176)); i = Ebene._x; e.f(kreis(540, 620, 150, n=40), (22, 44, 84)); [e.s([(540 + 156 * math.cos(a), 620 + 156 * math.sin(a)), (540 + 192 * math.cos(a), 620 + 192 * math.sin(a))], 7, (30, 74, 120)) for a in np.arange(0, 6.28, .26)]
    berg(P_(L, 1.02, (540, 660), lambda t: (0, 0, .7 + .12 * t, 0, 1)), 540, 690, 96, 140, 1.0); g = P_(L, 1.03); g.f(kreis(450, 530, 30), WEISS); g.s([(20, 320), (260, 210), (540, 170), (820, 210), (1060, 320)], 74, HM["b"]); [g.s([(x, y), (x + (x - 540) * .16, y - 70)], 15, SCHWARZ) for x, y in ((190, 510), (320, 430), (460, 386), (620, 386), (760, 430), (890, 510))]; [g.s([(200, y), (540, y + 60), (880, y)], 8, HM["s"]) for y in (880, 930)]; return L
def s11():      # Ausguck zeigt auf den Berg
    L = tags(11, .9); wasser_(L, 860, (40, 96, 146), 3, .3); berg(P_(L, .4), 850, 880, 190, 320, 1.0); e = P_(L, 1.0, (300, 1200), wipp(.012, 1.5)); e.s([(330, -60), (330, 1900)], 60, (118, 76, 50), False, False); matrose(e, form(330, 560, .76), 0, "offen", "froh", 9, 1, 540); arm(e, [(520, 800), (640, 710), (720, 620)], 92, (44, 58, 96)); finger(e, [(724, 616), (800, 560)], 40, HM["h"]); p = e.f([(40, 800), (620, 800), (560, 1180), (100, 1180)], (150, 96, 60), False); [e.s([(40 + 60 * u, 800 + 380 * u), (620 - 60 * u, 800 + 380 * u)], 9 if u else 26, (66, 40, 36) if u else MESS, False, False) for u in (0, .33, .66)]; return L
def s12():      # Funkraum
    L = []; funkraum(L, 12); e = P_(L, .8); geraet(e, form(230, 660, 1.0)); draht(e, 230, 450, 520, 60); schild(P_(L, 1.1, (540, 190), auf_(.9)), form(440, 180, 1, False, -.02), "Jack Phillips", 300, 62, 92); p = P_(L, .95, (650, 1000), wipp(.01, 2)); phillips(p, form(680, 560, .88), "offen", "ernst", -9); tisch(L, 900); k = P_(L, 1.05); telegramm(k, form(250, 960, .5, False, -.1), "Gruß"); return L
def s13():      # völlig überlastet
    L = []; funkraum(L, 13, .8, False); e = P_(L, 1.0, (540, 1000), wipp(.022, 1.5)); f = form(540, 620, 1.12); phillips(e, f, "eng", "schmerz", 0); [e.s(f([(v * 24, 30), (v * 52, 42), (v * 84, 28)]), 9 * f.s, (132, 92, 116)) for v in (-1, 1)]
    for i, (x, y) in enumerate(((410, 480), (690, 500))): d = P_(L, 1.02, (x, y), lambda t, i=i: (0, 170 * ((t * .6 + i * .5) % 1), 1, 0, math.sin(math.pi * ((t * .6 + i * .5) % 1)))); d.f([(x, y - 26), (x + 17, y + 8), (x, y + 24), (x - 17, y + 8)], (150, 206, 236))
    return L
def s14():      # Gerät kaputt
    L = grell(14, .8); e = P_(L, .95, (540, 640), lambda t: (5 * math.sin(t * 40) * (t < .5), 0, 1, 0, 1)); geraet(e, form(540, 640, 1.35), .95); qualm(L, 560, 420, 1.3, (70, 62, 74), 1.0, 5, .4); z = P_(L, 1.02, (540, 845), lambda t: (0, 0, 1 + .15 * math.sin(t * 31), .3 * math.sin(t * 17), 1 if math.sin(t * 23) > -.5 else 0)); [z.f([(540 + (r if i % 2 else 40) * math.cos(i * .5236), 845 + (r if i % 2 else 40) * math.sin(i * .5236)) for i in range(12)], c, False) for r, c in ((120, (255, 170, 60)), (70, (255, 246, 200)))]; schein_(L, 540, 845, 360, .8, 1.03); schild(P_(L, 1.1, (540, 230), auf_(.7)), form(540, 220, 1, False, -.05), "kaputt", 210, 72, 110, ROT_); return L
def s15():      # Stapel wächst
    L = []; funkraum(L, 15, .95); e = P_(L, .95, (540, 1000), wipp(.01, 2)); phillips(e, form(540, 540, .9), "gross", "ernst", 0); tisch(L, 930)
    for j, (x, n) in enumerate(((210, 13), (870, 15), (540, 4))):
        for i in range(n): y = 930 - i * 34; d = .05 * math.sin(i * 2.3 + j); b = P_(L, 1.04, (x, y), lambda t, i=i: (0, -260 * (1 - weich((t - i * .13) / .12)), 1, 0, 1 if t > i * .13 else 0)); g = form(x + 12 * math.sin(i * 1.7), y, 1, False, d); b.f(g([(-140, -18), (140, -18), (146, 18), (-146, 18)]), mal(CREM_, .55), False); b.f(g([(-140, -20), (140, -20), (140, 8), (-140, 8)]), CREM_ if i % 3 else (226, 196, 160), False); b.s(g([(-90, -6), (40, -6)]), 5, (120, 104, 96), False, False)
    return L
def s16():      # reiche Passagiere
    L = messing(16, 1.0); strahlen(L, 540, 560, (246, 200, 124), .05); e = P_(L, .95, (800, 1000), wipp(.012, 2.1, 1)); herr(e, form(780, 590, .84), "offen", "froh", -7); d = P_(L, 1.0, (330, 1000), wipp(.014, 2)); dame(d, form(330, 660, .88), "offen", "froh", 7); return L
def s17():      # Grüße nach Amerika: Freiheitsstatue
    L = messing(17, 1.0); strahlen(L, 700, 360, (246, 200, 124), .05); wasser_(L, 960, (46, 104, 152), 4, .4); e = P_(L, .8, (700, 900)); g, g2, g3 = (116, 184, 160), (56, 112, 108), (30, 66, 74); e.f([(560, 840), (880, 840), (930, 1000), (510, 1000)], (196, 172, 140), False); e.f([(720, 840), (880, 840), (930, 1000), (730, 1000)], (132, 108, 92), False)
    e.s([(660, 540), (590, 420), (570, 290)], 62, g3, True, False); e.s([(660, 540), (590, 420), (570, 290)], 48, g, True, False); p = e.f([(640, 520), (700, 480), (770, 490), (820, 540), (850, 840), (590, 840)], g, False); e.in_(p, [(740, 400), (750, 900), (900, 900), (900, 400)], g2, False); [e.s(q, 9, g3) for q in ([(650, 560), (720, 660), (760, 840)], [(680, 530), (640, 700), (640, 840)], [(800, 560), (760, 680), (700, 840)])]
    e.f([(776, 560), (876, 590), (846, 730), (752, 700)], g3, False); e.f([(786, 572), (864, 596), (838, 716), (764, 692)], (150, 206, 184), False)
    [e.f([(716 + 52 * math.sin(a - .13), 378 - 66 * math.cos(a - .13)), (716 + 160 * math.sin(a), 378 - 172 * math.cos(a)), (716 + 52 * math.sin(a + .13), 378 - 66 * math.cos(a + .13))], g3, False) for a in np.linspace(-1.3, 1.3, 7)]; e.f([(690, 430), (742, 430), (750, 510), (682, 510)], g2, False); p = e.f(kreis(716, 390, 60, 74), g); e.in_(p, [(736, 300), (744, 480), (820, 480), (820, 300)], g2, False); e.f([(654, 366), (662, 320), (716, 300), (770, 320), (778, 366), (716, 346)], g2); [e.s([(716 + v * 26 - 14, 388), (716 + v * 26 + 14, 388)], 9, SCHWARZ) for v in (-1, 1)]; e.s([(716, 390), (722, 416)], 6, g3); e.s([(698, 434), (716, 438), (734, 434)], 8, g3)
    e.f([(526, 290), (614, 290), (596, 236), (544, 236)], MESS, False); e.f([(540, 236), (536, 170), (560, 110), (582, 160), (602, 176), (600, 236)], (226, 84, 40)); e.f([(554, 232), (554, 190), (568, 156), (588, 196), (586, 232)], (255, 230, 140)); schein_(L, 570, 180, 240, .8, .85)
    for i in range(5): b = P_(L, 1.05, (540, 700), lambda t, i=i: (-660 + 780 * ((t * .42 + i / 5) % 1), -60 - 260 * math.sin(math.pi * ((t * .42 + i / 5) % 1)) + 60 * (i % 2), .9, -.3 + .5 * ((t * .42 + i / 5) % 1), min(1, 5 * (1 - (t * .42 + i / 5) % 1)))); umschlag(b, form(540, 700, .46))
    return L
def s18():      # Warnung genau vor dem Schiff
    L = blaup(18, 1.0); e = P_(L, .7); [e.s([(x, 120), (x, 1100)], 3, (78, 130, 190), False, False) for x in range(60, 1080, 120)]; [e.s([(0, y), (1080, y)], 3, (78, 130, 190), False, False) for y in range(160, 1100, 120)]
    r = P_(L, .8, (330, 560), lambda t: (0, 0, 1, 0, .8 + .2 * math.sin(t * 5))); r.f([(90, 300), (560, 300), (560, 820), (90, 820)], (200, 60, 50, 120), False); r.s([(90, 300), (560, 300), (560, 820), (90, 820), (90, 300)], 13, ROT_, False, False); b = P_(L, .85); [berg(b, x, y, w, w * 1.15, 1.0) for x, y, w in ((190, 460, 62), (330, 430, 50), (460, 500, 66), (240, 640, 72), (400, 690, 60), (170, 780, 46), (490, 790, 50))]; s_ = P_(L, 1.0, (860, 560), lambda t: (-34 * t, 0, 1, 0, 1)); obenschiff(s_, form(860, 560, .42, False, -math.pi / 2)); w = P_(L, .95); [w.s([(x, 560), (x - 40, 560)], 12, LAMPE, False, False) for x in (650, 590)]; schild(P_(L, 1.1, (320, 230), auf_(.5)), form(324, 226, 1), "Eis", 130, 60, 96, ROT_); return L
def s19():      # Brücke: nichts kommt an
    L = nachts(19, 1.2); sterne(L, 50, 7, 560); w = P_(L, .5); [w.s([(x, -40), (x, 620)], 30, MAHA, False, False) for x in (30, 380, 700, 1050)]; kasten(w, -80, 600, 1160, 2000, mal(MAHA, .9)); kasten(w, -80, 600, 1160, 622, MESS)
    r = P_(L, .95, (290, 760), lambda t: (0, 0, 1, .1 * math.sin(t * 1.1), 1)); X_, Y = 290, 760; [r.s([(X_, Y), (X_ + 262 * math.cos(a), Y + 262 * math.sin(a))], 26, (176, 110, 62), False, False) for a in np.arange(8) * .7854]; [r.s([(X_ + q * math.cos(a), Y + q * math.sin(a)) for a in np.linspace(0, 6.283, 40)], b, c, False, False) for q, b, c in ((190, 48, SCHWARZ), (190, 36, (150, 88, 52)), (190, 8, MESS))]; r.f(kreis(X_, Y, 46), MESS)
    b = P_(L, 1.0, (780, 560)); b.f([(580, 330), (980, 330), (980, 860), (580, 860)], (70, 40, 34), False); b.f([(600, 350), (960, 350), (960, 840), (600, 840)], (186, 136, 84), False); schild(b, form(780, 420, 1), "Eiswarnungen", 168, 42, 56); [b.s([(660, y), (900, y), (900, y + 130), (660, y + 130), (660, y)], 5, (130, 90, 56), False, False) for y in (500, 670)]; q = P_(L, 1.03, (780, 640), auf_(.7)); q.text((780, 640), "?", FB(330), ROT_); return L
def s20():      # kurz vor elf
    L = nachts(20, 1.15); sterne(L, 60, 4, 1000); uhrb(L, 540, 600, 300, 10, 55); plak(L, "kurz vor 23 Uhr", 185, 88, .3); return L
def s21():      # die Californian
    L = nachts(21, 1.3); sterne(L, 90, 9, 720); glatt(L, 820, TIEF); berg(P_(L, .4), 930, 826, 130, 170, .8); berg(P_(L, .4), 110, 826, 110, 120, .75); e = P_(L, 1.0, (500, 800)); dampfer(e, form(520, 800, .98), .95); schein_(L, 520, 690, 340, .5, .95); v = P_(L, 1.1); [v.f([(x - b, 930), (x - b * .4, 890), (x + b * .5, 882), (x + b, 926), (x, 960)], EIS if i % 2 else EIS2, False) for i, (x, b) in enumerate(((120, 130), (370, 100), (620, 130), (880, 120), (1040, 90)))]; plak(L, "Californian", 190, 108, .5); return L
def s22():      # steht im Eis, von oben
    L = nachts(22, 1.1); w = P_(L, .3); kasten(w, -80, -80, 1160, 2000, (18, 44, 88)); r = np.random.default_rng(5)
    for i, (x, y, q) in enumerate(((140, 220, 150), (430, 160, 120), (760, 190, 150), (1010, 330, 130), (110, 520, 150), (980, 640, 160), (160, 840, 160), (900, 930, 150), (420, 990, 150), (700, 1060, 120), (300, 400, 90), (800, 470, 100), (310, 680, 84), (760, 730, 90))): e = P_(L, .6 + .02 * i, (x, y), lambda t, i=i: (6 * math.sin(t * .8 + i), 5 * math.sin(t + i), 1, .02 * math.sin(t * .7 + i), 1)); scholle(e, x, y, q, i + 2, .8)
    f = form(540, 600, .78, False, .18); e = P_(L, 1.0); e.f(f([(0, -400), (70, -260), (88, 0), (80, 300), (40, 390), (-40, 390), (-80, 300), (-88, 0), (-70, -260)]), (66, 42, 48)); e.f(f([(0, -370), (56, -250), (72, 0), (64, 290), (30, 366), (-30, 366), (-64, 290), (-72, 0), (-56, -250)]), (176, 124, 82)); e.f(f([(-50, -90), (50, -90), (50, 110), (-50, 110)]), WEISS, False); e.f(f(kreis(0, 10, 34, 40)), (196, 96, 70)); e.f(f(kreis(0, 10, 22, 27)), SCHWARZ); [e.f(f(kreis(0, y, 13)), BRAUN) for y in (-280, -170, 180, 290)]; schild(P_(L, 1.1, (540, 210), auf_(.4)), form(540, 200, 1, False, -.03), "STOPP", 190, 66, 100, ROT_); return L
def s23():      # Funker der Californian sendet
    L = mahag(23, 1.0); funkw(L, 540, 560, 4, 640, LAMPE, "beide"); e = P_(L, 1.0, (540, 1000), wipp(.01, 2)); evans(e, form(540, 620, 1.0), "offen", "froh", 0); return L
def s24():      # ohrenbetäubend
    L = grell(24, .95); funkw(L, 540, 620, 5, 760, (255, 220, 120), "beide", v=1.5, w=18, zu=True); e = P_(L, 1.0, (540, 640), lambda t: (7 * math.sin(t * 46), 4 * math.sin(t * 39), 1, .03 * math.sin(t * 21), 1)); phillips(e, form(540, 620, 1.08), "gross", "schmerz", 0); [e.f([(540 + v * 176, 560), (540 + v * 330, 470), (540 + v * 290, 570), (540 + v * 400, 620), (540 + v * 290, 650), (540 + v * 330, 760), (540 + v * 176, 680)], LAMPE, False) for v in (-1, 1)]; return L
def s25():      # Hand auf der Morsetaste
    L = []; funkraum(L, 25, .7, False); tisch(L, 850, .9); h, f, an = taste(L, 620, 680, 1.15); q = f([(-228, -70)])[0]; e = P_(L, 1.05, q, lambda t: (0, 20 * an(t), 1, 0, 1)); arm(e, [(-60, 980), (60, 760), (200, 560)], 130, NAVY); e.f(kreis(236, 530, 78, 70), SCHWARZ); e.f(kreis(236, 530, 71, 63), HS["h"]); finger(e, [(250, 510), (330, 540), (q[0] + 10, q[1] - 8)], 38, HS["h"]); finger(e, [(240, 540), (300, 590), (q[0] - 46, q[1] + 4)], 38, HS["h"]); finger(e, [(226, 480), (300, 470), (370, 510)], 36, HS["h"]); z = P_(L, 1.06, f([(-220, 62)])[0], lambda t: (0, 0, 1.1, t * 9, an(t))); stern(z, *f([(-220, 62)])[0], 74, (255, 244, 190)); return L
def s26():      # Halt den Mund
    L = grell(26, 1.1); strahlen(L, 540, 560, (214, 84, 56), .3); e = P_(L, 1.0, (540, 700), lambda t: (5 * math.sin(t * 30) * max(0, 1 - t), 0, 1 + .05 * weich(t / .2), .012 * math.sin(t * 9), 1)); phillips(e, form(540, 500, 1.08), "eng", "auf", 0); return L
def s27():      # Station Cape Race
    L = nachts(27, 1.3); sterne(L, 70, 6, 760); glatt(L, 860, TIEF); funkw(L, 380, 250, 4, 520, LAMPE, math.pi - .7, math.pi + .7, .6, 11, .5); e = P_(L, .8); p = e.f([(200, 900), (250, 740), (330, 700), (420, 640), (700, 620), (1160, 600), (1160, 1500), (240, 1500)], (66, 84, 110), False); e.in_(p, [(240, 800), (600, 700), (1160, 680), (1160, 1500), (200, 1500)], (40, 54, 84), False); e.rillen(p, 1.3, 46, 9, (24, 34, 60), 0, .6, 3); [e.s([(380 + v * 70, 680), (380, 240)], 11, (190, 170, 150), False, False) for v in (-1, 0, 1)]; [e.s([(380 - w, y), (380 + w, y)], 7, (190, 170, 150), False, False) for w, y in ((52, 570), (36, 460), (18, 350))]; e.f(kreis(380, 236, 15), ROT_)
    e.f([(560, 500), (760, 500), (760, 640), (560, 650)], WEISS, False); e.f([(530, 506), (660, 410), (790, 506)], ROT_, False); [e.f([(x, 545), (x + 44, 545), (x + 44, 595), (x, 595)], LAMPE, False) for x in (590, 690)]; e.f([(880, 620), (980, 612), (964, 330), (896, 330)], WEISS, False); [e.f([(896 - (y - 330) * .055, y), (964 + (y - 330) * .055, y), (968 + (y - 330) * .055, y + 56), (892 - (y - 330) * .055, y + 56)], ROT_, False) for y in (390, 510)]; e.f([(890, 330), (970, 330), (970, 270), (890, 270)], LAMPE, False); e.f([(880, 274), (930, 220), (980, 274)], RUMPF, False); schein_(L, 930, 300, 330, .8, .85); plak(L, "Cape Race", 170, 84, .3); return L
def s28():      # hört noch zu
    L = mahag(28, .75); funkw(L, 540, 600, 3, 560, (210, 180, 130), "beide", v=.5, w=8, zu=True); e = P_(L, 1.0, (540, 1000), wipp(.014, 1.2)); evans(e, form(540, 620, 1.05), "eng", "ernst", 8); return L
def s29():      # Gerät aus
    L = mahag(29, .7); e = P_(L, .95, (540, 600)); e.f([(260, 280), (820, 280), (820, 900), (260, 900)], mal(MAHA, 1.2), False); e.s([(260, 280), (820, 280), (820, 900), (260, 900), (260, 280)], 14, MESS, False, False); e.text((540, 350), "Strom", FB(84), MESS); e.text((400, 500), "an", FB(92), CREM_); e.text((400, 800), "aus", FB(104), LAMPE); e.f([(570, 430), (690, 430), (690, 850), (570, 850)], SCHWARZ, False); [e.f(kreis(630, y, 26), mal(MESS, .8)) for y in (470, 810)]
    z = P_(L, 1.0, (630, 640), lambda t: (0, 250 * weich((t - .35) / .15), 1, 0, 1)); z.s([(630, 640), (630, 520)], 34, MESS, False, False); z.f(kreis(630, 510, 58), (48, 40, 52)); z.f(kreis(614, 494, 16), (130, 120, 134)); griff(z, 640, 515, -1, HM, mal(WEISS, .9), 1.15, 4); return L
def s30():      # schläft
    L = nachts(30, .95); w = P_(L, .5); kasten(w, -80, -80, 1160, 2000, (40, 52, 84)); [w.s([(x, -40), (x, 1400)], 7, (28, 38, 66), False, False) for x in range(30, 1100, 130)]; w.f(kreis(790, 340, 150, n=36), MESS); w.f(kreis(790, 340, 120, n=36), (16, 34, 84)); [w.f(kreis(x, y, 5), WEISS) for x, y in ((740, 300), (820, 270), (850, 370), (770, 400), (800, 330))]; w.f(kreis(300, 270, 15), MESS); g = form(300, 440, .8); hoerer(w, g)
    e = P_(L, 1.0, (400, 760), lambda t: (0, 4 * math.sin(t * 2), 1, 0, 1)); e.f([(60, 700), (160, 590), (420, 570), (560, 640), (560, 860), (60, 860)], WEISS); e.f([(480, 700), (1160, 690), (1160, 1500), (20, 1500), (20, 880), (300, 850)], FLASCHE); kopf(e, form(340, 700, .8, False, -1.0), HM, 1, "zu", "ernst", 0, 1.06); q = form(340, 700, .8, False, -1.0); c = (186, 104, 54); e.f(q([(-132, -20), (-150, -120), (-104, -204), (-20, -236), (70, -222), (134, -160), (136, -20), (112, -98), (60, -140), (20, -112), (-30, -146), (-80, -106)]), c); p = e.f([(440, 760), (700, 700), (1160, 690), (1160, 1500), (20, 1500), (20, 900), (260, 890)], FLASCHE); [e.s(a, 13, mal(FLASCHE, .6)) for a in ([(520, 800), (600, 980), (560, 1160)], [(820, 740), (880, 960), (840, 1160)])]; e.s([(24, 900), (262, 890), (442, 764), (700, 704)], 34, CREM_)
    for i in range(3): z = P_(L, 1.05, (520, 520), lambda t, i=i: (60 * ((t * .5 + i / 3) % 1), -160 * ((t * .5 + i / 3) % 1), .6 + .6 * ((t * .5 + i / 3) % 1), 0, math.sin(math.pi * ((t * .5 + i / 3) % 1)))); z.text((520, 520), "Z", FB(110), CREM_)
    return L
def s31():      # zwei Männer im Mastkorb
    L = nachts(31, 1.35); sterne(L, 130, 11, 1300); korb(L, 720, 1.0, wipp(.008, 1.1), 0, ("offen", "eng"), ("ernst", "ernst"), (-5, 6))
    for i, x in enumerate((420, 720)): h = P_(L, 1.05, (x, 690), lambda t, i=i: (-60 * ((t * .5 + i * .5) % 1), -50 * ((t * .5 + i * .5) % 1), .5 + .8 * ((t * .5 + i * .5) % 1), 0, .5 * math.sin(math.pi * ((t * .5 + i * .5) % 1)))); wolke(h, x - 30, 690, .55, (200, 214, 236))
    return L
def s32():      # kein Fernglas
    L = nachts(32, 1.3); sterne(L, 50, 3, 1000); e = P_(L, 1.0, (540, 600), lambda t: (0, 0, 1, .03 * math.sin(t * 2), 1))
    for v in (-1, 1): f = form(540 + v * 150, 610, 1.15, v < 0, 0); p = e.f(f([(-62, -210), (62, -210), (80, -40), (118, 160), (118, 220), (-118, 220), (-118, 160), (-80, -40)]), (62, 52, 62), False); e.in_(p, f([(30, -300), (30, 300), (300, 300), (300, -300)]), (30, 26, 36), False); e.f(f([(-72, -250), (72, -250), (72, -200), (-72, -200)]), MESS, False); e.f(f([(-126, 170), (126, 170), (126, 226), (-126, 226)]), MESS, False); e.f(f(kreis(0, 226, 112, 34)), (110, 160, 206)); e.s(f([(-60, 220), (-20, 210)]), 11, WEISS)
    e.f([(480, 470), (600, 470), (600, 560), (480, 560)], MESS, False); e.f(kreis(540, 515, 34), mal(MESS, .6)); k = P_(L, 1.05, (540, 600), auf_(.55, .2)); kreuz(k, 540, 600, 290, ROT_, 52); return L
def s33():      # Schlüssel fehlt
    L = mahag(33, 1.0); e = P_(L, .95); e.f([(120, 180), (960, 180), (960, 1160), (120, 1160)], mal(MAHA, .7), False); [(e.f([(x, 220), (x + 380, 220), (x + 380, 1120), (x, 1120)], (164, 96, 58), False), e.s([(x + 50, 280), (x + 330, 280), (x + 330, 1060), (x + 50, 1060), (x + 50, 280)], 10, (96, 52, 38), False, False)) for x in (150, 550)]; e.f([(450, 540), (630, 540), (630, 800), (450, 800)], MESS, False); e.f(kreis(540, 640, 36), SCHWARZ); e.f([(522, 650), (558, 650), (570, 750), (510, 750)], SCHWARZ, False)
    f = form(540, 390, .9); q = P_(L, 1.05, (540, 400), lambda t: (0, 0, 1, .06 * math.sin(t * 3), .5 + .5 * abs(math.sin(t * 4)))); [q.s(a, 13, CREM_, False, False) for a in ([(630 + 62 * math.cos(u), 400 + 62 * math.sin(u)) for u in np.linspace(u0, u0 + .36, 4)] for u0 in np.arange(0, 6.2, .7))]; [q.s([(x, 400), (x - 40, 400)], 13, CREM_, False, False) for x in (560, 490, 420, 350)]; [q.s([(x, 410), (x, 456)], 13, CREM_, False, False) for x in (350, 400)]; return L
def s34():      # Meer wie ein Spiegel
    L = nachts(34, 1.45); sterne(L, 120, 13, 640); glatt(L, 650, (14, 30, 72), .3, (96, 136, 196), 16); r = P_(L, .35); g = np.random.default_rng(13); [r.f(kreis(g.uniform(10, 1070), 660 + g.uniform(0, 420), 3.4, n=8), (150, 176, 220)) for _ in range(90)]; q = P_(L, .9, (540, 650), lambda t: (10 * t, 0, 1, 0, .5)); titanic(q, Spiegel(form(520, 604, .78), 652)); e = P_(L, .9, (540, 650), lambda t: (10 * t, 0, 1, 0, 1)); titanic(e, form(520, 604, .78)); schein_(L, 530, 540, 420, .5, .92); return L
def s35():      # klingt gut, ist schlecht
    L = nachts(35, 1.1); t1 = seit("Das klingt gut", "ist aber schlecht"); e = P_(L, .9); kasten(e, 90, 260, 990, 920, MESS); kasten(e, 112, 282, 968, 898, (24, 52, 112)); kasten(e, 112, 640, 968, 898, (16, 34, 78)); [e.f(kreis(x, y, 5), WEISS) for x, y in ((180, 330), (300, 420), (420, 350), (560, 460), (690, 340), (800, 440), (910, 360), (240, 540), (640, 560), (880, 560))]; [e.s([(x, y), (x + 150, y)], 5, (90, 130, 190), False) for x, y in ((180, 700), (480, 740), (720, 690), (300, 820), (640, 840))]
    a = P_(L, 1.05, (540, 590), lambda t: (0, 0, .4 + .6 * weich(t / .25), 0, 1 - weich((t - t1) / .12))); haken(a, 540, 590, 190); b = P_(L, 1.06, (540, 590), auf_(t1, .2)); kreuz(b, 540, 590, 210, ROT_, 60); return L
def s36():      # Wellen am Berg: mit Brandung, ohne Brandung
    L = nachts(36, 1.2); t1 = seit("weil sich an", "die man sehen") - .6; glatt(L, 800, (14, 30, 72), .3, (70, 104, 160), 14); b = P_(L, .9, (540, 800), lambda t: (0, 0, 1, 0, 1 - .78 * weich((t - t1) / .5))); berg(b, 540, 830, 380, 560, 1.0)
    w = P_(L, 1.0, (540, 830), lambda t: (18 * math.sin(t * 3), -14 * abs(math.sin(t * 3)), 1, 0, 1 - weich((t - t1) / .4))); [w.f([(x - 80, 860), (x - 50, 800 - h), (x - 10, 826 - h), (x + 24, 790 - h), (x + 80, 860)], WEISS) for x, h in ((150, 20), (280, 50), (420, 30), (560, 60), (700, 34), (840, 54), (940, 20))]; [w.f(kreis(x, y, r), EIS) for x, y, r in ((230, 700, 13), (300, 660, 9), (540, 690, 12), (630, 660, 10), (830, 680, 13), (900, 730, 10))]; q = P_(L, 1.06, (540, 480), auf_(t1 + .25)); q.text((540, 520), "?", FB(360), LAMPE); return L
def s37():      # 23:40
    L = nachts(37, 1.0); sterne(L, 60, 4, 1000); uhrb(L, 540, 600, 300, 11, 40); plak(L, "23:40 Uhr", 185, 110, .3, None, ROT_); return L
def s38():      # dreimal die Glocke
    L = nachts(38, 1.3); sterne(L, 90, 12, 1200); t1 = seit("läutet Frederick", "dreimal"); s_ = lambda t: .34 * math.sin(t * 11) * (1 if t > t1 - .1 else .15); g = P_(L, .95, (680, 130), lambda t: (0, 0, 1, s_(t), 1)); glocke_(g, form(680, 380, 1.15)); e = P_(L, 1.0, (360, 1000), wipp(.03, 11)); matrose(e, form(330, 620, .96), 0, "gross", "auf", 10); z = P_(L, 1.05, (680, 530), lambda t: (34 * math.sin(t * 11), 0, 1, 0, 1)); z.s([(680, 530), (680, 720)], 15, CREM_, False, False); arm(z, [(560, 1160), (640, 960), (690, 760)], 110, (44, 58, 96)); z.f(kreis(684, 730, 60, 62), SCHWARZ); z.f(kreis(684, 730, 54, 56), HM["h"]); [z.s([(646, y), (716, y + 4)], 7, HM["s"]) for y in (706, 732, 758)]
    for i in range(3): [w.s([(680 + v * r, 300), (680 + v * (r + 40), 400), (680 + v * r, 500)], 14, LAMPE) for w in (P_(L, .94, (680, 400), lambda t, i=i: (0, 0, 1, 0, max(0, math.sin(t * 11 - i * .8)) if t > t1 - .1 else 0)),) for v in (1,) for r in (230 + i * 56,)]
    return L
def s39():      # Telefon
    L = nachts(39, 1.1); w = P_(L, .5); w.s([(540, -60), (540, 1900)], 420, (118, 76, 50), False, False); w.s([(400, -60), (400, 1900)], 50, (164, 112, 72), False, False); e = P_(L, .9); e.f([(390, 260), (690, 260), (690, 760), (390, 760)], MESS, False); e.f([(600, 260), (690, 260), (690, 760), (620, 760)], mal(MESS, .6), False); [e.f(kreis(v, 330, 46), mal(MESS, 1.2)) for v in (470, 610)]; e.f(kreis(540, 560, 84), SCHWARZ); e.f(kreis(540, 560, 62), (70, 56, 60)); [e.f(kreis(540 + 32 * math.cos(a), 560 + 32 * math.sin(a), 8), SCHWARZ) for a in np.arange(6) * 1.047]; [e.s([(690, 400), (760, 400), (760, 370)], 20, mal(MESS, .8), False, False)]
    h = P_(L, 1.05, (800, 560), lambda t: (70 * weich((t - .5) / .35), -60 * weich((t - .5) / .35), 1, .25 * weich((t - .5) / .35), 1)); h.s([(780, 420), (780, 700)], 50, (52, 42, 50), False, False); h.f([(738, 430), (822, 430), (850, 350), (710, 350)], (52, 42, 50), False); h.f([(720, 350), (840, 350), (840, 334), (720, 334)], MESS, False); h.f([(744, 690), (816, 690), (810, 740), (750, 740)], MESS, False); h.s([(780, 740), (720, 900), (560, 860), (540, 760)], 9, SCHWARZ, True, False); griff(h, 790, 570, -1, HM, (44, 58, 96), 1.0); return L
def s40():      # Eisberg voraus
    L = nachts(40, 1.3, x=540, y=560, k=.5); sterne(L, 90, 14, 860); glatt(L, 900, TIEF, .3); b = P_(L, .8, (540, 900), lambda t: (0, 0, .72 + .14 * t, 0, 1)); berg(b, 540, 930, 480, 760, 1.1); v = P_(L, 1.15); v.f([(-80, 1500), (300, 1180), (540, 1010), (780, 1180), (1160, 1500)], (40, 36, 52), False); v.s([(200, 1250), (540, 1010), (880, 1250)], 15, MESS, False, False); return L
def s41():      # dreht ab, aber nicht genug
    L = nachts(41, 1.0); w = P_(L, .3); kasten(w, -80, -80, 1160, 2000, (20, 50, 102)); [w.s([(x, y), (x + 60, y - 10), (x + 120, y)], 6, (56, 98, 158)) for x, y in ((80, 300), (760, 240), (200, 700), (840, 860), (120, 960), (520, 180), (60, 520))]; b = P_(L, .9); scholle(b, 750, 420, 220, 4, .9, 1.0, 40); b.f([(650, 500), (690, 360), (760, 270), (830, 380), (850, 500), (750, 540)], WEISS); b.f([(760, 270), (830, 380), (850, 500), (750, 540), (745, 400)], EIS2)
    pf = P_(L, .85); [pf.s(q, 13, LAMPE, False, False) for q in ([(520, 1060), (520, 1010)], [(518, 620), (512, 570)], [(500, 500), (486, 450)], [(466, 380), (440, 332)], [(410, 270), (374, 222)])]; s_ = P_(L, 1.0, (520, 800), lambda t: (-50 * weich(t / 3.0), -330 * weich(t / 3.1), 1, -.30 * weich((t - .5) / 2), 1)); obenschiff(s_, form(520, 840, .72)); return L
def s42():      # streift die rechte Seite
    L = nachts(42, 1.15); e = P_(L, .8); e.f([(-80, 130), (1160, 100), (1160, 1500), (-80, 1500)], RUMPF, False); e.s([(-80, 150), (1160, 120)], 20, MESS, False, False); [e.s([(-80, y), (1160, y - 12)], 6, (62, 66, 92), False, False) for y in range(250, 900, 110)]; [(e.f(kreis(x, y, 44), mal(MESS, .8)), e.f(kreis(x, y, 32), LAMPE)) for y in (320, 540) for x in range(70, 1100, 190)]; w = P_(L, 1.15); kasten(w, -80, 980, 1160, 2000, TIEF); kasten(w, -80, 980, 1160, 988, (96, 136, 196))
    b = P_(L, 1.0, (700, 980), lambda t: (200 - 190 * t, 0, 1, .02 * math.sin(t * 20), 1)); berg(b, 620, 1010, 420, 700, 1.1)
    for i in range(12): r = np.random.default_rng(i); x, y = r.uniform(330, 640), r.uniform(420, 700); q = P_(L, 1.08, (x, y), lambda t, i=i: (260 * ((t * 1.1 + i / 12) % 1) * (-1) ** i, 620 * ((t * 1.1 + i / 12) % 1) ** 2 - 60 * ((t * 1.1 + i / 12) % 1), 1, 5 * ((t * 1.1 + i / 12) % 1), 1)); z = r.uniform(18, 40); q.f([(x - z, y), (x, y - z), (x + z, y - z * .2), (x + z * .3, y + z)], EIS if i % 2 else EIS2, False)
    return L
def s43():      # Wasserglas zittert
    L = mahag(43, .95); e = P_(L, .6); e.f(kreis(300, 380, 170, n=36), MESS); e.f(kreis(300, 380, 138, n=36), (16, 34, 84)); [e.f(kreis(x, y, 5), WEISS) for x, y in ((250, 330), (340, 300), (370, 410), (280, 440))]; tisch(L, 860, .9); z = lambda a: (lambda t: (a * math.sin(t * 37), .5 * a * math.sin(t * 43), 1, .01 * math.sin(t * 31), 1)); g = P_(L, 1.0, (640, 870), z(4)); g.f([(520, 450), (760, 450), (735, 870), (545, 870)], (120, 150, 170), False); g.f([(530, 600), (750, 600), (733, 860), (547, 860)], (86, 156, 206), False); g.s([(520, 450), (545, 870), (735, 870), (760, 450)], 10, EIS, False, False); g.s([(560, 480), (574, 820)], 15, WEISS)
    o = P_(L, 1.02, (640, 600), lambda t: (0, 0, 1, .035 * math.sin(t * 26), 1)); o.f(kreis(640, 600, 110, 22), (150, 206, 236)); [o.s([(640 + r * math.cos(a), 600 + r * .2 * math.sin(a)) for a in np.linspace(0, 6.28, 24)], 5, WEISS, False, False) for r in (40, 74)]; m = P_(L, 1.05, (640, 660), lambda t: (0, 0, 1, 0, .5 + .5 * math.sin(t * 18))); [m.s([(640 + v * (160 + d), 560), (640 + v * (180 + d), 620), (640 + v * (160 + d), 680), (640 + v * (180 + d), 740)], 12, LAMPE) for v in (-1, 1) for d in (0, 50)]; return L
def s44():      # schlafen weiter, vor dem Bullauge zieht der Berg vorbei
    L = nachts(44, 1.0); w = P_(L, .5); kasten(w, -80, -80, 1160, 2000, (126, 72, 62)); [w.s([(x, -40), (x, 1400)], 7, (100, 54, 50), False, False) for x in range(30, 1100, 130)]; w.f(kreis(740, 330, 190, n=40), (16, 34, 84)); b = P_(L, .5, (740, 480), lambda t: (150 - 110 * t, 0, 1, 0, 1)); b.f([(660, 440), (680, 330), (720, 260), (750, 300), (790, 340), (810, 440)], EIS, False); b.f([(720, 260), (750, 300), (790, 340), (810, 440), (730, 440)], EIS2, False); r = P_(L, .5); [r.s([(740 + q * math.cos(a), 330 + q * math.sin(a)) for a in np.linspace(0, 6.283, 50)], d, c, False, False) for q, d, c in ((260, 150, (126, 72, 62)), (196, 42, MESS), (176, 7, mal(MESS, .6)))]
    e = P_(L, 1.0, (400, 760), lambda t: (0, 4 * math.sin(t * 2), 1, 0, 1)); e.f([(40, 700), (150, 560), (430, 540), (580, 640), (560, 880), (60, 880)], WEISS); q = form(340, 700, .8, False, -1.0); e.f(q([(-120, -130), (-176, -30), (-190, 120), (-60, 200), (60, 200), (170, 120), (176, -30), (120, -130)]), (136, 74, 46)); kopf(e, q, HF, 1, "zu", "ernst", 0, .96); e.f(q([(-120, -40), (-126, -140), (0, -196), (126, -140), (120, -40), (76, -118), (0, -136), (-76, -118)]), (136, 74, 46)); e.f([(440, 760), (700, 700), (1160, 690), (1160, 1500), (20, 1500), (20, 900), (260, 890)], NAVY); [e.s(a, 13, mal(NAVY, .6)) for a in ([(520, 800), (600, 980), (560, 1160)], [(820, 740), (880, 960), (840, 1160)])]; e.s([(24, 900), (262, 890), (442, 764), (700, 704)], 34, CREM_); return L
def s45():      # Thomas Andrews
    L = flasch(45, 1.0); strahlen(L, 540, 560, (70, 142, 122), .04); e = P_(L, 1.0, (540, 1000), wipp(.01, 1.6)); andrews(e, form(540, 600, 1.02), "offen", "ernst", 5); schild(P_(L, 1.1, (540, 960), auf_(.5)), form(540, 960, 1, False, -.01), "Thomas Andrews", 360, 62, 92); return L
def s46():      # rechnet am Plan
    L = blaup(46, 1.1); bauplan(L, 0); h = P_(L, 1.1, (760, 800), lambda t: (-60 * weich((t % 1.2) / .9) + 40, 12 * math.sin(t * 8), 1, .05 * math.sin(t * 8), 1)); h.s([(700, 690), (880, 940)], 34, (222, 160, 70), False, False); h.f([(686, 700), (714, 680), (672, 652)], CREM_, False); griff(h, 850, 900, -1, HS, (104, 84, 70), .9); q = P_(L, 1.05, (540, 250), auf_(.5)); schild(q, form(540, 240, 1, False, -.02), "1 + 2 + 3 + …", 300, 66, 100, ROT_); return L
def s47():      # vier Abteilungen: schwimmt noch
    L = blaup(47, 1.1); w = P_(L, .5); kasten(w, -80, 700, 1160, 2000, (24, 58, 118)); bauplan(L, 4, .3, .4, lambda t: (0, 5 * math.sin(t * 2), 1, .025 * weich(t / 2), 1)); haken(P_(L, 1.1, (540, 240), auf_(seit("Mit vier vollgelaufenen", "schwimmen") - .2)), 540, 250, 90, (84, 190, 112)); return L
def s48():      # fünf: zu viel
    L = grell(48, .8); w = P_(L, .5); kasten(w, -80, 760, 1160, 2000, (60, 16, 30)); bauplan(L, 5, -2.4, .45, lambda t: (0, 20 * weich(t / 2), 1, .025 + .11 * weich((t - .6) / 1.6), 1), 4); kreuz(P_(L, 1.1, (540, 240), auf_(seit("Es sind aber", "fünf"))), 540, 250, 84, CREM_, 34); return L
def s49():      # steht fest
    L = nachts(49, 1.0, k=.5); e = P_(L, 1.0, (540, 640), lambda t: (0, 0, 1 + .03 * t, 0, 1)); andrews(e, form(540, 620, 1.16), "gross", "ernst", 0); return L
def s50():      # Sanduhr
    L = mahag(50, .9, k=.7); e = P_(L, .95); [e.f([(330, y), (750, y), (750, y + 46), (330, y + 46)], MESS, False) for y in (300, 950)]; [e.s([(x, 340), (x, 960)], 22, mal(MESS, .7), False, False) for x in (356, 724)]; g = [(410, 350), (670, 350), (660, 480), (566, 620), (560, 650), (566, 680), (660, 820), (670, 946), (410, 946), (420, 820), (514, 680), (520, 650), (514, 620), (420, 480)]; p = e.f(g, (70, 84, 118)); e.in_(p, [(300, 450), (540, 480), (780, 450), (700, 600), (566, 640), (514, 640), (380, 600)], (238, 196, 112), False); u = P_(L, .96, (540, 946), lambda t: (0, 0, .5 + .22 * t, 0, 1)); u.f([(410, 946), (540, 790), (670, 946)], (238, 196, 112)); s_ = P_(L, .97, (540, 780), lambda t: (1.5 * math.sin(t * 30), 0, 1, 0, 1)); s_.s([(540, 640), (540, 900)], 13, (238, 196, 112), False, False); e2 = P_(L, .98); e2.s([(440, 380), (446, 470), (500, 570)], 15, WEISS); plak(L, "rund 2 Stunden", 190, 96, .3, None, ROT_); return L
def s51():      # Menschen an Bord
    L = messing(51, 1.0)
    for r in range(4): e = P_(L, .7 + .1 * r, (540, 700), lambda t, r=r: (0, 60 * (1 - weich((t - .07 * r) / .3)) + 5 * math.sin(t * 2.4 + r), 1, 0, 1)); [reisend(e, 540 + (i - 3.5) * (132 + 8 * r) + (r % 2) * 40 - 20, 640 + r * 150, .82 + .06 * r, i * 3 + r * 2) for i in range(8)]
    plak(L, "über 2.200", 180, 124, .8); return L
def s52():      # zu wenige Boote
    L = nachts(52, 1.3); sterne(L, 40, 5, 420); w = P_(L, .5); kasten(w, -80, 820, 1160, 2000, mal(WEISS, .75)); kasten(w, -80, 800, 1160, 832, MAHA); [w.f([(x, 890), (x + 70, 890), (x + 70, 960), (x, 960)], LAMPE, False) for x in range(40, 1080, 150)]
    for i, (x, y) in enumerate(((292, 640), (788, 640))): e = P_(L, 1.0, (x, 420), lambda t, i=i: (0, 0, 1, .03 * math.sin(t * 1.6 + i), 1)); [(e.s([(x + v * 200, 820), (x + v * 200, 450), (x + v * 180, 380), (x + v * 130, 370)], 20, mal(WEISS, .9), True, False), e.s([(x + v * 130, 370), (x + v * 130, 620)], 6, CREM_, False, False)) for v in (-1, 1)]; boot(e, form(x, 660, .88), 0)
    plak(L, "1.178 Plätze", 190, 112, .9, None, ROT_); return L
def s53():      # Schräglage
    L = nachts(53, 1.35, k=.45); sterne(L, 110, 15, 800); qualm(L, 400, 420, .7, (44, 54, 92), .4, 4, -.6); e = P_(L, .9, (540, 800), lambda t: (0, 10 * t, 1, .10 + .012 * t, 1)); titanic(e, form(520, 790, .94)); glatt(L, 860, TIEF, 1.0); b = P_(L, 1.05, (240, 960), lambda t: (-12 * t, 5 * math.sin(t * 2), 1, .03 * math.sin(t * 1.5), 1)); boot(b, form(230, 960, .46), 4); schein_(L, 520, 660, 440, .5, .95); return L
def s54():      # Phillips funkt weiter
    L = []; funkraum(L, 54, .75, False); funkw(L, 540, 600, 4, 680, LAMPE, "beide", v=.6); e = P_(L, 1.0, (540, 1000), wipp(.01, 1.8)); phillips(e, form(540, 640, 1.06), "gross", "ernst", 0); return L


PLAN = [("s01", None, "", "hart"), ("s02", "Bei der Titanic", "staub", "hart"), ("s03", "Es ist Sonntag", "staub", "blende"), ("s04", "Das größte Schiff", "", "schlag"), ("s05", "von England nach", "", "hart"), ("s06", "Den ganzen Tag", "", "hart"), ("s07", "Der Kapitän fährt", "", "hart"), ("s08", "aber die Geschwindigkeit", "", "hart"), ("s09", "So machen es", "", "hart"), ("s10", "Bei klarer Sicht", "", "blende"), ("s11", "dass der Ausguck", "", "hart"),
        ("s12", "Im Funkraum sitzt", "staub", "tinte"), ("s13", "Er ist fünfundzwanzig", "staub", "hart"), ("s14", "denn am Vortag", "funken", "schlag"), ("s15", "Jetzt stapeln sich", "staub", "hart"), ("s16", "die reiche Passagiere", "gold", "hart"), ("s17", "in Amerika schicken", "", "hart"), ("s18", "Warnungen beschreibt ziemlich", "", "hart"), ("s19", "Auf der Brücke", "", "blende"),
        ("s20", "Gegen elf Uhr", "", "tinte"), ("s21", "Es ist die", "", "hart"), ("s22", "Sie hat im", "", "hart"), ("s23", "will das weitersagen", "staub", "hart"), ("s24", "Aber ihr Signal", "", "schlag"), ("s25", "Genervt funkt er", "funken", "hart"), ("s26", "Halt den Mund", "", "schlag"), ("s27", "Cape Race ist", "", "blende"), ("s28", "Der Funker der", "staub", "hart"), ("s29", "Dann schaltet er", "", "hart"), ("s30", "und geht schlafen", "", "blende"),
        ("s31", "Oben im Mast", "", "tinte"), ("s32", "Ein Fernglas haben", "", "hart"), ("s33", "der Schlüssel zum", "", "hart"), ("s34", "Meer ist glatt", "", "blende"), ("s35", "Das klingt gut", "", "hart"), ("s36", "weil sich an", "", "hart"), ("s37", "Um dreiundzwanzig Uhr", "", "tinte"), ("s38", "läutet Frederick Fleet", "", "hart"), ("s39", "und greift zum", "", "hart"), ("s40", "Eisberg direkt voraus", "", "schlag"), ("s41", "Das Schiff dreht", "", "hart"), ("s42", "Der Eisberg streift", "", "schlag"), ("s43", "Viele Passagiere spüren", "", "hart"), ("s44", "und schlafen weiter", "", "hart"),
        ("s45", "Konstrukteur Thomas Andrews", "staub", "blende"), ("s46", "sieht sich den", "", "hart"), ("s47", "Mit vier vollgelaufenen", "", "hart"), ("s48", "Es sind aber", "", "schlag"), ("s49", "Damit steht fest", "", "hart"), ("s50", "und zwar in", "", "hart"), ("s51", "An Bord sind", "", "blende"), ("s52", "In den Rettungsbooten", "", "hart"), ("s53", "Was dann passiert", "", "tinte"), ("s54", "Folge uns", "", "hart")]
ZITATE = [("Halt den Mund", "Race", "Jack Phillips an den Funker", "der Californian (gekürzt)"), ("Eisberg direkt voraus", "voraus", "Frederick Fleet, Ausguck,", "am Telefon zur Brücke")]
TITEL = ("s04", [("TITANIC", 150, "GARABD.TTF", 128, 12, False), ("TEIL 1: DIE LETZTE EISWARNUNG", 254, "GARABD.TTF", 46, 3, True)]); SCHLUSS = [("Teil 2", 150, "GARAIT.TTF", 92, 0, False), ("ZWEI STUNDEN, VIERZIG MINUTEN", 250, "GARABD.TTF", 46, 2, True)]
ZEITEN = {}; STOESSE = [("fünf", 0, 0)]; ERSETZEN = {"neunzehnhundertzwölf": "1912", "vierzehnte": "14.", "fünfundzwanzig": "25", "dreiundzwanzig": "23", "vierzig": "40", "zweitausendzweihundert": "2.200", "elfhundertachtundsiebzig": "1.178"}; STICH = (1.0, 1.0, 1.04)
