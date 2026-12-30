"""Napoleon kommt zurück, Teil 1: Kaiserblau, Schneeweiß und Siegelrot. Eigene Figuren: Napoleon, Ludwig XVIII., Marschall Ney, Linieninfanterie, Schimmel; Elba, Brigg, Alpenzug, eiserner Käfig, Kutsche, Frankreichkarte. Schriftstücke sind nachempfunden."""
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
MESS, WEIN_ = (226, 178, 86), (178, 42, 50)
TRI_B, TRI_R, WEISS = (44, 78, 160), (200, 44, 48), (240, 236, 226)
MANTEL, GRUEN, UNIB, HUTS = (138, 140, 148), (46, 84, 66), (44, 66, 128), (32, 28, 40)
SN, SN2 = (226, 234, 242), (150, 172, 200)
kaiser = lambda s=3, h=1.0, **a: neu((70, 112, 188), (26, 36, 88), s, h, **dict(dict(c=(200, 220, 255)), **a))
eis = lambda s=5, h=1.0, **a: neu((186, 208, 228), (96, 122, 164), s, h, **dict(dict(c=(240, 246, 255), k=.4), **a))
siegel = lambda s=7, h=1.0, **a: neu((196, 60, 58), (84, 22, 36), s, h, **a)
senf = lambda s=9, h=1.0, **a: neu((236, 190, 96), (150, 98, 48), s, h, **a)
meer = lambda s=11, h=1.0, **a: neu((130, 204, 206), (42, 112, 140), s, h, **a)
sturm = lambda s=13, h=1.0, **a: neu((104, 114, 132), (44, 48, 66), s, h, **dict(dict(c=(200, 210, 230)), **a))
nachtm = lambda s=15, h=1.0, **a: neu((40, 56, 112), (16, 20, 50), s, h, **dict(dict(c=(200, 214, 255)), **a))
stein_ = lambda s=17, h=1.0, **a: neu((214, 200, 178), (126, 108, 104), s, h, **a)
HN = dict(h=(240, 206, 178), s=(176, 124, 108), t=(52, 34, 46), l=(170, 82, 78), b=(46, 32, 34)); NHAAR = (58, 40, 38)
HL_ = dict(h=(244, 200, 180), s=(196, 132, 126), t=(92, 54, 66), l=(184, 78, 80), b=(190, 182, 178)); LHAAR = (224, 220, 214)
HNE = dict(h=(240, 194, 162), s=(178, 114, 92), t=(56, 32, 40), l=(170, 80, 70), b=(142, 66, 34)); NEHAAR = (176, 84, 40)


# ── Figuren ──
def kokarde(e, x, y, r, tri=True):
    for q, c in ((1.12, SCHWARZ), (1, TRI_R if tri else WEISS), (.7, WEISS), (.38, TRI_B if tri else (206, 200, 190))): e.f(kreis(x, y, r * q), c)
def zweispitz(e, f, seite=1):
    P = [(-262, -62), (-232, -150), (-136, -246), (0, -292), (136, -246), (232, -150), (262, -62), (176, -100), (90, -128), (0, -136), (-90, -128), (-176, -100)]; s = f.s
    e.f(f([(x * 1.03, (y + 160) * 1.05 - 160) for x, y in P]), (112, 112, 130)); p = e.f(f(P), HUTS); e.in_(p, f([(seite * 60, -400), (seite * 60, 0), (seite * 400, 0), (seite * 400, -400)]), mal(HUTS, .5), False); e.s(f([(-240, -110), (-136, -226), (0, -270), (100, -240)]), 8 * s, (92, 90, 110)); X, Y = f([(-84, -196)])[0]; kokarde(e, X, Y, 34 * s)
def napoleon(e, f, augen="offen", mund="ernst", blickx=0, seite=1, hut_=True, koerper=True, hand=False, krone_=False):
    """Zweispitz, dunkle Stirnlocke, grauer Mantel über grüner Uniform mit weißer Weste"""
    s = f.s
    if koerper:
        hals(e, f, HN); gewand(e, f, MANTEL, seite, mal(MANTEL, .8)); q = e.f(f([(-92, 232), (92, 232), (150, 480), (170, 1400), (-170, 1400), (-150, 480)]), GRUEN, False); e.in_(q, f([(40, 200), (60, 1400), (300, 1400), (300, 200)]), mal(GRUEN, .6), False)
        e.f(f([(-60, 232), (60, 232), (96, 520), (100, 1400), (-100, 1400), (-96, 520)]), WEISS, False); [e.f(f(kreis(0, y, 11)), MESS) for y in range(360, 1200, 90)]; e.f(f([(-84, 170), (84, 170), (100, 262), (0, 292), (-100, 262)]), WEISS); [e.s(f([(-80, y), (0, y + 22), (80, y)]), 5 * s, (170, 164, 170)) for y in (206, 236)]
        for v in (-1, 1): e.f(f([(v * 92, 220), (v * 196, 262), (v * 204, 420), (v * 150, 640), (v * 116, 460)]), mal(MANTEL, 1.22 if v != seite else .62), False)
        e.f(f(kreis(-168, 480, 30)), MESS); e.f(f(kreis(-168, 480, 17)), WEISS); e.f(f([(-184, 400), (-152, 400), (-158, 452), (-178, 452)]), TRI_R, False)
        if hand: a = f([(318, 440), (330, 660), (200, 640), (70, 530)]); arm(e, a, 128 * s, mal(MANTEL, .8)); e.f(f(kreis(48, 516, 58, 50)), SCHWARZ); e.f(f(kreis(48, 516, 52, 44)), HN["h"]); e.f(f([(-10, 452), (26, 452), (20, 590), (-14, 590)]), WEISS, False)
    kopf(e, f, HN, seite, augen, mund, blickx, 1.03)
    for v in (-1, 1): e.f(f([(v * 122, -120), (v * 104, -60), (v * 106, 26), (v * 128, 16), (v * 136, -60)]), NHAAR)
    p = e.f(f([(-124, -60), (-134, -130), (-84, -198), (0, -212), (84, -198), (134, -130), (124, -60), (96, -112), (40, -128), (-2, -74), (-22, -122), (-90, -110)]), NHAAR); e.rillen(p, 1.2, 22 * s, 6 * s, mal(NHAAR, 1.7), 0, .5, 5)
    if hut_: zweispitz(e, f, seite)
def krone(e, f, c=MESS): e.f(f([(-124, 0), (-150, -160), (-76, -86), (0, -196), (76, -86), (150, -160), (124, 0)]), c, False); e.f(f([(20, 0), (20, -168), (76, -86), (150, -160), (124, 0)]), mal(c, .72), False); [e.f(f(kreis(x, y, 17)), TRI_R) for x, y in ((-150, -164), (0, -200), (150, -164))]; e.f(f([(-128, -34), (128, -34), (126, 8), (-126, 8)]), mal(c, .8), False); [e.f(f(kreis(x, -13, 11)), c2) for x, c2 in ((-70, TRI_B), (0, TRI_R), (70, TRI_B))]
def lilie(e, x, y, s, c=MESS):
    f = form(x, y, s); e.f(f([(0, -50), (17, -14), (9, 22), (-9, 22), (-17, -14)]), c); [e.s(f([(v * 7, 16), (v * 20, -20), (v * 42, -22), (v * 40, 2)]), 14 * s, c) for v in (-1, 1)]; e.f(f([(-28, 16), (28, 16), (28, 27), (-28, 27)]), c, False); e.f(f([(-7, 26), (7, 26), (14, 48), (-14, 48)]), c, False)
def ludwig(e, f, augen="offen", mund="ernst", blickx=0, seite=1, kr=True, koerper=True, schweiss=False):
    """Ludwig der Achtzehnte: schwer, gepudertes Haar, blaue Schärpe, Hermelin"""
    s = f.s
    if koerper:
        gewand(e, f, (52, 62, 124), seite, WEISS); e.f(f([(-120, 210), (-400, 300), (-470, 640), (-300, 560), (0, 420), (300, 560), (470, 640), (400, 300), (120, 210)]), WEISS); [e.f(f([(x - 8, y - 12), (x + 8, y - 12), (x + 3, y + 22), (x - 3, y + 22)]), TINTE) for x, y in ((-340, 400), (-240, 350), (-180, 430), (-300, 500), (240, 350), (340, 400), (180, 430), (300, 500))]; e.f(f([(-100, 160), (100, 160), (130, 270), (0, 318), (-130, 270)]), WEISS); lilie(e, *f([(0, 410)])[0], 1.0 * s)
    for v in (-1, 1): e.f(f([(v * 118, -120), (v * 176, -90), (v * 186, 10), (v * 160, 92), (v * 118, 70)]), LHAAR if v != seite else mal(LHAAR, .72)); [e.s(f([(v * 126, y), (v * 156, y + 14), (v * 182, y)]), 8 * s, mal(LHAAR, .6)) for y in (-60, -14, 34)]
    e.f(f([(-120, 60), (-128, 140), (-80, 214), (0, 236), (80, 214), (128, 140), (120, 60)]), HL_["s"]); kopf(e, f, HL_, seite, augen, mund, blickx, 1.16); e.s(f([(-70, 186), (0, 214), (70, 186)]), 9 * s, HL_["s"])
    e.f(f([(-134, -60), (-140, -140), (-70, -196), (0, -206), (70, -196), (140, -140), (134, -60), (70, -124), (0, -134), (-70, -124)]), LHAAR)
    if kr: krone(e, form(*f([(0, -136)])[0], s))
    if schweiss: [e.f(f([(x, y - 26), (x + 14, y + 4), (x, y + 18), (x - 14, y + 4)]), (170, 214, 244)) for x, y in ((-104, -52), (96, -20), (-124, 52))]
def ney(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Marschall: rotes Haar, Koteletten, hoher goldbestickter Kragen"""
    s = f.s
    if koerper:
        gewand(e, f, (36, 48, 98), seite, (36, 48, 98)); [e.s(f([(v * 60, 330), (v * 76, 700), (v * 70, 1100)]), 24 * s, MESS, True, False) for v in (-1, 1)]; [e.f(f(kreis(v * 32, y, 12)), MESS) for v in (-1, 1) for y in range(380, 1100, 86)]
        for v in (-1, 1): e.f(f([(v * 180, 226), (v * 330, 280), (v * 350, 340), (v * 200, 316)]), MESS if v != seite else mal(MESS, .7)); [e.s(f([(v * (216 + i * 26), 318 + i * 5), (v * (222 + i * 27), 392 + i * 6)]), 13 * s, MESS if v != seite else mal(MESS, .7), False, False) for i in range(6)]
        e.s(f([(-250, 290), (0, 560), (200, 800)]), 62 * s, TRI_R, False, False); e.f(f([(-104, 140), (-60, 206), (60, 206), (104, 140), (118, 262), (0, 312), (-118, 262)]), (36, 48, 98), False); e.s(f([(-108, 250), (0, 298), (108, 250)]), 14 * s, MESS); e.f(f([(-46, 196), (46, 196), (24, 262), (-24, 262)]), WEISS)
    kopf(e, f, HNE, seite, augen, mund, blickx, 1.0)
    for v in (-1, 1): e.f(f([(v * 122, -110), (v * 92, -40), (v * 78, 70), (v * 104, 104), (v * 126, 40), (v * 138, -40)]), NEHAAR if v != seite else mal(NEHAAR, .7))
    p = e.f(f([(-126, -40), (-156, -110), (-120, -196), (-60, -226), (0, -212), (56, -236), (122, -196), (156, -110), (126, -40), (104, -108), (50, -140), (0, -116), (-50, -140), (-104, -104)]), NEHAAR); e.rillen(p, 1.0, 22 * s, 7 * s, mal(NEHAAR, 1.5), 0, .6, 5); [e.s(f([(x, -140), (x + 26, -172), (x + 6, -200)]), 8 * s, mal(NEHAAR, .55)) for x in (-90, -40, 14, 66)]
def tschako(e, f, tri=False, kok=True, seite=1):
    p = e.f(f([(-118, -92), (-132, -300), (132, -300), (118, -92)]), HUTS, False); e.in_(p, f([(seite * 40, -400), (seite * 40, 0), (seite * 200, 0), (seite * 200, -400)]), mal(HUTS, .5), False); e.f(f([(-138, -318), (138, -318), (134, -286), (-134, -286)]), (84, 78, 92), False); e.f(f([(-140, -100), (0, -74), (140, -100), (116, -62), (0, -40), (-116, -62)]), (18, 16, 24)); e.f(f([(-52, -176), (0, -212), (52, -176), (36, -118), (-36, -118)]), MESS); kok and kokarde(e, *f([(0, -262)])[0], 32 * f.s, tri)
def krieger(e, f, augen="offen", mund="ernst", blickx=0, seite=1, haar=(70, 48, 40), tri=False, bart_=True, koerper=True, kok=True):
    """Soldat der Linie, Brustbild"""
    s = f.s; mann(e, f, seite, augen, mund, blickx, UNIB, haar, HR, koerper=koerper)
    if koerper: e.f(f([(-70, 262), (70, 262), (130, 420), (110, 1400), (-110, 1400), (-130, 420)]), WEISS, False); [e.s(f([(v * 250, 290), (0, 620), (-v * 230, 900)]), 54 * s, mal(WEISS, k), False, False) for v, k in ((1, .84), (-1, .97))]; e.f(f([(-92, 180), (92, 180), (104, 262), (0, 296), (-104, 262)]), TRI_R); [e.f(f([(v * 200, 250), (v * 330, 290), (v * 360, 360), (v * 230, 330)]), TRI_R) for v in (-1, 1)]
    if bart_: e.f(f([(0, 80), (40, 76), (84, 96), (110, 74), (96, 118), (50, 122), (0, 106), (-50, 122), (-96, 118), (-110, 74), (-84, 96), (-40, 76)]), haar)
    tschako(e, f, tri, kok, seite)
def fuss(e, x, y, s=1.0, art="wacht", hinten=False, tri=False, farbe=UNIB, muetze=HUTS):
    """Soldat ganz, Füße bei y, rund 640 hoch. art: wacht, jubel, marsch"""
    f = form(x, y, s); d = 22 if art == "marsch" else 0
    for v in (-1, 1): e.f(f([(v * 8, -260), (v * 62, -260), (v * 56 + d * v, -60), (v * 18 + d * v, -60)]), WEISS if v < 0 else mal(WEISS, .72), False); e.f(f([(v * 14 + d * v, -90), (v * 60 + d * v, -90), (v * 66 + d * v, 0), (v * 12 + d * v, 0)]), SCHWARZ, False)
    p = e.f(f([(-40, -480), (-88, -456), (-78, -330), (-86, -220), (86, -220), (78, -330), (88, -456), (40, -480)]), farbe); e.in_(p, f([(34, -500), (34, -200), (200, -200), (200, -500)]), mal(farbe, .6), False)
    if hinten: e.f(f([(-54, -430), (54, -430), (54, -320), (-54, -320)]), (120, 78, 56), False)
    else: e.f(f([(-22, -460), (22, -460), (30, -240), (-30, -240)]), WEISS, False)
    [e.s(f([(v * 66, -462), (-v * 60, -260)]), 15 * s, WEISS, False, False) for v in (-1, 1)]
    if art == "jubel":
        e.s(f([(-70, -440), (-130, -540), (-104, -660)]), 38 * s, farbe, True, False); e.f(f(kreis(-102, -676, 21)), HR["h"]); e.s(f([(70, -440), (134, -540), (120, -640)]), 38 * s, mal(farbe, .7), True, False); e.f(f(kreis(120, -656, 21)), HR["h"])
    else: e.s(f([(74, -440), (112, -350), (96, -270)]), 38 * s, mal(farbe, .7), True, False); e.s(f([(-74, -440), (-110, -350), (-92, -280)]), 38 * s, farbe, True, False); e.s(f([(102, -200), (112, -690)]), 15 * s, (106, 66, 48), False, False); e.s(f([(111, -640), (115, -800)]), 7 * s, (206, 216, 228), False, False); e.f(f(kreis(102, -280, 21)), HR["h"])
    e.f(f(kreis(0, -520, 44, 52)), NHAAR if hinten else HR["h"]); hinten or [e.f(f(kreis(v * 17, -516, 6)), SCHWARZ) for v in (-1, 1)]
    if not hinten: e.s(f([(-20, -492), (0, -488), (20, -492)]), 7 * s, SCHWARZ) if art != "jubel" else e.f(f(kreis(0, -488, 14, 11)), (60, 14, 20))
    e.f(f([(-50, -536), (-56, -628), (56, -628), (50, -536)]), muetze, False); e.f(f([(-52, -548), (52, -548), (46, -528), (-46, -528)]), mal(muetze, .5), False); hinten or kokarde(e, *f([(0, -596)])[0], 16 * s, tri)
def nap(e, x, y, s=1.0, hinten=False, arme="tief", schritt=0):
    """Napoleon ganz, Füße bei y, rund 560 hoch"""
    f = form(x, y, s)
    for v in (-1, 1): e.f(f([(v * 12 + v * schritt, -120), (v * 58 + v * schritt, -120), (v * 60 + v * schritt, 0), (v * 8 + v * schritt, 0)]), SCHWARZ, False)
    p = e.f(f([(-40, -430), (-100, -400), (-104, -260), (-134, -80), (134, -80), (104, -260), (100, -400), (40, -430)]), MANTEL); e.in_(p, f([(40, -500), (50, 0), (200, 0), (200, -500)]), mal(MANTEL, .62), False)
    if hinten: e.s(f([(0, -330), (0, -84)]), 7 * s, mal(MANTEL, .45)); e.s(f([(-70, -270), (70, -270)]), 10 * s, mal(MANTEL, .5), False, False)
    else: e.f(f([(-32, -420), (32, -420), (44, -90), (-44, -90)]), WEISS, False); [e.f(f(kreis(0, y_, 6)), MESS) for y_ in (-360, -300, -240)]
    if arme == "offen": [e.s(f([(v * 80, -380), (v * 160, -330), (v * 240, -370)]), 48 * s, MANTEL if v < 0 else mal(MANTEL, .7), True, False) for v in (-1, 1)]; [e.f(f(kreis(v * 250, -374, 24)), HN["h"]) for v in (-1, 1)]
    elif arme == "hoch": e.s(f([(80, -380), (140, -460), (128, -580)]), 48 * s, mal(MANTEL, .8), True, False); e.f(f(kreis(128, -596, 25)), HN["h"]); e.s(f([(-80, -380), (-120, -290), (-90, -220)]), 48 * s, MANTEL, True, False)
    else: [e.s(f([(v * 80, -380), (v * 122, -290), (v * (40 if hinten else 90), -230)]), 46 * s, mal(MANTEL, .84 if v < 0 else .56), True, False) for v in (-1, 1)]
    if hinten: [e.f(f(kreis(v * 45, -458, 11, 17)), HN["s"]) for v in (-1, 1)]; e.f(f([(-34, -440), (34, -440), (52, -394), (-52, -394)]), HN["s"], False)
    else: e.f(f(kreis(0, -472, 55, 50)), NHAAR)
    e.f(f(kreis(0, -468, 46, 54)), (40, 28, 30) if hinten else HN["h"])
    if hinten: e.f(f([(-62, -414), (0, -400), (62, -414), (72, -376), (0, -362), (-72, -376)]), mal(MANTEL, 1.2))
    if not hinten: [e.f(f(kreis(v * 17, -462, 6)), SCHWARZ) for v in (-1, 1)]; e.s(f([(-15, -438), (15, -438)]), 6 * s, SCHWARZ)
    g = form(*f([(0, -458)])[0], s * .42); zweispitz(e, g)
def schimmel(e, f, reiter=True, lauf=1, c=(226, 224, 226)):
    """Weißes Pferd im Galopp nach rechts mit Reiter; Hufe bei 0"""
    s = f.s; d = mal(c, .62)
    for P, k in (([(-150, -230), (-230, -130), (-330, -60)], d), ([(150, -230), (260, -190), (330, -90)], d), ([(-110, -220), (-190, -90), (-140, 0)], c), ([(120, -220), (220, -120), (190, -10)], c)): e.s(f(P), 46 * s, k, True, False); e.f(f(kreis(P[-1][0], P[-1][1], 25, 20)), SCHWARZ)
    e.f(f([(-190, -330), (-280, -340), (-380, -250), (-350, -230), (-260, -270), (-190, -270)]), mal(c, .8)); p = e.f(f([(-200, -350), (-60, -370), (120, -372), (190, -320), (180, -230), (60, -190), (-120, -190), (-210, -240)]), c); e.in_(p, f([(-300, -250), (300, -250), (300, 0), (-300, 0)]), d, False)
    e.f(f([(90, -340), (190, -500), (260, -550), (290, -470), (210, -270)]), c); e.f(f([(226, -560), (300, -570), (396, -470), (384, -424), (330, -430), (260, -470)]), c); e.f(f([(236, -550), (238, -610), (262, -560)]), c, False); e.f(f(kreis(302, -512, 9)), SCHWARZ); e.f(f([(230, -560), (160, -500), (90, -380), (60, -350), (140, -370), (220, -480)]), mal(c, .74)); e.s(f([(370, -450), (240, -400), (110, -430)]), 8 * s, (96, 50, 44))
    if reiter:
        e.f(f([(-80, -390), (90, -390), (70, -300), (-70, -290)]), TRI_R); g = lambda P: f([(x - 10, y - 330) for x, y in P]); e.s(g([(20, -60), (70, 20), (50, 130)]), 50 * s, SCHWARZ, True, False); q = e.f(g([(-40, -260), (-90, -230), (-130, 20), (-180, 90), (60, 40), (70, -120), (60, -230), (30, -260)]), MANTEL); e.in_(q, g([(-200, -20), (100, -60), (100, 200), (-200, 200)]), mal(MANTEL, .66), False); e.s(g([(20, -210), (70, -140), (130, -110)]), 40 * s, mal(MANTEL, .8), True, False); e.f(g(kreis(0, -300, 44, 50)), HN["h"]); e.f(g(kreis(22, -300, 6)), SCHWARZ); zweispitz(e, form(*g([(0, -290)])[0], s * .42))


# ── Dinge und Orte ──
def fahne(e, f, C=(TRI_B, WEISS, TRI_R), lang=700, b=330, h=210, lil=False):
    e.s(f([(0, 0), (0, -lang)]), 16 * f.s, (98, 62, 48), False, False); e.f(f(kreis(0, -lang - 8, 15)), MESS); w = lambda x: 16 * math.sin(x / b * 5.5)
    for i, c in enumerate(C): xs = np.linspace(8 + b * i / len(C), 8 + b * (i + 1) / len(C), 8); e.f(f([(x, -lang + 10 + w(x)) for x in xs] + [(x, -lang + 10 + h + w(x)) for x in xs[::-1]]), c, False)
    if lil: [lilie(e, *f([(x, -lang + 10 + y + w(x))])[0], .8 * f.s) for x, y in ((80, 66), (180, 66), (280, 66), (130, 150), (230, 150))]
FR = [(20, -430), (110, -372), (230, -310), (370, -262), (344, -110), (252, 0), (308, 64), (290, 170), (330, 256), (232, 326), (130, 300), (44, 322), (-8, 400), (-130, 388), (-272, 350), (-250, 200), (-238, 90), (-310, 10), (-434, -78), (-440, -132), (-300, -172), (-232, -150), (-222, -262), (-182, -252), (-160, -204), (-110, -262), (-78, -330), (-10, -400)]
ORTE = dict(kueste=(306, 280), grenoble=(236, 112), lyon=(160, 30), auxerre=(66, -120), paris=(4, -232))
def frankreich(e, f, c=(214, 200, 168)): e.f(f([(x + 16, y + 20) for x, y in FR]), mal(c, .3), False); p = e.f(f(FR), c, False); e.in_(p, f([(150, -500), (90, 500), (500, 500), (500, -500)]), mal(c, .84), False); e.s(f(FR + FR[:1]), 8 * f.s, TINTE, False, False)
def berge(e, y, S, c=SN2, k=SN):
    for x, h, b in S: e.f([(x - b, y), (x - b * .4, y - h * .56), (x, y - h), (x + b * .45, y - h * .5), (x + b, y)], c, False); e.f([(x, y - h), (x + b * .45, y - h * .5), (x + b, y), (x + b * .1, y), (x + b * .16, y - h * .5)], mal(c, .68), False); e.f([(x - b * .3, y - h * .66), (x, y - h), (x + b * .32, y - h * .64), (x + b * .14, y - h * .7), (x + b * .04, y - h * .54), (x - b * .12, y - h * .7)], k, False)
def wellen(e, y, c=(38, 100, 134), seed=1, h=(150, 210, 220)): kasten(e, -80, y, 1160, 2000, c); r = np.random.default_rng(seed); [e.s([(x, yy), (x + 40, yy - 12), (x + 80, yy), (x + 120, yy - 10)], 8, h) for x, yy in ((r.uniform(-20, 1000), y + 24 + i * 26) for i in range(14))]
def brigg(e, f, fahne_=True):
    H_ = (112, 66, 50); p = e.f(f([(-360, -40), (-330, 80), (-250, 130), (250, 130), (340, 40), (400, -70), (300, -40)]), H_, False); e.in_(p, f([(-400, 60), (400, 40), (400, 200), (-400, 200)]), mal(H_, .55), False); e.s(f([(-350, 0), (340, 0)]), 22 * f.s, MESS, False, False); [e.f(f([(x, -10), (x + 30, -10), (x + 30, 16), (x, 16)]), SCHWARZ, False) for x in range(-280, 260, 80)]; e.s(f([(380, -60), (520, -150)]), 16 * f.s, H_, False, False)
    for x, k in ((-150, .92), (130, 1.0)):
        e.s(f([(x, -30), (x, -640 * k)]), 18 * f.s, mal(H_, .8), False, False)
        for y, b, h in ((-90, 150, 200), (-310, 124, 160), (-490, 92, 120)): y, h = y * k, h * k; q = e.f(f([(x - b, y - h), (x + b, y - h), (x + b + 24, y - h * .5), (x + b + 6, y), (x - b, y), (x - b + 30, y - h * .5)]), WEISS); e.in_(q, f([(x + b * .3, -900), (x + b * .3, 0), (x + 300, 0), (x + 300, -900)]), (180, 184, 200), False)
    e.f(f([(150, -640), (510, -156), (170, -110)]), mal(WEISS, .84), False)
def wolke(e, x, y, s=1.0, c=WEISS): [e.f(kreis(x + a * s, y + b * s, r * s, r * .72 * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 80), (70, 4, 66), (0, 24, 90))]
def kaefig(e, f, vorn=False, c=(70, 74, 92), offen=False):
    s = f.s
    if not vorn: e.f(f([(-270, 330), (270, 330), (300, 390), (-300, 390)]), mal(c, .7), False); return
    [e.s(f([(x, 340), (x, -190), (x * .72, -310), (0, -400)]), 24 * s, c, True, False) for x in (-262, -157, -52, 52, 157, 262) if not (offen and x in (52, 157))]; [e.s(f([(x - 5, 340), (x - 5, -190)]), 7 * s, mal(c, 2.0), False, False) for x in (-262, -157, -52, 52, 157, 262) if not (offen and x in (52, 157))]
    [e.s(f([(-276, y), (276, y)]), 26 * s, mal(c, .85), False, False) for y in ((-190, 340) if offen else (-190, 90, 340))]; e.s(f([(34 * math.cos(a), -430 + 34 * math.sin(a)) for a in np.linspace(0, 6.4, 20)]), 16 * s, c, True, False)
def tafelw(e, x, y, t, b=250, v=1, g=84, h=60): e.f(([(x - b, y - h), (x + b, y - h), (x + b + 66, y), (x + b, y + h), (x - b, y + h)] if v > 0 else [(x + b, y - h), (x - b, y - h), (x - b - 66, y), (x - b, y + h), (x + b, y + h)]), (222, 196, 150), False); e.text((x, y - 4), t, FB(g), TINTE)
def heer(L, y, n, s, tiefe=.8, seed=1, farbe=UNIB, x0=-20, x1=1100, art="wacht", weg=None, tri=False, muetze=HUTS, hinten=False):
    e = P_(L, tiefe, (540, y), weg); r = np.random.default_rng(seed); [fuss(e, x + r.uniform(-8, 8), y + r.uniform(-8, 8), s * r.uniform(.96, 1.04), art, hinten, tri, farbe, muetze) for x in np.linspace(x0, x1, n)]; return e
def kanone(e, f):
    R_ = (120, 78, 52); e.f(f([(-420, 190), (-60, 20), (20, 80), (-380, 240)]), mal(R_, .8), False); p = e.f(f([(-170, -70), (-150, -96), (330, -170), (366, -176), (372, -84), (336, -86), (-140, 40), (-172, 10)]), (176, 138, 72), False); e.in_(p, f([(-200, 10), (400, -112), (400, 80), (-200, 80)]), (110, 78, 42), False); e.f(f(kreis(368, -130, 16, 46)), (38, 28, 34)); e.f(f(kreis(-190, -24, 28)), (176, 138, 72))
    W2 = kreis(0, 100, 150, n=40); e.f(f(kreis(0, 100, 162, n=40)), SCHWARZ); e.f(f(W2), R_); e.f(f(kreis(0, 100, 118, n=40)), (48, 40, 60)); [e.s(f([(0, 100), (130 * math.cos(a), 100 + 130 * math.sin(a))]), 20 * f.s, R_, False, False) for a in np.arange(8) * .785]; e.f(f(kreis(0, 100, 34)), mal(R_, 1.3))
def kutsche(e, f):
    c = (150, 44, 54); [e.s(f([(x, -20), (x + d, 110), (x + d * .5, 230)]), 34 * f.s, mal((104, 70, 54), k), True, False) for x, d, k in ((330, 50, .7), (520, 60, .7), (360, -30, 1), (550, -40, 1))]; e.f(f([(310, -90), (440, -100), (560, -90), (600, -30), (560, 30), (330, 30), (296, -30)]), (104, 70, 54)); e.f(f([(520, -60), (590, -200), (650, -220), (640, -120), (590, -10)]), (104, 70, 54)); e.f(f([(600, -230), (660, -238), (740, -150), (720, -116), (640, -140)]), (104, 70, 54)); e.s(f([(120, 60), (330, -10)]), 14 * f.s, (60, 40, 40), False, False)
    p = e.f(f([(-250, -190), (-230, -240), (110, -240), (140, -190), (130, 60), (60, 120), (-190, 120), (-250, 40)]), c, False); e.in_(p, f([(-300, 10), (300, 10), (300, 200), (-300, 200)]), mal(c, .6), False); e.s(f([(-250, -190), (140, -190)]), 14 * f.s, MESS, False, False); e.f(f([(-150, -160), (60, -160), (60, -10), (-150, -10)]), (255, 218, 130), False); lilie(e, *f([(-45, 60)])[0], .8 * f.s)
    for x, r in ((-160, 104), (130, 84)): y = 230 - r; e.f(f(kreis(x, y, r, n=36)), (32, 26, 36)); e.f(f(kreis(x, y, r * .8, n=36)), (74, 80, 130)); [e.s(f([(x, y), (x + r * .9 * math.cos(a), y + r * .9 * math.sin(a))]), 11 * f.s, MESS, False, False) for a in np.arange(8) * .785]
def tuilerien(e, y, c=(224, 204, 166)):
    """Stadtschloss mit hohem Mittelpavillon"""
    kasten(e, -80, y - 300, 1160, y, c); e.f([(-80, y - 300), (-80, y - 390), (1160, y - 390), (1160, y - 300)], (74, 86, 122), False); kasten(e, 380, y - 380, 700, y, mal(c, 1.08)); e.f([(366, y - 380), (400, y - 540), (460, y - 610), (620, y - 610), (680, y - 540), (714, y - 380)], (74, 86, 122))
    for x in (30, 130, 230, 330, 750, 850, 950, 1050): [kasten(e, x - 26, y - h, x + 26, y - h + 90, (255, 222, 140) if (x + h) % 4 else (84, 74, 96)) for h in (260, 130)]
    [kasten(e, x - 26, y - 340, x + 26, y - 230, (255, 222, 140)) for x in (450, 540, 630)]
def spielkarte(e, f, t, c): e.f(f([(-112, -156), (118, -156), (118, 164), (-112, 164)]), (46, 30, 44), False); e.f(f([(-116, -164), (112, -164), (112, 156), (-116, 156)]), PAPIER, False); krone(e, form(*f([(-2, -20)])[0], .5 * f.s, False, 0), c); ft(e, f, -2, 74, t, 52)
rot_ = lambda s, d=1.0: (lambda t: (0, 0, 1, s * weich(t / d), 1))
gang = lambda v=60, a=8, w=7: (lambda t: (v * t, -abs(a * math.sin(t * w)), 1, 0, 1))


# ── Einstellungen ──
def s01():      # der Kaiser vor seinem Land
    L = siegel(1, 1.15, k=.8); strahlen(L, 540, 560, (222, 88, 72), .08); m = P_(L, .7, (540, 560)); frankreich(m, form(560, 520, 1.12), (240, 216, 160)); e = P_(L, 1.0, (540, 1000), wipp(.012, 2)); napoleon(e, form(540, 600, 1.08), "eng", "ernst", 6, hand=True); return L
def s02():      # Kanone mit Spinnweben und Vogel
    L = eis(2, 1.0); b = P_(L, .5); berge(b, 860, ((160, 300, 300), (880, 360, 340)), (140, 162, 196)); boden(L, 850, (98, 138, 92)); e = P_(L, 1.0); kanone(e, form(520, 720, 1.05)); [e.s([(700 + 0, 612), (700 + 46 * i, 700 - 10 * i)], 4, WEISS, False, False) for i in range(1, 4)]
    v = P_(L, 1.06, (790, 520), lambda t: (0, -10 * abs(math.sin(t * 5)), 1, .05 * math.sin(t * 5), 1)); g = form(800, 500, 1.1); v.f(g([(-70, 10), (-20, -40), (40, -46), (66, -10), (30, 30), (-30, 40), (-120, 60)]), TRI_R); v.f(g(kreis(46, -46, 30)), TRI_R); v.f(g([(70, -54), (104, -42), (70, -34)]), MESS, False); v.f(g(kreis(54, -52, 6)), SCHWARZ); v.f(g([(-40, 0), (10, -10), (20, 20), (-30, 30)]), mal(TRI_R, .6)); [v.s(g([(x, 30), (x, 62)]), 6, SCHWARZ, False, False) for x in (0, 18)]; return L
def s03():      # Titel: allein vor der sinkenden Sonne
    L = senf(3, 1.1, y=760, k=.9, c=(255, 180, 90)); s = P_(L, .3, (540, 760), lambda t: (0, 30 * t, 1, 0, 1)); sonne(s, 540, 740, 250, (240, 104, 60)); b = P_(L, .6); berge(b, 1000, ((60, 260, 380), (980, 300, 400)), (110, 62, 64), (150, 88, 78)); boden(L, 960, (74, 42, 48)); e = P_(L, 1.0); nap(e, 540, 1000, .95, True); return L
def karten(t0, L):
    D_ = ((400, 850, -.17, "Spanien", TRI_R, -520), (680, 850, .17, "Italien", (60, 130, 84), 500), (540, 540, .1, "Holland", MESS, 300), (540, 300, -.05, "Polen", TRI_B, -340))
    for i, (x, y, d, t, c, dx) in enumerate(D_): e = P_(L, 1.0 + i * .02, (x, y), (lambda i, dx: lambda q: (dx * weich((q - t0 - i * .08) / .8), 900 * max(0, q - t0 - i * .08) ** 2, 1, (3 if dx > 0 else -3) * max(0, q - t0 - i * .08), 1))(i, dx)); spielkarte(e, form(x, y, 1.0, False, d), t, c)
def s04():      # Kartenhaus der Länder
    L = kaiser(4, 1.0); p = P_(L, .9); kasten(p, -80, 1012, 1160, 2000, (104, 62, 52)); kasten(p, -80, 1012, 1160, 1034, (150, 94, 72)); karten(seit("Er hat halb", "alles wieder"), L); return L
def s05():      # die Krone wird abgenommen
    L = stein_(5, .9); e = P_(L, 1.0, (540, 1000), wipp(.01, 2)); napoleon(e, form(540, 700, 1.0), "offen", "ernst", 0, hut_=False); k = P_(L, 1.05, (540, 440), lambda t: (150 * weich((t - .3) / 1.2), -170 * weich((t - .3) / 1.0), 1, .3 * weich((t - .3) / 1.2), 1)); krone(k, form(540, 560, 1.0)); arm(k, [(1100, 120), (900, 250), (720, 420)], 120, (60, 62, 72)); k.f(kreis(690, 450, 70, 64), SCHWARZ); [finger(k, [(700, 420 + i * 30), (620, 430 + i * 30)], 32, HR["h"]) for i in range(4)]; k.f(kreis(700, 452, 58, 54), HR["h"]); return L
def insel(e, y=860):
    e.f([(130, y + 30), (220, y - 60), (330, y - 190), (430, y - 250), (520, y - 170), (640, y - 210), (760, y - 100), (900, y - 40), (960, y + 30)], (92, 136, 84)); e.f([(520, y - 170), (640, y - 210), (760, y - 100), (900, y - 40), (960, y + 30), (600, y + 30)], (62, 98, 74)); e.f([(100, y + 34), (300, y - 4), (760, y - 8), (990, y + 34), (760, y + 60), (300, y + 60)], (238, 212, 150))
def s06():      # Elba
    L = meer(6, 1.1, y=300); w = P_(L, .4, (300, 300), lambda t: (16 * t, 0, 1, 0, 1)); wolke(w, 220, 260, 1.1); wolke(w, 860, 180, .8); m = P_(L, .6); wellen(m, 820); e = P_(L, 1.0); insel(e); [e.s([(300 + v, 800), (292 + v, 700), (310 + v, 610)], 20, (120, 80, 54), True, False) for v in (0,)]; [e.f([(310, 612), (310 + 90 * math.cos(a), 590 + 60 * math.sin(a) - 20), (310 + 130 * math.cos(a), 640 + 60 * math.sin(a))], (52, 104, 72)) for a in (-2.8, -2.1, -1.2, -.4, .2, 3.1)]; nap(e, 560, 850, .5); schild(P_(L, 1.04, (540, 990), auf_(.3)), form(540, 1000, 1.0, False, -.02), "Elba", 190, 66, 104); return L
def s07():      # der neue König
    L = kaiser(7, 1.05, k=.7); b = P_(L, .4); [lilie(b, x + (90 if j % 2 else 0), 130 + j * 170, 1.1, (150, 150, 130)) for x in range(60, 1100, 180) for j in range(6)]; e = P_(L, 1.0, (540, 1000), wipp(.012, 2)); ludwig(e, form(540, 560, 1.06), "offen", "froh", 0); schild(P_(L, 1.06, (540, 990), auf_(seit("In Paris regiert", "Ludwig"))), form(540, 1000, 1.0), "Ludwig XVIII.", 320, 66, 92); return L
def s08():      # Langeweile am Strand
    L = meer(8, 1.0, y=300); m = P_(L, .5); wellen(m, 700); boden(L, 860, (232, 204, 146), .8); e = P_(L, 1.0, (500, 1000), wipp(.008, 1.2)); napoleon(e, form(470, 570, 1.0, False, .08), "zu", "ernst", 0); arm(e, [(180, 1300), (170, 1040), (300, 800)], 124, mal(MANTEL, .86)); e.f(kreis(330, 740, 66, 60), SCHWARZ); e.f(kreis(330, 740, 58, 52), HN["h"]); [finger(e, [(300 + i * 25, 740), (296 + i * 25, 676)], 30, HN["h"]) for i in range(4)]; e.f(kreis(334, 756, 50, 36), HN["h"])
    z = P_(L, 1.05, (880, 500), auf_(.4)); [z.text((820 + i * 66, 470 - i * 86), "Z", FB(80 + i * 26), TRI_B) for i in range(3)]; k = P_(L, 1.1, (820, 900), lambda t: (-150 * (t % 3) / 1.5 + 120, 0, 1, 0, 1)); f = form(860, 960, 1.0); k.f(f(kreis(0, 0, 66, 44)), TRI_R); [k.s(f([(v * 50, 10), (v * 96, 20), (v * 90, 52)]), 13, TRI_R) for v in (-1, 1)]; [k.s(f([(v * 50, -14), (v * 92, -50)]), 15, TRI_R) for v in (-1, 1)]; [k.f(f(kreis(v * 104, -62, 26, 20)), TRI_R) for v in (-1, 1)]; [k.f(f(kreis(v * 20, -46, 12)), WEISS) for v in (-1, 1)]; [k.f(f(kreis(v * 20, -46, 6)), SCHWARZ) for v in (-1, 1)]; return L
def s09():      # unzufriedene Franzosen
    L = senf(9, .95); e = P_(L, 1.0, (540, 1000), wipp(.014, 3)); C = (((90, 116, 84), (70, 46, 40), 240, 690, "kurz"), ((150, 74, 66), (150, 96, 54), 840, 690, "frau"), ((66, 88, 140), (40, 30, 34), 540, 780, "kurz")); [mann(e, form(x, y, .82), 1, "eng", "schmerz", 0, c, h, HR, a) for c, h, x, y, a in C]
    b = P_(L, 1.05, (540, 300), auf_(.35)); b.f(kreis(540, 280, 250, 170, 30), WEISS); b.f([(480, 420), (580, 420), (540, 520)], WEISS, False); krone(b, form(540, 350, .9)); kreuz(P_(L, 1.07, (540, 280), auf_(.9)), 540, 275, 120, TRI_R, 34); return L
def s10():      # Blick durchs Fernrohr: niemand da
    L = meer(10, 1.1, y=400); m = P_(L, .4); wellen(m, 640); e = P_(L, .8, (540, 640), lambda t: (0, 8 * math.sin(t * 2), 1, .05 * math.sin(t * 1.6), 1)); e.f([(500, 700), (580, 700), (560, 560), (520, 560)], TRI_R, False); e.f(kreis(540, 545, 22), MESS); e.f([(470, 690), (610, 690), (590, 740), (490, 740)], mal(TRI_R, .6), False); r = P_(L, 1.1, (540, 560), lambda t: (34 * math.sin(t * 1.1), 0, 1, 0, 1))
    a = [(540 + 400 * math.cos(q), 580 + 400 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 80)]; r.f([(-300, -300), (1400, -300), (1400, 2300), (-300, 2300), (-300, -300)] + [(-300, 580), (140, 580)] + [(540 - 400 * math.cos(q), 580 - 400 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 80)] + [(140, 580), (-300, 580)], (20, 18, 30), False); r.s(a, 26, MESS, False, False); schild(P_(L, 1.15, (540, 180), auf_(.9)), form(540, 160, .9), "Kein Wachschiff", 380, 66, 92); return L
def s11():      # die Brigg segelt los
    L = nachtm(11, 1.35, x=820, y=260, r=700); h = P_(L, .2); h.f(kreis(830, 260, 90, n=40), (246, 238, 206)); [stern(h, x, y, 13) for x, y in ((120, 160), (300, 320), (500, 120), (640, 420), (980, 480), (200, 520))]; m = P_(L, .5); wellen(m, 860, (30, 56, 110), 2, (110, 140, 200)); e = P_(L, 1.0, (520, 860), lambda t: (-90 + 60 * t, 8 * math.sin(t * 2), 1, .025 * math.sin(t * 1.7), 1)); brigg(e, form(480, 830, .98)); v = P_(L, 1.1); wellen(v, 960, (24, 42, 90), 3, (100, 130, 190)); return L
def s12():      # Landung
    L = eis(12, 1.05, y=300); m = P_(L, .4); berge(m, 700, ((200, 260, 300), (860, 320, 360)), (130, 158, 190)); wellen(m, 690, (52, 118, 156)); s = P_(L, .5, (860, 640), schwimm); brigg(s, form(860, 640, .34)); boden(L, 900, (232, 204, 150), .8); b = P_(L, .95); b.f([(60, 850), (110, 990), (560, 990), (640, 830), (540, 880), (160, 890)], (120, 74, 54), False); b.s([(70, 860), (160, 900), (540, 890), (636, 838)], 16, (170, 112, 78)); e = P_(L, 1.0, (600, 1000), lambda t: (40 * weich(t / 1.2), 0, 1, 0, 1)); nap(e, 640, 1020, 1.0, schritt=16); fuss(b, 240, 990, .8, tri=True); fuss(b, 400, 990, .8, tri=True); schild(P_(L, 1.05, (540, 180), auf_(.3)), form(540, 190, 1.0), "1. März 1815", 320, 68, 96); return L
def s13():      # tausend gegen eine Armee
    L = sturm(13, 1.3); 
    for i in range(4): heer(L, 560 + i * 110, 13 - i, .36 + .05 * i, .5 + i * .06, i, (92, 98, 128), muetze=(44, 42, 58))
    boden(L, 905, (118, 128, 112), .8); e = P_(L, 1.0, (540, 1080), wipp(.006, 3)); [fuss(e, x, 1085, .34, hinten=True, tri=True) for x in (360, 440, 640, 720)]; nap(e, 540, 1095, .46, True); schild(P_(L, 1.06, (540, 200), auf_(seit("Tausend Mann gegen", "Armee"))), form(540, 190, 1.0), "1000 gegen alle", 370, 68, 96); return L
def s14():      # verrückt?
    L = siegel(14, 1.1); strahlen(L, 540, 600, (222, 88, 72), .5); e = P_(L, 1.0, (540, 700), lambda t: (0, 0, 1 + .05 * t, .02 * math.sin(t * 6), 1)); napoleon(e, form(540, 640, 1.5), "gross", "froh", 0); return L
def s15():      # Weggabelung
    L = eis(15, .95, y=300); m = P_(L, .4); berge(m, 830, ((800, 460, 330), (1040, 360, 300)), (124, 146, 186)); boden(L, 820, (126, 146, 116), .6); w = P_(L, .7); w.f([(420, 2000), (460, 1040), (60, 830), (180, 830), (560, 1000), (760, 830), (840, 830), (640, 1060), (700, 2000)], (206, 182, 140), False); kasten(w, 20, 720, 230, 830, (200, 176, 150)); [w.f([(x, 720), (x + 35, 660), (x + 70, 720)], (150, 70, 60), False) for x in (20, 90, 160)]
    e = P_(L, 1.0, (540, 1000), auf_(0, .2)); e.s([(540, 330), (540, 1080)], 30, (104, 66, 48), False, False); tafelw(e, 390, 430, "Straße", 190, -1); tafelw(e, 690, 590, "Berge", 180, 1); kreuz(P_(L, 1.04, (390, 430), auf_(.5)), 380, 430, 84, TRI_R, 30); return L
def s16():      # Zug über die Alpen
    L = eis(16, 1.1, y=300); m = P_(L, .3); berge(m, 900, ((240, 560, 400), (820, 660, 460)), (140, 164, 204)); h = P_(L, .8); h.f([(-80, 960), (1160, 700), (1160, 2000), (-80, 2000)], SN, False); h.f([(-80, 1060), (1160, 840), (1160, 2000), (-80, 2000)], (196, 210, 230), False); e = P_(L, 1.0, (540, 900), gang(28, 6, 8)); [fuss(e, x, 985 - (x + 80) * .21, .5, "marsch", tri=True) for x in (-120, 10, 140, 270, 400, 530)]; nap(e, 720, 818, .62, schritt=14); fahne(e, form(455, 640, .46)); return L
def s17():      # Straße nach Grenoble
    L = stein_(17, 1.0, y=300); m = P_(L, .35); berge(m, 800, ((180, 420, 320), (560, 500, 380), (930, 400, 320)), (128, 140, 172)); boden(L, 790, (134, 146, 108), .5); w = P_(L, .6); w.f([(200, 2000), (500, 800), (580, 800), (880, 2000)], (208, 186, 146), False); [(kasten(w, x, 730, x + 60, 800, (214, 190, 160)), w.f([(x - 8, 730), (x + 30, 684), (x + 68, 730)], (150, 70, 60), False)) for x in (440, 520, 600)]; e = P_(L, 1.0, (250, 1000), wipp(.01, 2)); e.s([(280, 480), (280, 1100)], 28, (104, 66, 48), False, False); tafelw(e, 330, 540, "Grenoble", 240, 1); n = P_(L, 1.05, (700, 1050), wipp(.01, 3)); nap(n, 740, 1060, .82, True); return L
def s18():      # Sperre
    L = sturm(18, 1.35); m = P_(L, .3); berge(m, 800, ((240, 420, 360), (840, 460, 380)), (108, 122, 150), (170, 182, 202)); boden(L, 800, (120, 124, 104), .5); f = P_(L, .7); fahne(f, form(540, 900, 1.05), (WEISS,), lil=True); heer(L, 960, 9, .62, .85, 2); heer(L, 1050, 7, .78, 1.0, 5); return L
def s19():      # Mündungen auf uns gerichtet
    L = siegel(19, .85); e = P_(L, .9, (540, 900), wipp(.006, 5)); [krieger(e, form(x, y, .66), "eng", "ernst", 0) for x, y in ((180, 480), (900, 480), (540, 440))]; g = P_(L, 1.1, (540, 900), lambda t: (5 * math.sin(t * 9), 5 * math.sin(t * 7), 1 + .05 * t, 0, 1))
    for x, x2 in ((180, 230), (540, 540), (900, 850)): g.f([(x - 20, 620), (x + 20, 620), (x2 + 62, 900), (x2 - 62, 900)], (104, 66, 50), False); g.f([(x - 9, 610), (x + 9, 610), (x2 + 40, 880), (x2 - 40, 880)], (150, 158, 176), False); g.f(kreis(x2, 890, 74), (62, 66, 84)); g.f(kreis(x2, 890, 62), (176, 184, 200)); g.f(kreis(x2, 890, 42), (8, 8, 12))
    d = P_(L, 1.12); kasten(d, -80, 1130, 1160, 2000, (30, 14, 22)); return L
def s20():      # er kennt ihn von früher
    L = senf(20, .9); e = P_(L, 1.0, (330, 1000), wipp(.01, 2)); krieger(e, form(340, 690, .95), "offen", "ernst", 14, haar=(150, 146, 146)); b = P_(L, 1.04, (740, 380), auf_(.25)); [b.f(kreis(x, y, r), WEISS) for x, y, r in ((500, 610, 20), (560, 560, 32))]; b.f(kreis(760, 350, 270, 230, 30), WEISS); b.f(kreis(760, 350, 246, 206, 30), (150, 184, 220)); nap(b, 700, 530, .62, arme="tief"); fuss(b, 860, 530, .52, tri=True); return L
def s21():      # Halt!
    L = eis(21, 1.0); m = P_(L, .4); berge(m, 820, ((140, 360, 300), (960, 420, 340)), (130, 152, 190)); heer(L, 940, 9, .56, .7, 4, tri=True); e = P_(L, 1.0, (460, 1000), wipp(.01, 2)); napoleon(e, form(430, 600, 1.0), "eng", "auf", 10); h = P_(L, 1.08, (850, 700), lambda t: (0, 120 * (1 - weich(t / .3)), 1, .03 * math.sin(t * 3), 1)); hand_offen(h, 850, 560, -1, HN, MANTEL, (40, 1000), 1.15); return L
def s22():      # allein auf die Gewehre zu
    L = sturm(22, 1.4, y=640, k=.8); m = P_(L, .3); berge(m, 640, ((240, 380, 360), (840, 420, 380)), (108, 122, 150), (170, 182, 202)); boden(L, 640, (132, 134, 112), .4); heer(L, 760, 12, .44, .6, 3); e = P_(L, 1.0, (540, 1060), lambda t: (0, -34 * t - abs(7 * math.sin(t * 5)), 1 - .06 * t, 0, 1)); e.f(kreis(560, 1076, 190, 24), (70, 70, 66)); nap(e, 540, 1076, .95, True, schritt=10); return L
def s23():      # offener Mantel
    L = siegel(23, 1.1, y=460, k=.9); e = P_(L, 1.0, (540, 900), wipp(.008, 2)); napoleon(e, form(540, 430, 1.0), "eng", "auf", 0); [e.f([(540 + v * 90, 660), (540 + v * 330, 730), (540 + v * 420, 1000), (540 + v * 380, 1300), (540 + v * 210, 1300), (540 + v * 190, 900)], mal(MANTEL, 1.15 if v < 0 else .7), False) for v in (-1, 1)]; [griff(e, 540 + v * 300, 800, -v, HN, mal(MANTEL, .9), .8) for v in (-1, 1)]; return L
def s24():      # Stille: Augen über dem Lauf
    L = sturm(24, .9); e = P_(L, 1.0, (540, 700), lambda t: (0, 0, 1 + .02 * t, 0, 1)); krieger(e, form(540, 650, 1.9), "gross", "ernst", 0, koerper=False); s = P_(L, 1.05, (300, 600), lambda t: (0, 90 * t, 1, 0, 1)); s.f([(350, 560), (376, 620), (350, 650), (324, 620)], (180, 220, 246)); return L
def s25():      # Jubel
    L = senf(25, 1.15); strahlen(L, 540, 560, (250, 214, 130), .12); hop = lambda p: (lambda t: (0, -40 * abs(math.sin(t * 6 + p)), 1, 0, 1)); f = P_(L, .8, (540, 900), wipp(.05, 5)); fahne(f, form(500, 900, 1.05), b=380, h=250); heer(L, 930, 7, .66, .9, 2, art="jubel", weg=hop(0), tri=True); heer(L, 1080, 5, .86, 1.05, 6, art="jubel", weg=hop(1.4), tri=True, x0=60, x1=1020); return L
def s26():      # die weiße Kokarde fällt
    L = kaiser(26, 1.0); e = P_(L, 1.0); krieger(e, form(540, 790, 1.75), "offen", "froh", 0, koerper=False, kok=False); w = P_(L, 1.05, (540, 330), lambda t: (260 * max(0, t - .3), 1300 * max(0, t - .3) ** 2, 1, 4 * max(0, t - .3), 1)); kokarde(w, 540, 332, 86, False); b = P_(L, 1.06, (540, 330), auf_(.6, .25)); kokarde(b, 540, 332, 96); return L
def s27():      # nervöser König
    L = siegel(27, .9); e = P_(L, 1.0, (540, 700), lambda t: (5 * math.sin(t * 24), 0, 1, 0, 1)); ludwig(e, form(540, 620, 1.3), "gross", "schmerz", -8, schweiss=True); return L
def s28():      # der Befehl
    L = stein_(28, .95); e = P_(L, 1.0, (300, 1000), wipp(.012, 2)); ludwig(e, form(330, 560, .94), "eng", "auf", 14); p = P_(L, 1.06, (740, 700), FH(.15)); f = form(740, 700, .72, False, .05); blatt(p, f, 330, 380); [ft(p, f, 0, y, t, 124, c) for y, t, c in ((-210, "Haltet", TINTE), (-70, "Napoleon", TRI_R), (70, "auf!", TINTE))]; p.f(f(kreis(190, 250, 60)), TRI_R); lilie(p, *f([(190, 250)])[0], .6, (120, 20, 26)); return L
def s29():      # Ney
    L = kaiser(29, 1.2); strahlen(L, 540, 560, (96, 138, 210), .1); e = P_(L, 1.0, (540, 1000), wipp(.01, 2)); ney(e, form(540, 540, 1.08), "offen", "ernst"); schild(P_(L, 1.05, (540, 960), auf_(.1, .2)), form(540, 980, 1.0), "Michel Ney", 280, 68, 100); return L
def s30():      # früher Seite an Seite
    L = senf(30, .85); f = P_(L, .6); fahne(f, form(470, 1000, 1.25), b=420, h=270); e = P_(L, .95, (780, 1000), wipp(.01, 2)); ney(e, form(780, 620, .9), "offen", "froh", -10); n = P_(L, 1.0, (310, 1000), wipp(.01, 2, 1)); napoleon(n, form(310, 660, .92), "offen", "froh", 10); return L
def s31():      # Treueschwur auf den König
    L = stein_(31, 1.0); f = P_(L, .6, (300, 900), wipp(.02, 2)); fahne(f, form(90, 1000, 1.25), (WEISS,), b=400, h=290, lil=True); e = P_(L, 1.0, (480, 1000), wipp(.01, 2)); ney(e, form(480, 620, 1.0), "offen", "ernst", 6); h = P_(L, 1.06, (880, 700), FH(.1, .3, 160)); x, y = 880, 520; arm(h, [(x + 70, y + 1000), (x + 30, y + 480), (x, y + 90)], 124, (36, 48, 98)); h.f(kreis(x, y + 20, 78, 84), SCHWARZ); [finger(h, [(x - 30 + i * 44, y), (x - 44 + i * 70, y - 150)], 38, HNE["h"]) for i in range(2)]; h.f(kreis(x, y + 20, 70, 76), HNE["h"]); [finger(h, [(x + 24 - i * 6, y + 20 + i * 34), (x - 34, y + 26 + i * 32)], 32, HNE["h"]) for i in range(2)]; return L
def s32():      # großspurig vor dem Aufbruch
    L = kaiser(32, 1.1); e = P_(L, 1.0, (700, 1000), wipp(.014, 3)); ney(e, form(700, 560, 1.0), "zu", "froh", 0); arm(e, [(1010, 900), (900, 1010), (740, 900)], 118, (36, 48, 98)); e.f(kreis(720, 890, 58), HNE["h"]); k = P_(L, .95, (260, 1000), wipp(.01, 2, 1)); ludwig(k, form(240, 700, .72), "gross", "froh", 14); return L
def s33():      # im eisernen Käfig
    L = siegel(33, .95, y=420, k=.8); w = lambda t: (0, 0, 1, .045 * math.sin(t * 1.8), 1); q = P_(L, .98, (540, -100), w); q.s([(540, -100), (540, 130)], 18, (70, 74, 92), False, False); kaefig(q, form(540, 500, .95)); nap(q, 540, 815, .95); k = P_(L, 1.0, (540, -100), w); kaefig(k, form(540, 500, .95), True); return L
def s34():      # umentschieden: der Käfig ist leer
    L = sturm(34, 1.3); q = P_(L, .8, (800, -100), wipp(.02, 1.4)); q.s([(800, -100), (800, 230)], 14, (70, 74, 92), False, False); kaefig(q, form(800, 520, .74)); kaefig(q, form(800, 520, .74), True, offen=True); e = P_(L, 1.0, (360, 1000), wipp(.012, 2)); ney(e, form(350, 620, 1.0), "offen", "ernst", -14); b = P_(L, 1.05, (350, 200), auf_(.9)); b.text((350, 230), "?", FB(230), MESS); return L
def s35():      # Handschlag
    L = senf(35, 1.05); strahlen(L, 540, 760, (250, 214, 130), .1); e = P_(L, .95, (540, 1000), wipp(.006, 3)); napoleon(e, form(270, 520, .82), "offen", "froh", 12); ney(e, form(810, 510, .82), "offen", "froh", -12, -1); h = P_(L, 1.06, (540, 850), lambda t: (0, 16 * math.sin(t * 8), 1, 0, 1)); arm(h, [(130, 1400), (290, 1070), (480, 866)], 116, MANTEL); arm(h, [(950, 1400), (790, 1070), (600, 866)], 116, (36, 48, 98)); h.f(kreis(540, 850, 100, 74), SCHWARZ); h.f(kreis(560, 850, 82, 64), HNE["h"]); [finger(h, [(500, 812 + i * 30), (590, 818 + i * 30)], 32, HN["h"]) for i in range(4)]; return L
def s36():      # Tausende dazu
    L = kaiser(36, 1.25); [heer(L, 620 + i * 130, 11 - 2 * i, .42 + .1 * i, .5 + i * .16, i, art="marsch", weg=(lambda p: lambda t: (14 * math.sin(t * 2 + p), -abs(12 * math.sin(t * 6 + p)), 1, 0, 1))(i), tri=True) for i in range(4)]; schild(P_(L, 1.1, (540, 180), auf_(.3)), form(540, 190, 1.1), "+ 6000 Mann", 320, 70, 104, TRI_R); return L
def s37():      # im Galopp
    L = eis(37, 1.1); m = P_(L, .3, (540, 700), lambda t: (-50 * t, 0, 1, 0, 1)); berge(m, 860, ((100, 300, 300), (620, 380, 340), (1100, 320, 300)), (134, 158, 200)); boden(L, 850, (132, 156, 110), .5); b = P_(L, .7, (540, 800), lambda t: (300 - 420 * t, 0, 1, 0, 1)); [(b.s([(x, 860), (x, 640)], 22, (94, 62, 48), False, False), b.f(kreis(x, 600, 80, 110), (84, 122, 80))) for x in (100, 700, 1300)]; e = P_(L, 1.0, (520, 900), lambda t: (-60 + 40 * t, -34 * abs(math.sin(t * 7)), 1, .035 * math.sin(t * 7), 1)); schimmel(e, form(500, 1010, 1.1)); s = P_(L, 1.05, (200, 1000), lambda t: (-120 * (t * 2 % 1), 0, 1, 0, 1 - (t * 2 % 1))); [wolke(s, x, 1010, k, (222, 206, 176)) for x, k in ((230, .5), (120, .35))]; return L
def s38():      # Karte: der Zug wächst
    L = meer(38, .85); f = form(500, 580, 1.12); m = P_(L, .9); frankreich(m, f, (238, 222, 184)); O_ = [ORTE[k] for k in ("kueste", "grenoble", "lyon", "auxerre", "paris")]
    for i in range(4): e = P_(L, .92, (540, 580), (lambda i: lambda t: (0, 0, 1, 0, weich((t - .15 - i * .5) / .3)))(i)); e.s(f([O_[i], O_[i + 1]]), 22 + i * 16, TRI_R, False, False); e.f(f(kreis(*O_[i + 1], 20 + i * 8)), TRI_R)
    p = P_(L, .94); [p.f(f(kreis(x, y, 13)), TINTE) for x, y in O_]; [p.text(tuple(f([(O_[i][0] + dx, O_[i][1] + dy)])[0]), t, FB(60), TINTE) for i, t, dx, dy in ((1, "Grenoble", -140, 36), (2, "Lyon", -104, 14), (4, "Paris", 116, -4))]; return L
def s39():      # der König flieht
    L = nachtm(39, 1.3, y=500, k=.7); daech(L, 800); boden(L, 960, (44, 44, 66), .7); e = P_(L, 1.0, (480, 960), lambda t: (-260 + 190 * t, -8 * abs(math.sin(t * 9)), 1, .012 * math.sin(t * 9), 1)); f = form(370, 750, .88); kutsche(e, f); ludwig(e, form(*f([(-45, -84)])[0], .30), "gross", "schmerz", 0, koerper=False, kr=False); k = P_(L, 1.04, (300, 560), lambda t: (-70 - 60 * min(t, 1.5), 400 * weich(t / .7) - 60 * abs(math.sin(min(t, 1.5) * 4)), 1, -1.9 * min(t, 1.5), 1)); krone(k, form(300, 560, .5)); schild(P_(L, 1.05, (540, 200), auf_(.3)), form(540, 200, 1.0), "19. März", 240, 68, 100); return L
def daech(L, y, c=(40, 46, 84)):
    e = P_(L, .4); r = np.random.default_rng(2)
    for x in range(-60, 1140, 140): h = r.uniform(60, 200); kasten(e, x, y - h, x + 138, y + 400, mal(c, r.uniform(.8, 1.2))); e.f([(x - 4, y - h), (x + 20, y - h - 66), (x + 118, y - h - 66), (x + 142, y - h)], mal(c, .6), False); [kasten(e, x + a, y - h + 30, x + a + 26, y - h + 74, (255, 214, 130)) for a in (24, 88) if r.random() < .6]
def s40():      # Einzug in Paris
    L = kaiser(40, 1.3, y=400, k=.8); b = P_(L, .4); tuilerien(b, 840); f = P_(L, .6, (540, 700), wipp(.03, 4)); fahne(f, form(540, 260, .5), lang=230, b=300, h=190); boden(L, 835, (150, 132, 118), .5); [fahne(f, form(x, 900, .7, x > 540)) for x in (90, 990)]; e = P_(L, 1.0, (540, 900), lambda t: (0, -16 * abs(math.sin(t * 4)), 1, .03 * math.sin(t * 4), 1)); nap(e, 540, 990, .88, arme="hoch"); m = P_(L, 1.1, (540, 1000), lambda t: (0, -22 * abs(math.sin(t * 5 + 1)), 1, 0, 1)); r = np.random.default_rng(4)
    for i, x in enumerate(np.linspace(20, 1060, 9)): c = ((60, 48, 66), (84, 52, 54), (50, 62, 90))[i % 3]; y = 960 + 24 * (i % 2); m.f(kreis(x, y, 48, 56), mal(c, .7)); m.f([(x - 90, 2000), (x - 84, y + 110), (x - 30, y + 48), (x + 30, y + 48), (x + 84, y + 110), (x + 90, 2000)], c); m.s([(x + 60, y + 110), (x + 86, y + 20), (x + 72, y - 90)], 32, c, True, False); m.f(kreis(x + 72, y - 104, 21), HR["h"])
    return L
def s41():      # drei Wochen
    L = stein_(41, 1.05); e = P_(L, 1.0); f = form(540, 560, 1.0); e.f(f([(-374, -396), (394, -396), (394, 420), (-374, 420)]), (60, 42, 50), False); e.f(f([(-384, -410), (384, -410), (384, 406), (-384, 406)]), PAPIER, False); e.f(f([(-384, -410), (384, -410), (384, -270), (-384, -270)]), TRI_R, False); e.text((540, 214), "März 1815", FB(104), WEISS); q = lambda i: (540 - 306 + (i % 6) * 122, 400 + (i // 6) * 138); [e.text((q(i)[0], q(i)[1] - 4), str(i + 1), FB(70), TINTE) for i in range(20)]
    for r in range(4): k = P_(L, 1.0, (540, 560), (lambda r: lambda t: (0, 0, 1, 0, weich((t - .1 - r * .38) / .2)))(r)); [kreuz(k, *q(i), 40, TRI_R, 13) for i in range(r * 6, min(19, r * 6 + 6))]
    k = P_(L, 1.02, q(19), auf_(1.3)); k.s([(q(19)[0] + 58 * math.cos(a), q(19)[1] + 54 * math.sin(a)) for a in np.linspace(0, 6.6, 30)], 14, TRI_B, True, False); return L
def s42():      # entsetzte Herrscher
    L = siegel(42, 1.0); e = P_(L, .95, (540, 1000), wipp(.01, 5)); G = dict(HZ, b=(120, 84, 60))
    for x, y, c, h, bl in ((210, 600, (64, 104, 78), (150, 100, 64), 12), (870, 600, (226, 220, 210), (120, 112, 112), -12), (540, 690, (48, 50, 74), (96, 62, 46), 0)): f = form(x, y, .84); mann(e, f, 1, "gross", "auf", bl, c, h, G); e.s(f([(-230, 290), (0, 520), (180, 700)]), 44, TRI_R if c[0] > 200 else MESS, False, False); krone(e, form(*f([(0, -136)])[0], .84))
    return L
def s43():      # Feind Europas
    L = stein_(43, .8); e = P_(L, 1.0, (540, 500), lambda t: (0, 0, 1.35 - .35 * weich(t / .15), -.03, 1)); f = form(540, 580, 1.0); blatt(e, f, 360, 460); ft(e, f, 0, -340, "FEIND", 200, TRI_R); e.s(f([(-300, -230), (300, -230)]), 9, TINTE, False, False); g = form(520, 640, .86); napoleon(e, g, "eng", "ernst", koerper=False); ft(e, f, 0, 350, "Europas", 120); [e.f(kreis(540 + v * 320, 155 + 0, 14), (90, 90, 104)) for v in (-1, 1)]; return L
def s44():      # riesige Armeen
    L = sturm(44, 1.35, y=300); 
    for i, (c, k) in enumerate((((84, 60, 66), (40, 36, 44)), ((198, 196, 196), (52, 48, 60)), ((52, 86, 70), (36, 34, 44)), ((184, 46, 50), (34, 30, 40)))): heer(L, 560 + i * 160, 12 - i * 2, .4 + .1 * i, .5 + i * .15, i + 3, c, art="marsch", muetze=k, weg=(lambda p: lambda t: (0, 10 * t - abs(10 * math.sin(t * 6 + p)), 1 + .02 * t, 0, 1))(i))
    f = P_(L, .55); [fahne(f, form(x, 600, .8), C, b=230, h=150) for x, C in ((120, (WEISS, SCHWARZ)), (440, (MESS, SCHWARZ)), (760, (TRI_R, WEISS)))]; return L
def tisch(L, y=880): e = P_(L, .9); kasten(e, -80, y, 1160, 2000, (100, 62, 50)); kasten(e, -80, y, 1160, y + 20, (150, 98, 72)); return e
def s45():      # nachts über der Karte
    L = nachtm(45, 1.1, x=850, y=640, r=700, c=(255, 200, 120), k=.9); e = P_(L, .85, (440, 1000), wipp(.008, 1.6)); napoleon(e, form(440, 510, 1.0), "eng", "ernst", 10, hut_=False); t = tisch(L, 930); t.f([(120, 1080), (220, 950), (760, 950), (800, 1080)], PAPIER, False); [t.s(P, 7, TRI_R) for P in ([(260, 1040), (400, 980), (520, 1010)], [(520, 1050), (640, 980), (700, 1000)])]; k = P_(L, 1.02); l = E(1.0, True, flacker=.25); kerze(k, l, 880, 760, 180, 40, .8, 420); kasten(k, 830, 936, 930, 960, MESS); L.append(l); return L
def klotz(e, x, y, c, n=3, s=1.0): [(kasten(e, x + (i - (n - 1) / 2) * 74 * s - 32 * s, y + j * 66 * s - 24 * s, x + (i - (n - 1) / 2) * 74 * s + 32 * s, y + j * 66 * s + 34 * s, mal(c, .5)), kasten(e, x + (i - (n - 1) / 2) * 74 * s - 32 * s, y + j * 66 * s - 32 * s, x + (i - (n - 1) / 2) * 74 * s + 32 * s, y + j * 66 * s + 22 * s, c)) for i in range(n) for j in range(2)]
def s46():      # einzeln schlagen
    L = stein_(46, .95); m = P_(L, .5); m.s([(-60, 300), (300, 420), (520, 380), (800, 520), (1140, 460)], 26, (110, 160, 200)); t1 = seit("Er muss sie", "bevor sie"); R1 = P_(L, .95, (250, 430), lambda t: (110 * weich((t - t1) / 1.2), 0, 1, 0, 1)); klotz(R1, 230, 440, TRI_R, 3, 1.1); R1.text((230, 330), "Briten", FB(76), TINTE); R2 = P_(L, .95, (840, 430), lambda t: (-110 * weich((t - t1) / 1.2), 0, 1, 0, 1)); klotz(R2, 850, 440, (52, 48, 66), 3, 1.1); R2.text((850, 330), "Preußen", FB(76), TINTE)
    b = P_(L, 1.0, (540, 900), wipp(.01, 2)); klotz(b, 540, 860, TRI_B, 4, 1.1); zweispitz(b, form(540, 862, .55)); p = P_(L, 1.03, (400, 700), auf_(.35)); p.s([(390, 760), (340, 690), (310, 610)], 34, TRI_B, True, False); p.f([(250, 560), (360, 590), (290, 664)], TRI_B, False); q = P_(L, 1.03, (680, 700), auf_(.75)); q.s([(690, 760), (740, 690), (770, 610)], 34, TRI_B, True, False); q.f([(830, 560), (720, 590), (790, 664)], TRI_B, False); return L
def s47():      # nasses Feld
    L = sturm(47, 1.15, y=300); w = P_(L, .3, (540, 200), lambda t: (18 * t, 0, 1, 0, 1)); [wolke(w, x, y, 1.9, c) for x, y, c in ((140, 180, (76, 82, 100)), (560, 130, (88, 94, 112)), (980, 200, (72, 78, 96)))]; boden(L, 780, (96, 100, 78), .5); p = P_(L, .7); [p.f(kreis(x, y, a, b), (134, 150, 172)) for x, y, a, b in ((220, 880, 150, 22), (800, 850, 180, 24), (860, 1010, 190, 30), (160, 1040, 170, 28))]; e = P_(L, 1.0, (540, 1040), wipp(.006, 2)); nap(e, 520, 1050, 1.12, True); schild(P_(L, 1.05, (540, 200), auf_(seit("Drei Monate später", "Belgien"))), form(540, 200, 1.0), "Belgien", 220, 68, 100); return L
def s48():      # Wegweiser
    L = sturm(48, 1.1, y=400); m = P_(L, .4); kasten(m, -80, 860, 1160, 2000, (86, 92, 74)); [(kasten(m, x, 790, x + 90, 870, (150, 130, 116)), m.f([(x - 10, 790), (x + 45, 730), (x + 100, 790)], (104, 58, 56), False)) for x in (90, 210, 800)]; m.f([(334, 870), (334, 720), (360, 610), (386, 720), (386, 870)], (150, 130, 116), False); e = P_(L, 1.0, (540, 1100), wipp(.02, 3)); e.s([(560, 380), (560, 1200)], 34, (90, 58, 46), False, False); tafelw(e, 540, 500, "Waterloo", 330, 1, 132, 90); return L
def s49():      # der Hut im Schlamm
    L = sturm(49, .95, y=640, k=.8); boden(L, 560, (92, 80, 66), .4); p = P_(L, .7); p.f(kreis(540, 860, 440, 130, 40), (112, 128, 150)); p.f(kreis(520, 850, 380, 104, 40), (140, 158, 180)); e = P_(L, 1.0, (540, 800), lambda t: (0, 5 * math.sin(t * 2), 1, .02 * math.sin(t * 1.5), 1)); e.f(kreis(540, 830, 330, 40), (66, 74, 92)); zweispitz(e, form(540, 950, 1.35, False, -.14)); return L
def s50():      # Fortsetzung folgt
    L = kaiser(50, 1.15, k=.8); strahlen(L, 540, 640, (96, 138, 210), .07); e = P_(L, 1.0, (540, 1000), wipp(.014, 1.8)); napoleon(e, form(540, 670, 1.06), "offen", "froh", 0, hand=True); return L


PLAN = [("s01", None, "", "hart"), ("s02", "ohne eine Schlacht", "", "schlag"), ("s03", "Achtzehnhundertvierzehn scheint", "staub", "blende"), ("s04", "Er hat halb", "", "hart"), ("s05", "Seine Gegner setzen", "", "hart"), ("s06", "und schicken ihn", "", "hart"), ("s07", "In Paris regiert", "gold", "hart"), ("s08", "Aber Napoleon langweilt", "", "blende"), ("s09", "und er hört", "", "hart"),
        ("s10", "Ende Februar", "", "tinte"), ("s11", "Er nutzt die", "", "hart"), ("s12", "Am ersten März", "", "hart"), ("s13", "Tausend Mann gegen", "", "hart"), ("s14", "das klingt verrückt", "", "schlag"), ("s15", "Deshalb meidet er", "", "hart"), ("s16", "und zieht über", "schnee", "hart"),
        ("s17", "Vor Grenoble ist", "", "blende"), ("s18", "Soldaten des Königs", "nebel", "hart"), ("s19", "und richten die", "", "schlag"), ("s20", "Viele von ihnen", "", "hart"), ("s21", "Napoleon befiehlt", "", "hart"), ("s22", "Er geht allein", "nebel", "hart"), ("s23", "Wenn einer von", "", "hart"), ("s24", "Es bleibt einen", "", "hart"), ("s25", "Dann jubeln die", "gold", "schlag"), ("s26", "und wechseln die", "", "hart"),
        ("s27", "Der König wird", "", "hart"), ("s28", "und schickt einen", "", "hart"), ("s29", "den Marschall Michel", "", "schlag"), ("s30", "Der war früher", "", "hart"), ("s31", "und hat jetzt", "", "hart"), ("s32", "Bevor er aufbricht", "", "hart"), ("s33", "Ich bringe ihn", "", "hart"), ("s34", "Ein paar Tage", "staub", "blende"), ("s35", "Er schließt sich", "gold", "schlag"), ("s36", "und mit ihm", "", "hart"),
        ("s37", "Jetzt gibt es", "", "hart"), ("s38", "Mit jeder Stadt", "", "hart"), ("s39", "Am neunzehnten März", "", "hart"), ("s40", "Schon am nächsten", "gold", "schlag"), ("s41", "Drei Wochen hat", "", "hart"), ("s42", "In ganz Europa", "", "blende"), ("s43", "Sie erklären ihn", "", "schlag"), ("s44", "und stellen riesige", "", "hart"), ("s45", "Napoleon weiß dass", "staub", "blende"), ("s46", "Er muss sie", "", "hart"),
        ("s47", "Drei Monate später", "regen", "tinte"), ("s48", "in der Nähe", "regen", "hart"), ("s49", "Was dort schiefgeht", "regen", "hart"), ("s50", "Folge uns", "gold", "blende")]
ZITATE = [("Wenn einer von", "ich", "Napoleon zu den Soldaten", "bei Laffrey, März 1815"), ("Ich bringe ihn", "zurück", "Michel Ney zugeschrieben,", "März 1815")]
TITEL = ("s03", [("NAPOLEON", 170, "GARABD.TTF", 100, 8, False), ("TEIL 1: DIE RÜCKKEHR", 266, "GARABD.TTF", 54, 5, True)]); SCHLUSS = [("Teil 2", 150, "GARAIT.TTF", 92, 0, False), ("WATERLOO", 254, "GARABD.TTF", 88, 8, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"Achtzehnhundertvierzehn": "1814", "achtzehnhundertfünfzehn": "1815"}; STICH = (1.0, 1.0, 1.02)
