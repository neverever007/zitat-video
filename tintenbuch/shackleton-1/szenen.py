"""Shackleton, Teil 1: Südlichtgrün, Petrol, Rostorange und Segelocker. Eigene Figuren: Shackleton, Worsley, McNish mit Katze, Mannschaft; die Endurance als Dreimaster, Rettungsboote, Schlittenhunde, Robbe, Pinguin, Elephant Island. Karten sind vereinfacht."""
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
EIS, EIS2, EIS3, EIS4 = (222, 236, 226), (150, 190, 186), (72, 122, 128), (24, 52, 62)
LODEN, OCKER, BRAUN, ROST, MOOS = (62, 92, 92), (206, 146, 66), (104, 68, 46), (196, 88, 48), (104, 120, 70)
BEIN, BEIN2, KALT, ZELT = (236, 228, 204), (156, 148, 124), (222, 170, 140), (206, 164, 92)
WOLLE, SEGEL, RUMPF, PETROL, TIEFSEE = (238, 230, 210), (240, 226, 190), (36, 34, 42), (22, 84, 96), (10, 40, 52)
MESS, ROT_, PFLAUM = (226, 178, 86), (206, 56, 44), (92, 58, 92)
WEISS = (240, 236, 226)
polarn = lambda s=3, h=1.0, **a: neu((26, 84, 98), (12, 28, 46), s, h, **dict(dict(c=(150, 240, 200), k=.35), **a))
tag = lambda s=5, h=1.0, **a: neu((198, 220, 206), (104, 156, 158), s, h, **dict(dict(c=(255, 250, 226), k=.35), **a))
rot = lambda s=7, h=1.0, **a: neu((240, 158, 92), (150, 66, 74), s, h, **a)
holz = lambda s=9, h=1.0, **a: neu((142, 88, 56), (52, 30, 34), s, h, **dict(dict(c=(255, 200, 120)), **a))
see = lambda s=11, h=1.0, **a: neu((70, 142, 142), (18, 62, 76), s, h, **dict(dict(c=(210, 250, 236), k=.35), **a))
grau = lambda s=13, h=1.0, **a: neu((104, 124, 118), (34, 50, 58), s, h, **dict(dict(c=(210, 226, 214), k=.35), **a))
ocker = lambda s=15, h=1.0, **a: neu((232, 184, 100), (142, 92, 54), s, h, **a)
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
def wasser_(L, y, c=PETROL, seed=1, t=.5, h=(120, 190, 186)): e = P_(L, t, (540, y), lambda t: (14 * math.sin(t * .9), 5 * math.sin(t * 1.7), 1, 0, 1)); wellen(e, y, c, seed, h); return e
def woge(L, y, c, tiefe, w=1.0, ph=0.0, h=46, l=300, schaum=True):
    """Bewegte Wellenreihe"""
    e = P_(L, tiefe, (540, y), lambda t: (60 * math.sin(t * w + ph), 22 * math.sin(t * w * 1.4 + ph), 1, .012 * math.sin(t * w + ph), 1)); X_ = np.arange(-260, 1360, 20); Y = y - h * np.abs(np.sin(X_ * math.pi / l + ph)) ** 1.6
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


# ── Einstellungen ──
def s01():      # festgefroren unterm Südlicht
    L = polarn(1, 1.25); sterne(L, 22); polarlicht(L, 1, 1.25, 430); eisfeld(L, 860, .72); e = P_(L, 1.0, (520, 900), lambda t: (0, 0, 1, -.05 + .006 * math.sin(t * 1.4), 1)); endurance(e, form(500, 850, .92), False); schein_(L, 470, 720, 330, .55, .95); v = P_(L, 1.1); [v.f([(x - b, 960), (x - b * .5, 930 - h), (x + b * .1, 940 - h * .7), (x + b * .5, 930 - h * 1.1), (x + b, 960)], mal(EIS, k), False) for x, b, h, k in ((100, 150, 60, .8), (330, 130, 40, .9), (560, 160, 64, .8), (800, 140, 50, .9), (1010, 130, 76, .8))]; return L
def s02():      # niemand weiß, wo: Weltkugel von unten
    L = polarn(2, 1.0, y=560, k=.5); sterne(L, 40, 5, 1000); e = P_(L, .8, (540, 600), lambda t: (0, 0, 1, .06 * t, 1)); e.f(kreis(540, 600, 372, n=50), EIS4); e.f(kreis(540, 600, 360, n=50), PETROL); antarktis(e, form(540, 600, .56)); [e.f([(540 + 360 * math.cos(a) * k, 600 + 360 * math.sin(a) * k) for a, k in ((c - .3, .995), (c - .16, .84), (c, .78), (c + .2, .86), (c + .32, .995), (c, 1.0))], MOOS) for c in (3.9, .3, 1.75)]
    q = P_(L, 1.05, (430, 470), lambda t: (0, -12 * abs(math.sin(t * 4)), .3 + .7 * weich(t / .3), 0, 1)); q.f(kreis(430, 420, 108, n=30), SCHWARZ); q.f([(350, 480), (510, 480), (430, 610)], SCHWARZ, False); q.f(kreis(430, 420, 98, n=30), ROT_); q.f([(362, 484), (498, 484), (430, 594)], ROT_, False); q.text((430, 414), "?", FB(180), PAPIER); return L
def s03():      # Shackleton, Titel
    L = ocker(3, 1.05, k=.8); strahlen(L, 540, 620, (246, 206, 130), .07); m = P_(L, .6); [eisberg(m, x, 1000, b, h, .9) for x, b, h in ((120, 260, 330), (960, 280, 390))]; e = P_(L, 1.0, (540, 1000), wipp(.01, 1.8)); shack(e, form(540, 640, 1.08), "eng", "ernst", 0); return L
def s04():      # achtundzwanzig Mann
    L = tag(4, .95); eisfeld(L, 700, 1.0)
    for r in range(4): e = P_(L, .7 + .1 * r, (540, 700), FH(.06 * r, .3, 70)); [stehmann(e, 540 + (i - 3) * (118 + 10 * r) + (r % 2) * 30 - 15, 690 + r * 128, .56 + .05 * r, i + 2 * r) for i in range(7)]
    monat(L, "28 Mann", 210, 110, .3); return L
def s05():      # quer durch die Antarktis
    L = see(5, .95); e = P_(L, .8, (540, 640)); antarktis(e, form(540, 640, 1.12)); a = [(420, 470), (490, 560), (546, 645), (520, 760), (478, 850)]
    for i in range(10): u = i / 10; q = kurve(a, False); j = int(u * (len(q) - 1)); k = int((u + .06) * (len(q) - 1)); d = P_(L, .8, tuple(q[j]), auf_(1.4 + i * .13, .1)); d.s([tuple(q[j]), tuple(q[k])], 22, ROT_, False, False)
    p = P_(L, .82, (546, 645), auf_(.4)); p.s([(546, 645), (546, 500)], 13, BRAUN, False, False); p.f([(550, 500), (690, 530), (550, 570)], ROST, False); p.text((760, 640), "Südpol", FB(72), TINTE); return L
def s06():      # zu Fuß
    L = tag(6, 1.0); m = P_(L, .4); [eisberg(m, x, 830, b, h, .85) for x, b, h in ((180, 280, 260), (880, 320, 330))]; eisfeld(L, 820); e = P_(L, 1.0, (540, 1000), gang(46, 8, 7)); schlitten(e, form(180, 890, .8)); [zieht(e, form(x, 800, .98), c, 1, i % 2, seil=(380, 880)) for i, (x, c) in enumerate(((560, ROST), (800, LODEN)))]; return L
def s07():      # Name am Rumpf
    L = see(7, 1.05); e = P_(L, 1.0, (540, 700), lambda t: (0, 8 * math.sin(t * 1.6), 1, .008 * math.sin(t * 1.3), 1)); p = e.f([(-80, 330), (300, 300), (800, 320), (1160, 280), (1160, 1000), (-80, 1000)], RUMPF, False); e.f([(-80, 300), (300, 270), (800, 290), (1160, 250), (1160, 310), (800, 350), (300, 330), (-80, 360)], MESS, False); [e.s([(-80, y), (540, y - 8), (1160, y - 14)], 7, (70, 66, 76), False, False) for y in range(430, 1000, 84)]; e.text((540, 550), "ENDURANCE", FB(124), MESS); e.f(kreis(540, 740, 84, n=30), MESS); stern(e, 540, 740, 74, RUMPF)
    w = woge(L, 940, PETROL, 1.05, 1.2, 0, 34); monat(L, "= Ausdauer", 790, 100, seit("Sein Schiff heißt", "auf Deutsch") + .4); return L
def s08():      # Kapitän Worsley
    L = see(8, 1.1); w = P_(L, .3, (540, 200), lambda t: (18 * t, 0, 1, 0, 1)); [wolke(w, x, y, 1.6, (214, 230, 218)) for x, y in ((140, 220), (900, 320))]; e = P_(L, 1.0, (540, 1000), wipp(.016, 2.2)); worsley(e, form(540, 560, 1.0), "offen", "froh", 5); schild(P_(L, 1.05, (540, 930), auf_(.7)), form(540, 930), "Frank Worsley", 330, 64, 88); return L
def s09():      # unter vollen Segeln
    L = see(9, 1.25, y=300); strahlen(L, 860, 260, (120, 182, 172), .05); a = P_(L, .2); sonne(a, 860, 260, 76); wasser_(L, 830, (32, 108, 116), 3); e = P_(L, 1.0, (540, 800), lambda t: (12 * t - 20, 9 * math.sin(t * 1.7), 1, .03 * math.sin(t * 1.4), 1)); endurance(e, form(490, 800, .92)); woge(L, 890, PETROL, 1.05, 1.3, 1, 34); return L
def s10():      # Siegerschleife
    L = ocker(10, 1.0); strahlen(L, 540, 480, (248, 210, 136), .1); e = P_(L, 1.0, (540, 480), lambda t: (0, 0, .4 + .6 * weich(t / .3), .05 * math.sin(t * 2.4), 1)); [e.f([(540 + v * 20, 560), (540 + v * 130, 560), (540 + v * 170, 860), (540 + v * 104, 810), (540 + v * 50, 870)], ROST if v < 0 else mal(ROST, .7), False) for v in (-1, 1)]; [e.f([(540, 470), (540 + 262 * math.cos(a - .15), 470 + 262 * math.sin(a - .15)), (540 + 282 * math.cos(a), 470 + 282 * math.sin(a)), (540 + 262 * math.cos(a + .15), 470 + 262 * math.sin(a + .15))], ROST if i % 2 else mal(ROST, 1.25), False) for i, a in enumerate(np.arange(20) * .314)]
    e.f(kreis(540, 470, 206, n=40), MESS); e.f(kreis(540, 470, 186, n=40), PETROL); endurance(e, form(530, 580, .34)); return L
def s11():      # Abfahrt
    L = rot(11, 1.1, y=420, x=540, k=.7); a = P_(L, .2); sonne(a, 540, 620, 110, (255, 214, 130)); wasser_(L, 780, (120, 74, 88), 4, .4, (240, 170, 120)); m = P_(L, .6); [eisberg(m, x, 850, b, h, .95) for x, b, h in ((80, 220, 330), (1010, 230, 290))]; e = P_(L, 1.0, (540, 800), lambda t: (30 * t - 30, 7 * math.sin(t * 1.8), 1, .02 * math.sin(t * 1.5), 1)); endurance(e, form(500, 850, .66)); woge(L, 920, (84, 54, 74), 1.05, 1.1, 2, 26); monat(L, "Dezember 1914", 190, 92, .2); return L
def schiffoben(e, f):
    """Schiff von oben, Bug nach oben"""
    s = f.s; p = e.f(f(sp([(0, -260), (44, -190), (62, -60), (62, 150), (40, 220), (0, 230)])), RUMPF); q = e.f(f(sp([(0, -226), (32, -170), (48, -50), (48, 144), (28, 206), (0, 212)])), (186, 132, 82)); [e.s(f([(-48, y), (48, y)]), 5 * s, BRAUN, False, False) for y in range(-140, 200, 28)]; [e.s(f([(-w, y), (w, y)]), 12 * s, BRAUN, False, False) for y, w in ((-120, 110), (0, 90), (130, 80))]; [e.f(f(kreis(0, y, 13)), (60, 40, 32)) for y in (-120, 0, 130)]; e.f(f(kreis(0, 66, 22)), OCKER); e.f(f(kreis(0, 66, 13)), SCHWARZ)
def s12():      # das Eis schließt sich
    L = [grund((24, 92, 102), (12, 48, 60), 12, .3)]; b = P_(L, .9, (540, 640)); schiffoben(b, form(540, 620, 1.15))
    for j, (v, w) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
        e = P_(L, .95 + .02 * j, (540, 640), lambda t, v=v, w=w: (v * 190 * (1 - weich(t / 2.6)), w * 190 * (1 - weich(t / 2.6)), 1, 0, 1)); r = np.random.default_rng(j + 3)
        for i in range(6 if v else 4): x, y = (540 + v * (270 + (i % 2) * 260), 200 + i * 175) if v else (400 + (i % 2) * 280, 640 + w * (430 + (i // 2) * 230)); scholle(e, x, y, r.uniform(130, 165), i + j * 7, .8)
    monat(L, "Januar 1915", 190, 92, .3); return L
def s13():      # so nah am Ziel
    L = [grund((30, 100, 110), (16, 58, 70), 13, .3)]; r = np.random.default_rng(3); e = P_(L, .7); [scholle(e, x, y, r.uniform(80, 120), i, .8, .82) for i, (x, y) in enumerate(((120, 330), (330, 190), (820, 200), (980, 400), (110, 620), (660, 380), (960, 640)))]; k = P_(L, .75); q = k.f([(-80, 1300), (-80, 900), (120, 840), (300, 880), (520, 800), (740, 850), (900, 790), (1160, 840), (1160, 1300)], EIS); k.s([(-80, 900), (120, 840), (300, 880), (520, 800), (740, 850), (900, 790), (1160, 840)], 14, EIS3)
    b = P_(L, 1.0, (400, 400)); schiffoben(b, form(400, 420, .62, False, 2.7)); z = P_(L, 1.0, (740, 800)); z.s([(740, 850), (740, 620)], 15, BRAUN, False, False); z.f([(746, 620), (940, 664), (746, 712)], ROT_, False); z.text((806, 664), "Ziel", FB(62), PAPIER); [P_(L, 1.0, (x, y), auf_(.6 + i * .2, .15)).f(kreis(x, y, 14), ROT_) for i, (x, y) in enumerate(((474, 560), (530, 620), (590, 680), (650, 740), (705, 795)))]; return L
def s14():      # Männer hacken vor dem Bug
    L = tag(14, .95); eisfeld(L, 760, 1.0); e = P_(L, .9, (300, 800), lambda t: (3 * math.sin(t * 9), 0, 1, -.03, 1)); endurance(e, form(250, 800, 1.0), False); v = P_(L, .96); [v.f([(x - 70, 900), (x - 40, 830 - h), (x + 10, 850), (x + 40, 820 - h), (x + 80, 900)], mal(EIS, k), False) for x, h, k in ((60, 20, .9), (210, 40, 1), (380, 10, .9), (520, 50, 1), (640, 30, .92))]
    for i, (x, y, s) in enumerate(((800, 960, .84), (980, 900, .74))): stehmann(P_(L, 1.0, (x, y)), x, y, s, i + 3, "steht"); h = P_(L, 1.03, (x - 60, y - 200 * s), lambda t, i=i: (0, 0, 1, .55 * math.sin(t * 5 + i * 2) - .2, 1)); h.s([(x - 40, y - 180 * s), (x - 110, y - 480 * s)], 15, BRAUN, False, False); h.s([(x - 190, y - 420 * s), (x - 110, y - 484 * s), (x - 20, y - 490 * s)], 22, (120, 130, 134))
    return L
def uhr(e, f, z=None):
    e.f(f(kreis(0, 0, 252, n=50)), MESS); e.f(f(kreis(0, 0, 226, n=50)), PAPIER); e.f(f(kreis(0, -290, 46)), MESS); e.f(f(kreis(0, -290, 24)), TIEFSEE); [e.s(f([(172 * math.cos(a), 172 * math.sin(a)), (206 * math.cos(a), 206 * math.sin(a))]), 13 * f.s, TINTE, False, False) for a in np.arange(12) * .5236]
def s15():      # eingefrorene Taschenuhr
    L = polarn(15, 1.2, k=.7); e = P_(L, 1.0, (540, 560), wipp(.03, 2)); uhr(e, form(540, 580, 1.25)); e.s([(540, 580), (430, 470)], 20, TINTE, False, False); z = P_(L, 1.02, (540, 580), lambda t: (0, 0, 1, .10 * abs(math.sin(t * 6)), 1)); z.s([(540, 600), (540, 380)], 13, ROT_, False, False); z.f(kreis(540, 580, 18), TINTE); i_ = P_(L, 1.04, (540, 560), wipp(.03, 2)); [i_.f([(x - 26, y), (x + 26, y), (x + 4, y + l)], EIS, False) for x, y, l in ((340, 800, 120), (410, 850, 170), (480, 876, 100), (550, 884, 190), (620, 874, 120), (690, 836, 160), (750, 780, 90))]; i_.s([(300, 780), (420, 868), (540, 894), (660, 868), (790, 760)], 40, EIS); return L
def s16():      # die Sonne geht weg
    L = rot(16, .8, y=700, k=.6); a = P_(L, .3, (540, 700), lambda t: (0, 330 * weich(t / 2.6), 1, 0, 1)); sonne(a, 540, 620, 120, (255, 190, 100)); d = P_(L, .35, (540, 700), lambda t: (0, 0, 1, 0, .88 * weich((t - .5) / 2.2))); kasten(d, -100, -100, 1180, 900, (12, 30, 48)); [stern(d, x, y, r, (210, 230, 220)) for x, y, r in ((160, 340, 12), (320, 460, 9), (760, 300, 13), (930, 470, 10), (560, 380, 8), (860, 640, 8), (220, 620, 9))]
    eisfeld(L, 790, .62); e = P_(L, 1.0, (250, 800)); endurance(e, form(420, 850, .5, False, -.06), False); schein_(L, 410, 780, 200, .6, 1.02); monat(L, "Mai 1915", 190, 92, .2); return L
def s17():      # kein Funkgerät
    L = holz(17, 1.1); b = P_(L, .6); kasten(b, -80, 830, 1160, 2000, (94, 58, 42)); kasten(b, -80, 830, 1160, 846, (170, 112, 72)); e = P_(L, 1.0, (540, 640)); e.f([(200, 420), (880, 420), (900, 840), (180, 840)], (110, 72, 50), False); e.f([(230, 450), (850, 450), (866, 810), (214, 810)], (70, 74, 76), False); [(e.f(kreis(x, 560, 70, n=30), MESS), e.f(kreis(x, 560, 56, n=30), PAPIER), e.s([(x, 566), (x + 30, 524)], 8, ROT_, False, False)) for x in (350, 540, 730)]; [e.f(kreis(x, 710, 30), OCKER) for x in (300, 390)]; e.s([(520, 760), (780, 720)], 22, MESS, False, False); e.f(kreis(790, 712, 32), SCHWARZ); kasten(e, 540, 760, 740, 784, (150, 110, 60)); e.s([(800, 420), (820, 220)], 10, MESS, False, False)
    for j in range(3): w = P_(L, 1.0, (820, 220), lambda t, j=j: (0, 0, .4 + ((t * .8 + j / 3) % 1) * 1.2, 0, 1 - ((t * .8 + j / 3) % 1))); w.s([(820 + 130 * math.cos(a), 220 + 130 * math.sin(a)) for a in np.linspace(0, 6.3, 40)], 10, OCKER, False, False)
    kreuz(P_(L, 1.05, (540, 640), auf_(seit("Ein Funkgerät", "haben sie nicht"), .2)), 540, 630, 270, ROT_, 60); return L
def s18():      # der Verzweifelte
    L = polarn(18, 1.1); [L.append(x) for x in ()]; e = P_(L, 1.0, (540, 900), wipp(.014, 1.6)); person(e, form(540, 600, 1.14), 0, "gross", "schmerz", 0); [e.f([(x, y - 26), (x + 14, y + 6), (x, y + 20), (x - 14, y + 6)], (170, 220, 226)) for x, y in ((424, 640), (662, 660))]; return L
def s19():      # der Tagesplan
    L = holz(19, 1.15); e = P_(L, .95, (540, 520), wipp(.006, 1.5)); e.f([(206, 190), (886, 190), (886, 950), (206, 950)], BRAUN, False); e.f([(232, 216), (860, 216), (860, 924), (232, 924)], (30, 62, 58), False); e.text((546, 284), "Tagesplan", FB(98), PAPIER); e.s([(320, 346), (770, 346)], 6, PAPIER)
    for i in range(4):
        y = 430 + i * 128; q = P_(L, .97, (540, y), auf_(.25 + i * .4, .2)); q.f(kreis(330, y, 46, n=30), PAPIER); a = -1.57 + (.5, 1.57, 3.6, 5.2)[i]; q.s([(330, y), (330 + 34 * math.cos(a), y + 34 * math.sin(a))], 9, TINTE, False, False); q.s([(330, y), (330, y - 24)], 9, TINTE, False, False); q.s([(410, y), (500, y)], 7, OCKER, False, False)
        if i == 0: q.f([(590, y - 34), (690, y - 34), (680, y + 40), (600, y + 40)], ROST, False); q.s([(688, y - 18), (726, y), (686, y + 24)], 13, ROST, True, False)
        if i == 1: q.f(kreis(645, y, 46, n=30), (176, 110, 64)); q.s([(604, y - 10), (645, y + 6), (688, y - 10)], 7, BRAUN); q.s([(645, y - 44), (640, y), (648, y + 44)], 7, BRAUN)
        if i == 2: husky(q, 630, y + 46, .30, gang_=.3)
        if i == 3: kasten(q, 560, y + 6, 740, y + 32, BEIN); kasten(q, 560, y - 36, 578, y + 48, OCKER); kasten(q, 722, y - 6, 740, y + 48, OCKER); q.f(kreis(612, y - 6, 34, 18), WOLLE)
    return L
def s20():      # Fußball auf dem Eis
    L = tag(20, 1.05); eisfeld(L, 700, 1.0, 4); m = P_(L, .75); endurance(m, form(760, 700, .5, False, -.05), False); t_ = P_(L, .85); [t_.s([(x, 860), (x, 640)], 13, BRAUN, False, False) for x in (60, 270)]; t_.s([(60, 644), (270, 644)], 13, BRAUN, False, False); e = P_(L, 1.0, (640, 1000), lambda t: (0, -16 * abs(math.sin(t * 6)), 1, 0, 1)); stehmann(e, 640, 1010, .92, 1, "kickt"); e2 = P_(L, .95, (330, 960), lambda t: (22 * math.sin(t * 4), -10 * abs(math.sin(t * 7)), 1, 0, 1)); stehmann(e2, 330, 950, .76, 3, "jubelt"); stehmann(P_(L, .92, (930, 900), lambda t: (-30 * t, -10 * abs(math.sin(t * 8)), 1, 0, 1)), 960, 920, .7, 2, "kickt")
    b = P_(L, 1.05, (830, 940), lambda t: (-90 * abs(math.sin(t * 2.2)), -190 * abs(math.sin(t * 2.2)), 1, t * 5, 1)); b.f(kreis(860, 930, 46, n=30), SCHWARZ); b.f(kreis(860, 930, 40, n=30), (196, 122, 70)); [b.s(q, 6, BRAUN) for q in ([(824, 916), (860, 930), (898, 918)], [(858, 892), (852, 930), (862, 968)])]; return L
def s21():      # Schlittenhunde
    L = tag(21, 1.0, x=250); m = P_(L, .4); [eisberg(m, x, 790, b, h, .88) for x, b, h in ((240, 300, 260), (900, 260, 200))]; eisfeld(L, 780, 1.0, 6); e = P_(L, .95, (200, 900), lambda t: (26 * t - 30, 5 * math.sin(t * 9), 1, 0, 1)); schlitten(e, form(170, 860, .68)); stehmann(e, 150, 830, .62, 0, "zeigt")
    for i, (x, y, s) in enumerate(((520, 850, .72), (800, 910, .82))): h = P_(L, 1.0 + .02 * i, (x, y), lambda t, i=i: (26 * t - 30, -20 * abs(math.sin(t * 7 + i * 1.3)), 1, .03 * math.sin(t * 7 + i), 1)); h.s([(330, 850), (x - 130 * s, y - 196 * s)], 7, BEIN2, False, False); husky(h, x, y, s, ((112, 116, 116), (146, 104, 74))[i])
    return L
def s22():      # Frühling: Hoffnung
    L = rot(22, 1.2, y=480, k=.8); strahlen(L, 540, 470, (250, 190, 120), .06); a = P_(L, .3, (540, 470), lambda t: (0, 120 * (1 - weich(t / 1.5)), 1, 0, 1)); sonne(a, 540, 420, 120); eisfeld(L, 760, .95, 3); for_ = P_(L, 1.0, (540, 1100), wipp(.008, 2)); [person(for_, form(x, y, .66), i, "offen", "froh", b) for i, x, y, b in ((3, 220, 800, 8), (4, 860, 800, -8), (1, 540, 850, 0))]; monat(L, "Oktober 1915", 190, 92, .15); return L
def s23():      # der erhoffte Weg ins Freie
    L = tag(23, 1.05); wasser_(L, 420, PETROL, 5, .3); eisfeld(L, 560, 1.0, 8, .5); e = P_(L, .8, (540, 900)); e.f([(500, 556), (590, 556), (600, 700), (680, 830), (640, 1000), (820, 1300), (330, 1300), (420, 1000), (400, 830), (470, 700)], EIS3); e.f([(512, 560), (580, 560), (586, 700), (660, 830), (616, 1000), (780, 1300), (370, 1300), (446, 1000), (424, 830), (488, 700)], PETROL); b = P_(L, 1.0, (540, 940), lambda t: (0, -40 * t, 1 - .06 * t, 0, 1)); schiffoben(b, form(540, 890, .72)); p = P_(L, 1.03, (540, 500), lambda t: (0, -14 * math.sin(t * 5), 1, 0, weich((t - .3) / .3))); p.s([(540, 660), (540, 520)], 30, ROT_, False, False); p.f([(470, 530), (610, 530), (540, 420)], ROT_, False); return L
def s24():      # das Eis bricht
    L = tag(24, .9); eisfeld(L, 420, 1.0, 9, .5, 34); w = P_(L, .9, (540, 700), lambda t: (0, 0, .5 + .5 * weich(t / .5), 0, 1)); riss(w, [(-60, 760), (160, 700), (300, 800), (480, 690), (640, 780), (820, 660), (1140, 740)], 64); riss(w, [(480, 700), (430, 540), (520, 430)], 34); riss(w, [(640, 780), (700, 920), (620, 1080)], 40); riss(w, [(300, 800), (240, 940), (300, 1100)], 34)
    for j, (x, y, s) in enumerate(((330, 640, 1), (650, 600, 1.2), (850, 780, .9), (180, 840, .8))): e = P_(L, 1.0 + .03 * j, (x, y), lambda t, j=j: (0, -36 * weich(t / .4) + 6 * math.sin(t * 7 + j), 1, (.16 if j % 2 else -.16) * weich(t / .4), 1)); f = form(x, y, s); e.f(f([(-110, 60), (-70, -90), (30, -130), (120, -20), (90, 70)]), EIS, False); e.f(f([(30, -130), (120, -20), (90, 70), (20, 66)]), EIS2, False); e.s(f([(-110, 60), (90, 70)]), 16 * s, EIS3, False, False)
    return L
def presse(L, k=1.0):
    for v in (-1, 1):
        e = P_(L, 1.04, (540, 800), lambda t, v=v: (-v * 74 * weich(t / 2.2), 0, 1, 0, 1)); x = lambda a: 540 + v * a; e.f([(x(700), 640), (x(520), 600), (x(430), 690), (x(330), 660), (x(290), 780), (x(330), 860), (x(270), 940), (x(340), 1100), (x(700), 1100)], EIS, False); e.f([(x(700), 760), (x(480), 740), (x(400), 860), (x(440), 1000), (x(420), 1100), (x(700), 1100)], EIS2, False); [e.s([(x(a), b), (x(a - 40), b + 60), (x(a + 10), b + 120)], 9, EIS3) for a, b in ((560, 680), (450, 720), (380, 900))]
        p = P_(L, 1.08, (540 + v * 360, 540), lambda t, v=v: (-v * 26 * abs(math.sin(t * 5)), 0, 1, 0, 1)); p.s([(x(500), 520), (x(330), 520)], 50, ROT_, False, False); p.f([(x(340), 440), (x(340), 600), (x(210), 520)], ROT_, False)
def s25():      # Druck von allen Seiten
    L = grau(25, 1.15); eisfeld(L, 760, .8, 5); e = P_(L, 1.0, (540, 800), lambda t: (4 * math.sin(t * 23), 3 * math.sin(t * 31), 1, -.06 - .05 * weich(t / 2.5), 1)); endurance(e, form(540, 830, .62), False); presse(L); return L
def balken(L, k=1.0, s=1):
    """Balkenwerk im Schiffsbauch; biegt sich"""
    L += holz(s, .8, y=520); h = P_(L, .4); [h.f([(-80, y), (1160, y), (1160, y + 92), (-80, y + 92)], mal((96, 62, 44), .8 + .25 * (i % 2)), False) for i, y in enumerate(range(0, 1300, 96))]
def bogenbalken(e, x, w, bieg, c): p = e.f([(x - w, -60), (x + w, -60)] + [(x + w + bieg * math.sin(q), 1300 * q / math.pi) for q in np.linspace(0, math.pi, 16)] + [(x - w + bieg * math.sin(q), 1300 * q / math.pi) for q in np.linspace(math.pi, 0, 16)], c, False); [e.s([(x + d + bieg * math.sin(q), 1300 * q / math.pi) for q in np.linspace(.1, 3, 12)], 7, mal(c, .6)) for d in (-w * .5, 0, w * .5)]; e.s([(x + w * .86 + bieg * math.sin(q), 1300 * q / math.pi) for q in np.linspace(0, 3.14, 14)], w * .3, mal(c, .45), True, False)
def katze(e, f):
    c = (92, 88, 90); s = f.s; e.s(f([(80, 150), (170, 130), (180, 40), (150, -10)]), 32 * s, c); p = e.f(f([(-70, -20), (-90, 160), (90, 160), (84, 40), (50, -30)]), c); e.f(f([(-36, 30), (30, 30), (40, 160), (-46, 160)]), (222, 214, 200)); q = e.f(f([(-84, -120), (-96, -190), (-40, -160), (40, -160), (96, -190), (84, -120), (74, -40), (0, -10), (-74, -40)]), c, False); [e.s(f([(x, -156), (x * .8, -118)]), 9 * s, SCHWARZ) for x in (-26, 0, 26)]; [(e.f(f(kreis(v * 36, -92, 20, 18)), (214, 210, 90)), e.f(f(kreis(v * 36, -92, 6, 16)), SCHWARZ)) for v in (-1, 1)]; e.f(f([(-10, -64), (10, -64), (0, -52)]), (214, 120, 116), False); [e.s(f([(v * 20, -54 + k * 8), (v * 100, -64 + k * 20)]), 4 * s, WOLLE) for v in (-1, 1) for k in (0, 1)]
def s26():      # Zimmermann McNish mit Katze
    L = []; balken(L, 1, 26); e = P_(L, 1.0, (460, 1000), wipp(.012, 2)); mcnish(e, form(450, 580, 1.0), "offen", "ernst", 12); k = P_(L, 1.04, (860, 900), wipp(.02, 3)); kasten(k, 730, 880, 1160, 930, (150, 100, 64)); katze(k, form(870, 730, .95)); h = P_(L, 1.06, (200, 900), wipp(.06, 4)); h.s([(170, 960), (200, 620)], 28, (170, 120, 76), False, False); h.f([(90, 560), (290, 580), (286, 660), (84, 640)], (120, 128, 130), False); h.f(kreis(184, 850, 54, 48), HM["h"]); schild(P_(L, 1.08, (500, 940), auf_(.5)), form(450, 940), "Harry McNish", 300, 62, 84); return L
def s27():      # die Balken biegen sich
    L = []; balken(L, 1, 27)
    for j, (x, b) in enumerate(((130, 70), (400, 60), (680, -60), (950, -70))): e = P_(L, .8 + .05 * j, (x, 650), lambda t, b=b, j=j: (b * .5 * weich(t / 2.4) + 3 * math.sin(t * 27 + j), 0, 1, 0, 1)); bogenbalken(e, x - b * .3, 62, b * 1.5, (178, 120, 74))
    s_ = P_(L, 1.1, (540, 600), lambda t: (0, 0, 1, 0, weich((t - 1.0) / .2))); [s_.f([(x, y - 60), (x + 14, y - 12), (x + 60, y - 6), (x + 18, y + 14), (x + 4, y + 62), (x - 14, y + 14), (x - 58, y + 4), (x - 14, y - 14)], (255, 226, 140), False) for x, y in ((520, 560), (600, 720))]; return L
def s28():      # Rohrstock
    L = ocker(28, .95); e = P_(L, 1.0, (540, 560), lambda t: (0, 4 * math.sin(t * 20), 1, 0, 1)); q = [(190, 640), (330, 460), (540, 390), (750, 460), (890, 640)]; e.s([(x, y + 8) for x, y in q], 56, mal(BRAUN, .6), True, False); e.s(q, 44, (226, 184, 104), True, False); e.s([(x, y - 10) for x, y in q], 12, (250, 220, 150), True, False); [e.s([(x - a, y - b), (x + a, y + b)], 11, BRAUN, False, False) for x, y, a, b in ((330, 462, 14, 20), (540, 392, 0, 26), (750, 462, -14, 20))]
    for v in (-1, 1): g = P_(L, 1.04, (540 + v * 340, 680), lambda t, v=v: (-v * 12 * abs(math.sin(t * 3)), 0, 1, 0, 1)); x, y = 540 + v * 346, 640; arm(g, [(x + v * 200, 1150), (x + v * 90, 900), (x, y + 60)], 120, (104, 72, 60)); g.f(kreis(x, y + 14, 82, 78), SCHWARZ); g.f(kreis(x, y + 14, 74, 70), HM["h"]); [finger(g, [(x + v * 40, y - 34 + i * 34), (x - v * 46, y - 24 + i * 32)], 32, HM["h"]) for i in range(4)]
    return L
def s29():      # Wassereinbruch
    L = []; balken(L, 1, 29); e = P_(L, .7); [bogenbalken(e, x, 50, b, (160, 106, 66)) for x, b in ((130, 80), (950, -80))]; e.f([(400, 330), (560, 290), (690, 380), (660, 520), (470, 540), (380, 440)], SCHWARZ, False); [e.s(q, 12, SCHWARZ, False) for q in ([(400, 330), (300, 250), (260, 160)], [(690, 380), (800, 320), (880, 330)])]
    w = P_(L, .95, (540, 480), lambda t: (5 * math.sin(t * 11), 0, 1 + .03 * math.sin(t * 9), 0, 1)); p = w.f([(420, 380), (540, 340), (660, 400), (740, 620), (800, 960), (300, 960), (350, 620)], (70, 156, 160)); [w.s([(x, 420), (x + (x - 540) * .6, 640), (x + (x - 540) * .9, 940)], 18, EIS) for x in (440, 490, 545, 600, 645)]
    u = P_(L, 1.05, (540, 900), lambda t: (10 * math.sin(t * 2), 110 * (1 - weich(t / 2.6)), 1, .01 * math.sin(t * 3), 1)); X_ = np.arange(-100, 1200, 30); u.f([(x, 860 + 18 * math.sin(x * .02)) for x in X_] + [(1200, 2000), (-100, 2000)], PETROL, False); u.s([(x, 860 + 18 * math.sin(x * .02)) for x in X_], 14, EIS, False, False); u.f([(150, 850), (290, 830), (300, 900), (160, 920)], BRAUN, False); [u.f(kreis(x, 870, r, r * .5), EIS) for x, r in ((380, 50), (470, 70), (590, 76), (700, 56))]; return L
def s30():      # Schiff aufgeben
    L = grau(30, 1.1); eisfeld(L, 640, .85, 3); endurance(P_(L, .7, (760, 700)), form(800, 640, .5, False, -.22), False, bruch=True); e = P_(L, 1.0, (400, 1000), wipp(.012, 1.7)); shack(e, form(360, 620, .98), "eng", "schmerz", 12); h = P_(L, 1.05, (760, 1000), wipp(.05, 5)); hand_offen(h, 800, 860, -1, HS, (70, 84, 74), (-120, 420), 1.0); monat(L, "27. Oktober 1915", 190, 88, .3); return L
def s31():      # Zelte auf dem Eis
    L = rot(31, .85, y=560, k=.6); eisfeld(L, 700, .85, 7); endurance(P_(L, .6, (800, 700)), form(830, 700, .4, False, -.2), False, bruch=True); e = P_(L, .9); [zelt(e, form(x, y, s), c, .0) for x, y, s, c in ((210, 860, .62, ZELT), (560, 900, .74, OCKER))]; stehmann(P_(L, 1.0, (850, 1000)), 860, 990, .84, 2, "steht"); q = P_(L, 1.02, (380, 1000), wipp(.03, 4)); stehmann(q, 340, 1040, .8, 5, "zeigt"); return L
def s32():      # nur das Nötigste
    L = tag(32, .92); boden(L, 800, EIS2, .5); g = P_(L, .8); [g.f(kreis(x, y, r, r * .8), mal(EIS, k)) for x, y, r, k in ((250, 860, 200, .9), (120, 900, 160, 1), (400, 920, 150, 1))]; h = P_(L, .95, (270, 700)); h.f([(90, 640), (260, 600), (290, 760), (120, 800)], (140, 56, 54), False); h.f([(104, 640), (256, 606), (262, 634), (110, 668)], PAPIER, False); uhr(h, form(370, 700, .32)); h.s([(370, 700), (370, 648)], 7, TINTE, False, False); h.s([(370, 700), (400, 716)], 7, TINTE, False, False); [h.f(kreis(x, y, 26, 24), MESS) for x, y in ((210, 810), (262, 826), (316, 806), (180, 838), (300, 842))]; h.f([(400, 800), (430, 520), (450, 520), (470, 800)], (170, 120, 76), False); h.f(kreis(440, 800, 70, 56), (170, 120, 76)); h.f(kreis(440, 790, 20), SCHWARZ)
    kreuz(P_(L, 1.0, (290, 700), auf_(.7, .2)), 290, 700, 200, ROT_, 46); e = P_(L, 1.0, (790, 800), FH(.2)); e.f([(660, 560), (640, 760), (670, 880), (910, 880), (940, 760), (920, 560), (860, 500), (720, 500)], LODEN); e.f([(820, 510), (860, 500), (920, 560), (940, 760), (910, 880), (830, 880)], mal(LODEN, .6)); e.s([(650, 640), (790, 664), (934, 640)], 22, OCKER, True, False); e.f([(700, 490), (880, 490), (890, 430), (690, 430)], (206, 178, 130)); [e.s([(x, 660), (x, 880)], 15, OCKER, False, False) for x in (720, 860)]; e.f(kreis(790, 662, 28), MESS); return L
def s33():      # Boote ziehen
    L = grau(33, 1.25); m = P_(L, .4); [eisberg(m, x, 780, b, h, .72) for x, b, h in ((140, 240, 190), (720, 300, 240))]; eisfeld(L, 760, .9, 8, neig=-0); e = P_(L, 1.0, (400, 900), gang(26, 5, 5)); boot(e, form(230, 830, .84), 0); schlitten_ = e.s([(20, 916), (420, 916), (470, 884)], 18, BRAUN, True, False); [zieht(e, form(x, 800 + d, .84), c, 1, i % 2, seil=(430, 830)) for i, (x, d, c) in enumerate(((600, -14, LODEN), (740, 14, ROST), (880, -8, OCKER)))]; sturm(L, 2, 1100, 10, al=100, tiefe=1.2); return L
def s34():      # Blick zurück
    L = rot(34, .75, y=560, k=.6); eisfeld(L, 640, .75, 9); endurance(P_(L, .5, (560, 640)), form(560, 620, .5, False, -.3), False, bruch=True); reihe(L, 1170, 5, .84, 1.0, 120, 960, "steht", True, 1, wipp(.004, 1.5)); monat(L, "21. November 1915", 190, 86, .2); return L
def s35():      # sie versinkt
    L = rot(35, .62, y=460, k=.5); eisfeld(L, 700, .7, 10); k = P_(L, .7); k.f(kreis(540, 840, 440, 120, 40), EIS3); k.f(kreis(540, 850, 410, 100, 40), TIEFSEE); e = P_(L, .8, (540, 840), lambda t: (0, 130 * weich(t / 2.6), 1, .05 * weich(t / 2.6), 1)); endurance(e, form(500, 660, .62, False, .95), False, bruch=True)
    v = P_(L, .84); v.f([(130 + 0, 850), (330, 900), (540, 870), (760, 906), (950, 850), (900, 920), (540, 952), (180, 920)], TIEFSEE); v.f([(-80, 890), (110, 850), (240, 930), (540, 956), (840, 930), (980, 850), (1160, 890), (1160, 2000), (-80, 2000)], mal(EIS2, .7), False); [v.s([(x, 890), (x + 70, 902), (x + 150, 890)], 8, EIS2) for x in (260, 460, 660)]; return L
def s36():      # Lager auf der Scholle
    L = see(36, .95, y=300); wasser_(L, 520, (28, 98, 108), 7, .3); m = P_(L, .4); [eisberg(m, x, 560, b, h, .85) for x, b, h in ((160, 170, 160), (930, 140, 120))]; e = P_(L, .9, (540, 800), schwimm); scholle(e, 540, 790, 440, 5, .42, 1.0, 60); [zelt(e, form(x, y, s), c) for x, y, s, c in ((330, 740, .34, ZELT), (520, 700, .32, OCKER), (720, 740, .36, ZELT))]; [stehmann(e, x, y, .3, i) for i, (x, y) in enumerate(((240, 860), (400, 890), (460, 800), (600, 850), (660, 900), (800, 850), (860, 790)))]; return L
def s37():      # Treibende Scholle auf der Karte
    L = [grund((34, 108, 116), (18, 64, 76), 37, .3)]; k = P_(L, .7); k.f([(-80, 1300), (-80, 300), (60, 360), (150, 520), (260, 700), (300, 860), (460, 930), (700, 900), (1160, 960), (1160, 1300)], mal(EIS, .9)); k.s([(-80, 300), (60, 360), (150, 520), (260, 700), (300, 860), (460, 930), (700, 900), (1160, 960)], 13, EIS3); a = [(760, 800), (640, 700), (620, 560), (500, 440), (420, 260)]
    d = P_(L, .8); strichweg(d, a, ROST, 18, 11); b = P_(L, 1.0, (760, 800), lambda t: (-250 * weich(t / 1.9), -330 * weich(t / 1.9), 1, .1 * math.sin(t * 2), 1)); scholle(b, 760, 790, 130, 8, .7); zelt(b, form(750, 800, .22), OCKER); w = P_(L, .8); [w.s([(x, y), (x + 30, y - 12), (x + 60, y), (x + 90, y - 10)], 8, (110, 180, 176)) for x, y in ((820, 330), (900, 520), (200, 260), (720, 220), (880, 680))]; return L
def s38():      # Robbe und Pinguin
    L = tag(38, 1.05); eisfeld(L, 800, 1.0, 3); e = P_(L, 1.0, (330, 900), wipp(.015, 3)); robbe(e, form(340, 800, .95), 4); t1 = seit("Sie essen Robben", "und Pinguine"); p = P_(L, 1.04, (820, 960), lambda t: (0, 110 * (1 - weich((t - t1) / .2)) - 16 * abs(math.sin(max(0, t - t1) * 6)), 1, .04 * math.sin(t * 6), weich((t - t1 + .05) / .1))); pinguin(p, form(810, 690, .92), -9, True); return L
def s39():      # Strichliste
    L = ocker(39, .9); e = P_(L, .8, (540, 560)); p = e.f([(110, 200), (970, 190), (980, 960), (100, 970)], ZELT, False); [e.s([(x, 200), (x + 8, 960)], 6, mal(ZELT, .6), False, False) for x in (110, 400, 690, 970)]; e.text((540, 290), "April 1916", FB(100), TINTE)
    for i in range(12): x, y = 210 + (i % 4) * 190, 420 + (i // 4) * 176; q = P_(L, .85, (x + 50, y + 50), auf_(.1 + i * .1, .1)); [q.s([(x + k * 26, y), (x + k * 26 + 4, y + 112)], 14, (60, 44, 44), False) for k in range(4)]; q.s([(x - 26, y + 90), (x + 108, y + 20)], 14, ROT_, False)
    return L
def s40():      # die Scholle wird klein
    L = see(40, .8); wasser_(L, 500, (24, 88, 100), 8, .3); m = P_(L, 1.0, (540, 860), lambda t: (8 * math.sin(t * 1.6), 8 * math.sin(t * 2.1), 1, .02 * math.sin(t * 2), 1)); scholle(m, 540, 870, 250, 6, .4, 1.0, 50); [stehmann(m, x, y, .62, i) for i, x, y in ((0, 420, 850), (3, 540, 830), (1, 660, 850), (2, 480, 900), (4, 600, 905))]
    for v in (-1, 1): e = P_(L, 1.04, (540, 880), lambda t, v=v: (v * 120 * weich(t / 1.8), 20 * weich(t / 1.8), 1, v * .08 * weich(t / 1.8), 1)); scholle(e, 540 + v * 330, 890, 130, 11 + v, .45, .95, 40)
    return L
def s41():      # drei Boote
    L = grau(41, 1.2); woge(L, 640, (52, 112, 116), .5, 1.0, 0, 40, 260); boot(P_(L, .7, (760, 640), lambda t: (-20 * t, 14 * math.sin(t * 2), 1, .05 * math.sin(t * 1.8), 1)), form(780, 640, .72), 5, True); woge(L, 790, (34, 94, 102), .8, 1.1, 1.4, 44); boot(P_(L, .9, (300, 780), lambda t: (-20 * t, 16 * math.sin(t * 2 + 1), 1, .05 * math.sin(t * 1.8 + 2), 1)), form(310, 780, .9), 6, True); woge(L, 930, PETROL, .98, 1.2, .6, 44); b = P_(L, 1.02, (700, 930), lambda t: (-20 * t, 16 * math.sin(t * 2 + 3), 1, .05 * math.sin(t * 1.8 + 1), 1)); boot(b, form(720, 930, 1.05), 6); ruder(b, form(720, 930, 1.05)); woge(L, 1040, TIEFSEE, 1.1, 1.3, 2, 40); return L
def s42():      # völlig erschöpft
    L = grau(42, 1.05); woge(L, 760, (34, 94, 102), .5, 1.0, 0, 50); e = P_(L, 1.0, (540, 1000), lambda t: (10 * math.sin(t * 1.3), 12 * math.sin(t * 2), 1, .05 * math.sin(t * 1.3), 1)); person(e, form(240, 700, .82), 2, "zu", "ernst", 0, eis=True); person(e, form(840, 700, .82), 5, "zu", "ernst", 0, eis=True); person(e, form(540, 620, 1.0), 4, "eng", "schmerz", 0, eis=True); return L
def insel(L, k=1.0, y=800):
    e = P_(L, .5); e.f([(40, y), (90, y - 240), (180, y - 330), (240, y - 500), (330, y - 430), (420, y - 620), (520, y - 520), (610, y - 580), (700, y - 380), (800, y - 420), (900, y - 220), (1010, y - 160), (1060, y)], mal((92, 88, 92), k), False); e.f([(420, y - 620), (520, y - 520), (610, y - 580), (700, y - 380), (800, y - 420), (900, y - 220), (1010, y - 160), (1060, y), (560, y), (500, y - 240)], mal((58, 58, 66), k), False)
    [e.f(q, mal(EIS, k), False) for q in ([(240, y - 500), (330, y - 430), (300, y - 360), (250, y - 400), (196, y - 340)], [(420, y - 620), (520, y - 520), (490, y - 440), (430, y - 490), (370, y - 440)], [(610, y - 580), (672, y - 440), (610, y - 470), (560, y - 420), (550, y - 548)], [(800, y - 420), (862, y - 296), (800, y - 330), (746, y - 296), (730, y - 390)], [(120, y - 120), (300, y - 260), (380, y - 100), (460, y), (100, y)])]; return e
def s43():      # Elephant Island
    L = grau(43, 1.3); wasser_(L, 780, (34, 94, 102), 9, .3); insel(L, 1.0, 830); woge(L, 860, PETROL, .8, 1.1, 0, 40); b = P_(L, 1.0, (300, 930), lambda t: (22 * t, 12 * math.sin(t * 2), 1, .05 * math.sin(t * 1.8), 1)); boot(b, form(320, 910, .62), 6); woge(L, 980, TIEFSEE, 1.05, 1.2, 2, 36); monat(L, "Elephant Island", 190, 92, .5); return L
def strand(L, y=800, k=1.0): b = P_(L, .6); kasten(b, -80, y, 1160, 2000, mal((104, 100, 98), k)); r = np.random.default_rng(4); [b.f(kreis(r.uniform(-20, 1100), y + 20 + u * 330, 22 + 40 * u, 12 + 20 * u), mal((132, 126, 120) if i % 2 else (82, 80, 84), k)) for i, u in enumerate(np.linspace(0, 1, 60))]
def s44():      # endlich an Land
    L = rot(44, 1.05, k=.7); insel(L, .85, 800); strand(L, 780); reihe(L, 1000, 4, .92, 1.0, 170, 910, "jubelt", False, 0, lambda t: (0, -22 * abs(math.sin(t * 5)), 1, 0, 1)); return L
def s45():      # Stiefel auf Fels
    L = ocker(45, .9); strand(L, 620, 1.0); e = P_(L, 1.0, (540, 800), lambda t: (0, -70 * (1 - weich(t / .25)), 1, 0, 1)); fuesse(e, 540, 850, 1.05); return L
def s46():      # kein Schiff am Horizont
    L = grau(46, 1.35); wasser_(L, 620, (62, 116, 118), 5, .3); strand(L, 860, .9); e = P_(L, 1.0, (330, 1000), wipp(.012, 1.4)); stehmann(e, 300, 1080, 1.25, 0, "zeigt", True); f = form(300, 1080, 1.25); q = P_(L, 1.02, (760, 480), lambda t: (0, -8 * math.sin(t * 3), 1, 0, weich((t - .4) / .3))); sprech(q, 560, 250, 980, 500, 380, 520); endurance(q, form(760, 440, .2)); kreuz(P_(L, 1.05, (765, 375), auf_(1.3, .2)), 765, 375, 96, ROT_, 28); return L
def s47():      # einer muss Hilfe holen
    L = ocker(47, 1.0, k=.7); insel(L, .8, 1000); e = P_(L, .92, (540, 1000), wipp(.006, 1.5)); [person(e, form(x, y, .62), i, "gross", "ernst", b) for i, x, y, b in ((0, 150, 640, 9), (3, 930, 640, -9))]; t1 = seit("Wenn jemand sie", "muss einer"); s_ = P_(L, 1.0, (540, 1000), lambda t: (0, 60 * (1 - weich(t / .5)), .94 + .06 * weich((t - t1) / .4), 0, 1)); shack(s_, form(540, 660, 1.0), "eng", "ernst", 0); return L
def s48():      # das stürmischste Meer
    L = grau(48, .85); sturm(L, 2, 1500, 12, al=110, tiefe=.3); woge(L, 700, (40, 88, 96), .4, 1.2, 0, 70, 340); e = P_(L, .8, (500, 700), lambda t: (-50 * t + 40, -20 * weich(t / 2), 1 + .03 * t, -.03 * t, 1)); p = e.f([(-300, 1200), (-120, 900), (120, 560), (360, 330), (620, 270), (800, 340), (860, 470), (800, 560), (730, 500), (640, 500), (580, 620), (640, 820), (900, 980), (1400, 1100), (1400, 1500), (-300, 1500)], (26, 100, 110)); e.in_(p, [(300, 420), (560, 360), (640, 500), (580, 620), (640, 820), (900, 980), (400, 1100), (300, 700)], (18, 66, 78)); [e.s(q, 18, (110, 190, 186)) for q in ([(-60, 960), (200, 620), (470, 420)], [(60, 1000), (290, 700), (500, 500)], [(200, 1060), (380, 800), (520, 610)])]
    [e.f(kreis(x, y, r, r * .8), EIS) for x, y, r in ((360, 330, 40), (440, 300, 50), (530, 276, 54), (620, 270, 60), (710, 296, 60), (790, 350, 56), (840, 430, 50), (836, 510, 44), (780, 556, 36), (720, 510, 26))]; [e.f(kreis(x, y, r), EIS) for x, y, r in ((900, 400, 14), (930, 500, 18), (880, 600, 12), (820, 640, 16), (740, 600, 10), (700, 210, 12), (560, 200, 10))]; b = P_(L, 1.0, (800, 860), lambda t: (0, 14 * math.sin(t * 2.4), 1, .18 + .08 * math.sin(t * 2), 1)); boot(b, form(800, 850, .42), 6, True); woge(L, 930, PETROL, 1.05, 1.5, 1, 60, 280); return L
def s49():      # knapp sieben Meter
    L = ocker(49, .95); e = P_(L, .95, (540, 700)); e.f([(150, 210), (940, 190), (950, 970), (140, 985)], PAPIER, False); [e.s([(150, y), (940, y - 14)], 3, (196, 184, 160), False, False) for y in range(280, 960, 70)]; b = P_(L, 1.0, (540, 640), FH(.05)); boot(b, form(540, 690, 1.3), 6); m = P_(L, 1.03, (540, 860), auf_(.6)); m.s([(214, 860), (870, 860)], 13, ROT_, False, False); [m.f([(x, 860), (x - v * 44, 834), (x - v * 44, 886)], ROT_, False) for x, v in ((206, -1), (878, 1))]; m.text((540, 340), "6,9 Meter", FB(124), ROT_); return L
def s50():      # geht das gut?
    L = polarn(50, 1.2, x=540, y=300, k=.6); sterne(L, 16, 8, 420); a = P_(L, .2); a.f(kreis(790, 270, 74, n=36), (232, 236, 208)); woge(L, 720, (28, 82, 96), .5, 1.0, 0, 60, 330); woge(L, 830, (22, 70, 84), .8, 1.2, 1.4, 60, 300); b = P_(L, 1.0, (540, 800), lambda t: (20 * math.sin(t * .9), 36 * math.sin(t * 1.9), 1, .16 * math.sin(t * 1.5), 1)); boot(b, form(540, 800, 1.0), 6, True); woge(L, 930, TIEFSEE, 1.05, 1.4, .5, 60, 320); return L
def s51():      # Shackleton im Boot
    L = grau(51, 1.2, k=.5); strahlen(L, 540, 640, (128, 150, 140), .06); woge(L, 860, (34, 94, 102), .5, 1.1, 0, 70, 330); e = P_(L, 1.0, (540, 1000), lambda t: (12 * math.sin(t * 1.1), 14 * math.sin(t * 1.8), 1, .035 * math.sin(t * 1.3), 1)); shack(e, form(540, 640, 1.06), "eng", "ernst", 4, mantel=(150, 96, 52)); sturm(L, 2, 900, 8, al=90, tiefe=1.2); return L


PLAN = [("s01", None, "schnee", "hart"), ("s02", "und niemand weiß", "", "hart"), ("s03", "Ernest Shackleton muss", "gold", "blende"), ("s04", "achtundzwanzig Männer beantworten", "", "schlag"), ("s05", "Der Polarforscher will", "", "hart"), ("s06", "zu Fuß durchqueren", "schnee", "hart"), ("s07", "Sein Schiff heißt", "", "hart"), ("s08", "Der Kapitän Frank", "", "hart"), ("s09", "Sie ist zweifellos", "gold", "blende"), ("s10", "das je gebaut", "gold", "schlag"),
        ("s11", "Im Dezember neunzehnhundertvierzehn", "", "tinte"), ("s12", "Schon nach wenigen", "", "hart"), ("s13", "Bis zu ihrem", "", "hart"), ("s14", "aber die Endurance", "schnee", "hart"), ("s15", "Also warten sie", "schnee", "blende"), ("s16", "Im Winter geht", "", "hart"), ("s17", "Ein Funkgerät mit", "staub", "hart"), ("s18", "Damit niemand verzweifelt", "schnee", "hart"), ("s19", "achtet Shackleton auf", "staub", "hart"), ("s20", "Die Männer spielen", "", "schlag"), ("s21", "und trainieren die", "schnee", "hart"),
        ("s22", "Im Frühling hoffen", "gold", "blende"), ("s23", "dass das Eis", "", "hart"), ("s24", "Es bricht tatsächlich", "", "schlag"), ("s25", "aber es drückt", "", "hart"), ("s26", "Der Zimmermann Harry", "staub", "hart"), ("s27", "wie sich die", "staub", "hart"), ("s28", "Wie ein Stück", "", "schlag"), ("s29", "Ende Oktober läuft", "", "hart"), ("s30", "dass Shackleton das", "schnee", "hart"), ("s31", "Die Männer stellen", "schnee", "blende"), ("s32", "Mitnehmen dürfen sie", "", "hart"), ("s33", "denn jedes Kilo", "schnee", "hart"),
        ("s34", "Ein paar Wochen", "schnee", "blende"), ("s35", "wie die Endurance", "", "hart"), ("s36", "Jetzt leben achtundzwanzig", "", "tinte"), ("s37", "die langsam durchs", "", "hart"), ("s38", "Sie essen Robben", "", "hart"), ("s39", "Fast ein halbes", "", "hart"), ("s40", "bis die Scholle", "", "hart"), ("s41", "Da steigen sie", "", "hart"), ("s42", "und erreichen völlig", "schnee", "hart"), ("s43", "eine unbewohnte Insel", "nebel", "hart"),
        ("s44", "Zum ersten Mal", "gold", "schlag"), ("s45", "stehen sie wieder", "", "hart"), ("s46", "Aber hier kommt", "", "blende"), ("s47", "Wenn jemand sie", "", "hart"), ("s48", "und zwar über", "regen", "schlag"), ("s49", "in einem Boot", "", "hart"), ("s50", "Ob das gut", "", "tinte"), ("s51", "Folge uns", "regen", "hart")]
ZITATE = [("Sie ist zweifellos", "wurde", "Kapitän Frank Worsley", "über die Endurance"), ("Wie ein Stück", "Rohrstock", "Harry McNish, Zimmermann,", "über die Eichenbalken")]
TITEL = ("s03", [("SHACKLETON", 170, "GARABD.TTF", 100, 8, False), ("TEIL 1: GEFANGEN IM EIS", 266, "GARABD.TTF", 54, 5, True)]); SCHLUSS = [("Teil 2", 150, "GARAIT.TTF", 92, 0, False), ("DAS RETTUNGSBOOT", 254, "GARABD.TTF", 72, 6, True)]
ZEITEN = {}; STOESSE = [("haben sie nicht", 0, 0)]; ERSETZEN = {"neunzehnhundertvierzehn": "1914", "achtundzwanzig": "28"}; STICH = (1.0, 1.02, 1.0)
