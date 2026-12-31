"""Waterloo, Teil 2: Regengrau, Schlammbraun, Pulvergelb und Rotrockrot. Neue Figuren: Wellington, Blücher, Garde, Rotröcke, Preußen, Kürassiere; Taschenuhr als roter Faden. Verluste nur als verlassenes Feld. Schriftstücke sind nachempfunden."""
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
def krieger(e, f, augen="offen", mund="ernst", blickx=0, seite=1, haar=(70, 48, 40), tri=False, bart_=True, koerper=True, kok=True, farbe=UNIB):
    """Soldat der Linie, Brustbild"""
    s = f.s; mann(e, f, seite, augen, mund, blickx, farbe, haar, HR, koerper=koerper)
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


# ── Neu in Teil 2 ──
def insel(e, y=860):
    e.f([(130, y + 30), (220, y - 60), (330, y - 190), (430, y - 250), (520, y - 170), (640, y - 210), (760, y - 100), (900, y - 40), (960, y + 30)], (92, 136, 84)); e.f([(520, y - 170), (640, y - 210), (760, y - 100), (900, y - 40), (960, y + 30), (600, y + 30)], (62, 98, 74)); e.f([(100, y + 34), (300, y - 4), (760, y - 8), (990, y + 34), (760, y + 60), (300, y + 60)], (238, 212, 150))
def klotz(e, x, y, c, n=3, s=1.0): [(kasten(e, x + (i - (n - 1) / 2) * 74 * s - 32 * s, y + j * 66 * s - 24 * s, x + (i - (n - 1) / 2) * 74 * s + 32 * s, y + j * 66 * s + 34 * s, mal(c, .5)), kasten(e, x + (i - (n - 1) / 2) * 74 * s - 32 * s, y + j * 66 * s - 32 * s, x + (i - (n - 1) / 2) * 74 * s + 32 * s, y + j * 66 * s + 22 * s, c)) for i in range(n) for j in range(2)]
ROTR, PREU, KUER, PELZ = (190, 42, 44), (44, 52, 82), (184, 192, 206), (40, 32, 36)
schlamm = lambda s=3, h=1.0, **a: neu((168, 140, 112), (82, 62, 52), s, h, **a)
grau = lambda s=3, h=1.0, **a: neu((140, 156, 164), (62, 72, 80), s, h, **dict(dict(c=(214, 226, 230), k=.4), **a))
pulver = lambda s=3, h=1.0, **a: neu((226, 196, 122), (128, 88, 60), s, h, **a)
abend = lambda s=3, h=1.0, **a: neu((236, 132, 76), (84, 40, 72), s, h, **dict(dict(c=(255, 200, 120)), **a))
HW = dict(h=(242, 204, 178), s=(178, 124, 108), t=(54, 36, 48), l=(166, 84, 80), b=(86, 66, 56)); WHAAR = (128, 100, 80)
HB = dict(h=(238, 188, 160), s=(180, 112, 98), t=(70, 40, 48), l=(160, 76, 72), b=(206, 200, 194)); BHAAR = (226, 222, 214)
ACKER = (112, 98, 72)
def wellhut(e, f, seite=1):
    """Zweispitz längs getragen: von vorn ein schmaler, spitzer Bug"""
    p = e.f(f([(-136, -92), (-150, -150), (-104, -240), (-44, -330), (0, -356), (44, -330), (104, -240), (150, -150), (136, -92), (60, -126), (0, -136), (-60, -126)]), HUTS); e.in_(p, f([(seite * 14, -400), (seite * 26, 0), (seite * 300, 0), (seite * 300, -400)]), mal(HUTS, .5), False); e.s(f([(0, -350), (0, -140)]), 9 * f.s, (104, 100, 120), False, False); e.s(f([(-138, -112), (-110, -220), (-44, -318)]), 8 * f.s, (104, 100, 120)); [e.f(f(kreis(-62, -196, r)), c) for r, c in ((34, (12, 10, 16)), (22, TRI_R), (12, MESS))]
def wellington(e, f, augen="offen", mund="ernst", blickx=0, seite=1, hut_=True, koerper=True):
    """Schlichter dunkelblauer Rock, weiße Halsbinde, lange Nase, Koteletten"""
    s = f.s
    if koerper:
        c = (46, 56, 92); hals(e, f, HW); gewand(e, f, c, seite, c); e.f(f([(-60, 250), (60, 250), (84, 1400), (-84, 1400)]), mal(c, .75), False); [e.f(f(kreis(v * 40, y, 12)), MESS) for v in (-1, 1) for y in range(400, 1100, 90)]
        e.f(f([(-92, 150), (92, 150), (112, 250), (0, 330), (-112, 250)]), WEISS); [e.s(f([(-86, y), (0, y + 26), (86, y)]), 6 * s, (170, 164, 170)) for y in (196, 236)]; [e.f(f([(v * 98, 170), (v * 146, 214), (v * 96, 360), (v * 34, 330)]), mal(c, 1.5 if v != seite else .8), False) for v in (-1, 1)]; stern(e, *f([(-200, 460)])[0], 52 * s, MESS); e.f(f(kreis(-200, 460, 15)), TRI_R)
    kopf(e, f, HW, seite, augen, mund, blickx, .94); e.f(f([(-14, -30), (10, -34), (28, 40), (34, 72), (6, 86), (-24, 74), (-10, 40)]), HW["s"]); e.s(f([(10, -30), (30, 44), (34, 72), (6, 86)]), 8 * s, HW["t"])
    for v in (-1, 1): e.f(f([(v * 116, -120), (v * 88, -60), (v * 84, 40), (v * 104, 70), (v * 124, 10)]), WHAAR if v != seite else mal(WHAAR, .6))
    e.f(f([(-120, -50), (-130, -130), (-70, -196), (0, -206), (70, -196), (130, -130), (120, -50), (70, -124), (10, -96), (-60, -128)]), WHAAR); e.rillen(np.array(f([(-120, -60), (-130, -130), (0, -206), (130, -130), (120, -60), (0, -120)])), 1.1, 22 * s, 6 * s, mal(WHAAR, 1.5), 0, .5, 5)
    if hut_: wellhut(e, f, seite)
def bluecher(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Alter Preuße: weißer Schnurrbart, Schirmmütze mit rotem Band"""
    s = f.s
    if koerper: hals(e, f, HB); gewand(e, f, PREU, seite, TRI_R); [e.f(f(kreis(v * 44, y, 13)), MESS) for v in (-1, 1) for y in range(400, 1100, 90)]; [e.f(f([(v * 190, 232), (v * 330, 286), (v * 356, 350), (v * 210, 320)]), KUER) for v in (-1, 1)]; [e.f(f([(-200 - a, 470 - b), (-200 + a, 470 - b), (-200 + a, 470 + b), (-200 - a, 470 + b)]), WEISS, False) for a, b in ((14, 50), (50, 14))]
    kopf(e, f, HB, seite, augen, mund, blickx, 1.04, alt=True); [e.f(f([(v * 122, -110), (v * 104, -50), (v * 100, 50), (v * 126, 74), (v * 150, 10), (v * 146, -70)]), BHAAR if v != seite else mal(BHAAR, .7)) for v in (-1, 1)]
    e.f(f([(0, 74), (46, 72), (96, 104), (128, 176), (92, 156), (48, 124), (0, 104), (-48, 124), (-92, 156), (-128, 176), (-96, 104), (-46, 72)]), BHAAR); [e.s(f([(v * 14, 88), (v * 60, 100), (v * 100, 146)]), 6 * s, mal(BHAAR, .6)) for v in (-1, 1)]
    p = e.f(f([(-128, -92), (-176, -210), (-90, -268), (0, -280), (90, -268), (176, -210), (128, -92)]), PREU); e.in_(p, f([(seite * 40, -400), (seite * 40, 0), (seite * 300, 0), (seite * 300, -400)]), mal(PREU, .55), False); e.f(f([(-134, -156), (134, -156), (130, -96), (-130, -96)]), TRI_R, False); e.f(f([(-126, -100), (0, -84), (126, -100), (96, -52), (0, -38), (-96, -52)]), (18, 16, 24)); e.f(f(kreis(0, -126, 20)), WEISS); e.f(f(kreis(0, -126, 10)), SCHWARZ)
def pelz(e, f):
    """Bärenfellmütze über dem Tschako"""
    p = e.f(f([(-134, -80), (-168, -200), (-162, -330), (-96, -420), (0, -440), (96, -420), (162, -330), (168, -200), (134, -80), (0, -60)]), PELZ); e.rillen(p, 1.57, 20 * f.s, 8 * f.s, (96, 80, 78), 0, .6, 4); e.f(f([(-62, -110), (62, -110), (50, -220), (0, -250), (-50, -220)]), MESS); e.s(f([(130, -230), (176, -330), (168, -470)]), 40 * f.s, TRI_R)
def garde(e, f, **k): krieger(e, f, **k); pelz(e, f)
def gardist(e, x, y, s, art="marsch", hinten=False): fuss(e, x, y, s, art, hinten, True, (38, 50, 96)); pelz(e, form(*form(x, y, s)([(0, -510)])[0], s * .40))
def gardeheer(L, y, n, s, tiefe=.8, weg=None, x0=-20, x1=1100, hinten=False): e = P_(L, tiefe, (540, y), weg); [gardist(e, x, y + 8 * (i % 2), s, hinten=hinten) for i, x in enumerate(np.linspace(x0, x1, n))]; return e
def reiter(e, f, art="kuer", c=(116, 76, 54)):
    """Reiter im Galopp: kuer = Kürassier, preu = Blücher"""
    schimmel(e, f, False, c=c); s = f.s; r = KUER if art == "kuer" else PREU; g = lambda P: f([(x - 10, y - 330) for x, y in P]); e.f(f([(-80, -390), (90, -390), (70, -300), (-70, -290)]), TRI_B if art == "kuer" else TRI_R); e.s(g([(20, -60), (70, 20), (50, 130)]), 50 * s, SCHWARZ, True, False)
    q = e.f(g([(-40, -260), (-74, -160), (-60, -30), (60, -30), (76, -150), (30, -260)]), r); e.in_(q, g([(16, -300), (30, 0), (200, 0), (200, -300)]), mal(r, .6), False); e.s(g([(20, -220), (110, -270), (150, -370)]), 40 * s, mal(UNIB if art == "kuer" else PREU, .9), True, False); e.f(g(kreis(152, -384, 22)), HR["h"]); e.s(g([(152, -384), (230, -500), (260, -620)]), 13 * s, (220, 228, 236)); e.f(g(kreis(0, -304, 42, 48)), HR["h"]); e.f(g(kreis(22, -306, 6)), SCHWARZ)
    if art == "kuer": e.f(g([(-50, -310), (-46, -370), (0, -394), (46, -370), (56, -316)]), KUER); e.s(g([(10, -394), (-50, -420), (-96, -330), (-110, -250)]), 34 * s, SCHWARZ); e.f(g([(-4, -380), (10, -430), (24, -380)]), TRI_R)
    else: e.f(g([(-46, -326), (-60, -370), (0, -392), (62, -370), (50, -326)]), PREU); e.f(g([(-46, -344), (50, -344), (50, -324), (-46, -324)]), TRI_R, False); e.s(g([(10, -284), (40, -276), (54, -256)]), 16 * s, BHAAR); e.s(g([(-40, -300), (-44, -270)]), 16 * s, BHAAR)
def uhr(L, x, y, r, h, m=0, bis=None, d=2.5, t0=.2, tiefe=1.0, weg=None):
    """Taschenuhr; bis = Endzeit in Stunden, dann laufen die Zeiger"""
    e = P_(L, tiefe, (x, y), weg); e.f(kreis(x + 12, y + 16, r * 1.13, n=48), (36, 26, 34)); e.f(kreis(x, y - r * 1.3, r * .2), MESS); e.f(kreis(x, y - r * 1.3, r * .11), (60, 40, 40)); kasten(e, x - r * .09, y - r * 1.2, x + r * .09, y - r, MESS); e.f(kreis(x, y, r * 1.13, n=48), MESS); e.f(kreis(x, y, r * 1.02, n=48), mal(MESS, .6)); e.f(kreis(x, y, r * .98, n=48), PAPIER)
    for i in range(12): a = i * math.pi / 6; [e.s([(x + r * q0 * math.sin(a), y - r * q0 * math.cos(a)), (x + r * .93 * math.sin(a), y - r * .93 * math.cos(a))], r * .035, TINTE, False, False) for q0 in (.86,)]; i % 3 == 0 and e.text((x + r * .68 * math.sin(a), y - r * .68 * math.cos(a) - r * .03), {0: "12", 3: "3", 6: "6", 9: "9"}[i], FB(int(r * .28)), TINTE)
    z0 = h + m / 60; z1 = z0 if bis is None else bis; zt = lambda t: z0 + (z1 - z0) * weich((t - t0) / d); w = weg or (lambda t: (0, 0, 1, 0, 1)); zz = P_(L, tiefe + .005, (x, y), lambda t: (*w(t)[:3], zt(t) * math.pi / 6 + w(t)[3], w(t)[4])); zz.s([(x, y + r * .08), (x, y - r * .5)], r * .1, TINTE, False, False)
    mz = P_(L, tiefe + .01, (x, y), lambda t: (*w(t)[:3], zt(t) * math.tau + w(t)[3], w(t)[4])); mz.s([(x, y + r * .1), (x, y - r * .8)], r * .055, TINTE, False, False); mz.f(kreis(x, y, r * .08), TRI_R)
def rauch(L, S, t=.9, c=(236, 226, 206), v=20): e = P_(L, t, (540, 700), lambda q: (v * q, -8 * q, 1 + .03 * q, 0, .92)); [wolke(e, x, y, k, mal(c, 1 - .08 * (i % 3))) for i, (x, y, k) in enumerate(S)]
def feuer_(e, x, y, r): [e.f([(x + q * (r if i % 2 == 0 else r * .5) * math.cos(i * math.pi / 8), y + q * (r if i % 2 == 0 else r * .5) * math.sin(i * math.pi / 8)) for i in range(16)], c, False) for q, c in ((1, (240, 120, 44)), (.7, (255, 200, 90)), (.38, (255, 246, 214)))]
def pfuetzen(L, S, t=.7, c=(136, 154, 170)): p = P_(L, t); [(p.f(kreis(x, y + 6, a * 1.06, b * 1.2), (62, 52, 48)), p.f(kreis(x, y, a, b), c), p.s([(x - a * .5, y - b * .3), (x + a * .3, y - b * .3)], 6, mal(c, 1.3))) for x, y, a, b in S]
def wolken(L, c=(84, 92, 104)): w = P_(L, .3, (540, 200), lambda t: (18 * t, 0, 1, 0, 1)); [wolke(w, x, y, 1.9, mal(c, k)) for x, y, k in ((140, 150, .95), (560, 100, 1.1), (980, 170, .9))]
def hof(e, y, x=760, s=1.0, wand=(196, 170, 140)): kasten(e, x - 170 * s, y - 130 * s, x + 170 * s, y, wand); e.f([(x - 190 * s, y - 130 * s), (x - 130 * s, y - 230 * s), (x + 130 * s, y - 230 * s), (x + 190 * s, y - 130 * s)], (140, 64, 56), False); [kasten(e, x + a * s, y - 90 * s, x + (a + 40) * s, y - 40 * s, (70, 56, 60)) for a in (-120, -20, 80)]
def turm(e, x, y, s=1.0): kasten(e, x - 40 * s, y - 230 * s, x + 40 * s, y, (150, 136, 126)); e.f([(x - 52 * s, y - 230 * s), (x, y - 380 * s), (x + 52 * s, y - 230 * s)], (92, 62, 66), False); kasten(e, x - 12 * s, y - 190 * s, x + 12 * s, y - 140 * s, (56, 44, 52))
def tropfen(e, x, y, r, c=(170, 206, 232)): e.f([(x, y - r * 1.7), (x + r * .75, y - r * .2), (x + r * .6, y + r * .6), (x, y + r), (x - r * .6, y + r * .6), (x - r * .75, y - r * .2)], c); e.s([(x - r * .35, y - r * .1), (x - r * .3, y + r * .4)], r * .22, (244, 250, 255))
def tschakoliegt(e, x, y, s, d): f = form(x, y, s, False, d); tschako(e, f)
def stiefel(e, x, y, s=1.0, v=1): f = form(x, y, s, v < 0); e.f(f([(-40, -210), (44, -210), (40, -70), (120, -40), (136, 0), (-44, 0)]), (44, 34, 38), False); e.s(f([(-42, -200), (46, -200)]), 26 * s, (120, 78, 54), False, False); e.s(f([(-24, -170), (-24, -40)]), 8 * s, (100, 88, 96)); e.f(f([(-46, -4), (138, -4), (138, 14), (-46, 14)]), (24, 18, 22), False)
def britisch(e, f, lang=700, b=330, h=210):
    """Britische Flagge, wehend"""
    fahne(e, f, (TRI_B,), lang, b, h); w = lambda x: 16 * math.sin(x / b * 5.5); g = lambda x, y: (8 + b * x, -lang + 10 + h * y + w(b * x)); l = lambda A, B, d, c: e.s(f([g(A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u) for u in np.linspace(0, 1, 9)]), d * f.s, c, False, False)
    for d, c in ((36, WEISS), (13, ROTR)): l((.04, .08), (.96, .92), d, c); l((.04, .92), (.96, .08), d, c)
    for d, c in ((62, WEISS), (36, ROTR)): l((.5, 0), (.5, 1), d, c); l((0, .5), (1, .5), d, c)
def gemenge(L, y, n, s, tiefe, c, m, weg=None, seed=1, art="marsch", x0=-20, x1=1100): return heer(L, y, n, s, tiefe, seed, c, x0, x1, art, weg, muetze=m)
schritt_ = lambda p=0, v=0: (lambda t: (v * t, -abs(11 * math.sin(t * 6 + p)), 1, 0, 1))
zitter = lambda a=5, w=24: (lambda t: (a * math.sin(t * w), 0, 1, 0, 1))
schub = lambda dx, t0=0., d=.6, dy=0: (lambda t: (dx * (1 - weich((t - t0) / d)), dy * (1 - weich((t - t0) / d)), 1, 0, 1))


# ── Einstellungen ──
def s01():      # Napoleon im strömenden Regen
    L = grau(1, 1.15, y=520); wolken(L, (70, 82, 98)); e = P_(L, 1.0, (540, 900), wipp(.01, 2)); napoleon(e, form(540, 660, 1.3), "eng", "schmerz", 0)
    for i, (x, y) in enumerate(((206, 560), (872, 570), (372, 470))): p = P_(L, 1.04, (x, y), (lambda i: lambda t: (0, 900 * ((t * .9 + i * .33) % 1) ** 2, 1, 0, 1))(i)); tropfen(p, x, y, 26)
    return L
def s02():      # Titel: das nasse Feld bei Waterloo am Sonntagmorgen
    L = grau(2, 1.1, y=560); b = P_(L, .35); b.f([(-80, 800), (240, 720), (620, 760), (1160, 690), (1160, 1000), (-80, 1000)], (92, 108, 92)); turm(b, 250, 770, 1.0); hof(b, 770, 440, .62); hof(b, 760, 830, .7); boden(L, 830, ACKER, .6); pfuetzen(L, ((230, 910, 170, 24), (800, 960, 220, 30), (420, 1050, 190, 26))); schild(P_(L, 1.02, (540, 560), auf_(.5)), form(540, 470, 1.0, False, -.02), "18. Juni 1815", 330, 70, 100); return L
def s03():      # zurück aus der Verbannung
    L = meer(3, 1.1, y=350); w = P_(L, .3, (300, 300), lambda t: (14 * t, 0, 1, 0, 1)); wolke(w, 240, 200, 1.0); wolke(w, 850, 260, .8); m = P_(L, .5); wellen(m, 760); i = P_(L, .55); insel(i, 760); schild(i, form(560, 800, .7), "Elba", 150, 56, 90); e = P_(L, 1.0, (500, 860), lambda t: (-60 + 70 * t, 8 * math.sin(t * 2), 1, .025 * math.sin(t * 1.7), 1)); brigg(e, form(420, 900, .82)); nap(e, 420, 880, .5); v = P_(L, 1.1); wellen(v, 990, (30, 84, 120), 3); return L
def s04():      # in Belgien
    L = grau(4, 1.1, y=400); m = P_(L, .35); m.f([(-80, 800), (400, 740), (1160, 790), (1160, 1000), (-80, 1000)], (100, 116, 92)); turm(m, 180, 790, .8); boden(L, 830, ACKER, .6); pfuetzen(L, ((850, 930, 150, 20),)); e = P_(L, 1.0, (270, 1000), wipp(.01, 2)); e.s([(270, 400), (270, 1080)], 28, (98, 64, 48), False, False); tafelw(e, 300, 470, "Belgien", 215, 1, 104, 72); n = P_(L, 1.04, (700, 1050), schub(260, 0, .8)); nap(n, 700, 1060, 1.2); return L
def s05():      # Wellington
    L = neu((198, 66, 60), (88, 24, 36), 5, 1.1); strahlen(L, 540, 560, (222, 92, 76), .08); e = P_(L, 1.0, (540, 1000), wipp(.01, 2)); wellington(e, form(540, 600, 1.12), "eng", "ernst"); schild(P_(L, 1.05, (540, 990), auf_(seit("und ihm gegenüber", "Wellington"))), form(540, 1010, 1.0), "Wellington", 290, 68, 100); return L
def s06():      # zwei gleich große Armeen
    L = pulver(6, 1.05); boden(L, 640, (150, 134, 96), .4); h = lambda x: [(x + i * 88, 700 + j * 150) for j in range(3) for i in range(5)]
    a = P_(L, .9, (270, 900), schub(-500, 0, .5)); [fuss(a, x, y, .44, tri=True) for x, y in h(80)]; b = P_(L, .92, (810, 900), schub(500, .1, .5)); [fuss(b, x, y, .44, farbe=ROTR) for x, y in h(650)]; f = P_(L, .8, (540, 600), wipp(.02, 3)); fahne(f, form(170, 470, .62), lang=330); britisch(f, form(720, 470, .62), lang=330); g = P_(L, 1.05, (540, 300), auf_(.5)); [kasten(g, 455, y, 625, y + 34, TRI_R) for y in (270, 335)]; return L
def s07():      # irgendwo im Wald
    L = sturm(7, 1.3, y=500); b = P_(L, .4); [b.s([(x, 1000), (x + 6, 200)], 40, (52, 58, 70), False, False) for x in range(20, 1100, 150)]; m = gemenge(L, 880, 7, .6, .7, (54, 60, 86), (34, 32, 42), schritt_(0, 14)); v = P_(L, 1.1); [(v.s([(x, 1200), (x + 8, 100)], 74, (34, 36, 46), False, False), v.f(kreis(x + 6, 120, 190, 150), (38, 50, 48))) for x in (90, 1000)]; q = P_(L, 1.05, (540, 330), auf_(.3)); q.text((540, 330), "?", FB(300), MESS); return L
def s08():      # Blücher
    L = eis(8, 1.0); e = P_(L, 1.0, (540, 1000), wipp(.012, 2)); bluecher(e, form(540, 560, 1.16), "eng", "ernst"); schild(P_(L, 1.05, (540, 990), auf_(.3, .25)), form(540, 1010, 1.0), "Blücher", 230, 68, 100); return L
def karte(L, seed, h=.95): x = stein_(seed, h); L += x; m = P_(L, .5); m.s([(-60, 250), (260, 330), (560, 270), (1140, 380)], 24, (112, 160, 200)); [m.f([(x, y), (x + 26, y - 56), (x + 52, y)], (120, 142, 100), False) for x, y in ((90, 880), (150, 910), (930, 900), (980, 860), (900, 200))]
def pfeil(e, a, b, c, w=44): a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); e.s([a, b - d * w], w, c, False, False); e.f([b + d * w * .8, b - d * w * 1.1 + n * w * 1.25, b - d * w * 1.1 - n * w * 1.25], c, False)
def s09():      # das Problem auf der Karte
    L = []; karte(L, 9); r = P_(L, .9); klotz(r, 400, 340, ROTR, 4, 1.2); b = P_(L, .92); klotz(b, 400, 800, TRI_B, 4, 1.2); zweispitz(b, form(400, 800, .5)); r.text((400, 236), "Wellington", FB(74), TINTE); p = P_(L, .95, (860, 560), schub(330, .2, 1.6)); klotz(p, 850, 560, PREU, 3, 1.1); p.text((850, 462), "Blücher", FB(74), TINTE); q = P_(L, .96, (700, 660), auf_(1.5)); pfeil(q, (720, 640), (610, 750), TRI_R, 40); return L
def tisch2(L, y, c=(112, 70, 52)): e = P_(L, .96); kasten(e, -80, y, 1160, 2000, WEISS); kasten(e, -80, y + 130, 1160, 2000, c); [e.f([(x, y + 126), (x + 60, y + 170), (x + 120, y + 126)], WEISS, False) for x in range(-60, 1100, 120)]; return e
def ei(e, x, y, s, hut_=None):
    f = form(x, y, s); e.f(f([(-80, 90), (80, 90), (52, 170), (24, 190), (24, 230), (80, 250), (-80, 250), (-24, 230), (-24, 190), (-52, 170)]), (92, 124, 176), False); p = e.f(f([(0, -130), (66, -86), (96, 10), (74, 92), (0, 122), (-74, 92), (-96, 10), (-66, -86)]), (250, 236, 214)); e.in_(p, f([(36, -200), (50, 200), (200, 200), (200, -200)]), (206, 180, 158)); e.f(f([(-96, 60), (96, 60), (84, 104), (0, 124), (-84, 104)]), (92, 124, 176))
    if hut_: [(e.f(f(kreis(v * 32, -10, 13, 16)), SCHWARZ), e.s(f([(v * 14, -40), (v * 52, -48)]), 8 * s, SCHWARZ)) for v in (-1, 1)]; e.s(f([(0, -8), (12, 26), (-6, 30)]), 7 * s, (170, 120, 100)); e.s(f([(-26, 50), (0, 44), (26, 50)]), 8 * s, (150, 70, 66)); wellhut(e, form(*f([(0, 6)])[0], s * .62))
def brot(e, x, y, s): f = form(x, y, s, False, -.12); p = e.f(f([(-190, 0), (-140, -52), (0, -66), (140, -52), (190, 0), (140, 44), (-140, 44)]), (206, 140, 74)); [e.s(f([(a - 20, -44), (a + 26, 10)]), 15 * s, (244, 206, 140)) for a in (-100, -30, 40, 110)]
def s10():      # acht Uhr, Frühstück
    L = senf(10, .95); uhr(L, 850, 270, 130, 8, tiefe=.7); e = P_(L, .92, (440, 1000), wipp(.01, 2)); napoleon(e, form(430, 480, .98), "offen", "froh", 0, hut_=False); t = tisch2(L, 850); ei(t, 760, 720, .78); brot(t, 200, 856, .8); t.f(kreis(480, 890, 150, 34), KUER); t.f(kreis(480, 884, 110, 22), mal(KUER, .8)); return L
def s11():      # beste Laune
    L = senf(11, 1.12); strahlen(L, 540, 560, (250, 212, 128), .1); e = P_(L, 1.0, (540, 800), lambda t: (0, -10 * abs(math.sin(t * 7)), 1, .02 * math.sin(t * 7), 1)); napoleon(e, form(540, 600, 1.3), "zu", "lach", 0, hut_=False); return L
def s12():      # besorgte Generäle
    L = stein_(12, .9); e = P_(L, 1.0, (540, 1000), wipp(.012, 4)); ney(e, form(200, 640, .8), "gross", "auf", 14); f = form(880, 640, .8); mann(e, f, -1, "gross", "schmerz", -14, (36, 48, 98), (150, 142, 136), HR, "alt"); e.s(f([(-250, 290), (0, 560), (200, 800)]), 50, TRI_R, False, False); [e.f(f([(v * 180, 226), (v * 330, 280), (v * 350, 340), (v * 200, 316)]), MESS) for v in (-1, 1)]; f = form(540, 720, .82); mann(e, f, 1, "eng", "auf", 0, (46, 60, 116), (44, 34, 36), HR); [e.f(f([(v * 180, 226), (v * 330, 280), (v * 350, 340), (v * 200, 316)]), MESS) for v in (-1, 1)]; [e.s(f([(v * 40, 380), (v * 50, 1000)]), 20, MESS, True, False) for v in (-1, 1)]
    b = P_(L, 1.05, (540, 280), auf_(.4)); sprech(b, 330, 120, 750, 390, 540, 480); fuss(b, 470, 372, .33, farbe=ROTR); fuss(b, 540, 372, .33, farbe=ROTR); fuss(b, 610, 372, .33, farbe=ROTR); b.text((690, 270), "!", FB(150), TRI_R); return L
def s13():      # will nichts hören
    L = siegel(13, 1.05); e = P_(L, 1.0, (480, 900), wipp(.03, 5)); napoleon(e, form(470, 600, 1.12), "zu", "ernst", 0, hut_=False); h = P_(L, 1.07, (880, 800), lambda t: (0, 0, 1, .16 * math.sin(t * 6), 1)); hand_offen(h, 870, 640, -1, HN, MANTEL, (120, 900), 1.2); return L
def s14():      # Wellington als Frühstücksei
    L = senf(14, 1.05, y=420); t = P_(L, .8); kasten(t, -80, 720, 1160, 2000, WEISS); e = P_(L, 1.0, (540, 700), wipp(.03, 5)); e.f(kreis(540, 742, 260, 40), KUER); ei(e, 540, 480, 1.05, True); l = P_(L, 1.05, (900, 200), lambda q: (0, 0, 1, -.25 + .22 * abs(math.sin(q * 2.2)), 1)); l.s([(1060, 120), (800, 250)], 30, KUER, False, False); l.f(kreis(770, 268, 72, 46), KUER); l.f(kreis(770, 262, 50, 28), mal(KUER, .75)); return L
def s15():      # sofort angreifen!
    L = pulver(15, 1.1); f = P_(L, .6, (540, 700), wipp(.03, 4)); fahne(f, form(180, 700, .9)); heer(L, 760, 9, .5, .75, 3, art="marsch", weg=schritt_(0), tri=True); heer(L, 960, 7, .68, .9, 5, art="marsch", weg=schritt_(1), tri=True); e = P_(L, 1.05, (640, 300), lambda t: (30 * math.sin(t * 6), 0, 1, 0, 1)); pfeil(e, (480, 260), (900, 260), TRI_R, 74); return L
def s16():      # Regennacht im Lager
    L = nachtm(16, 1.35, y=300, k=.4); wolken(L, (54, 64, 96)); boden(L, 800, (52, 50, 62), .5); z = P_(L, .8)
    for x, y, s in ((230, 830, .8), (860, 820, .75), (540, 930, 1.15)): z.f([(x - 230 * s, y), (x, y - 300 * s), (x + 230 * s, y)], (176, 172, 170), False); z.f([(x + 20 * s, y), (x, y - 300 * s), (x + 230 * s, y)], (104, 104, 120), False); z.f([(x - 60 * s, y), (x, y - 210 * s), (x + 50 * s, y)], (255, 190, 96) if s > 1 else (40, 34, 48), False)
    pfuetzen(L, ((250, 980, 170, 24), (850, 1000, 180, 26)), .9, (84, 100, 142)); return L
def s17():      # Pferd im Schlamm
    L = grau(17, 1.1, y=400); m = P_(L, .4); m.f([(-80, 700), (500, 640), (1160, 700), (1160, 1000), (-80, 1000)], (110, 116, 96)); e = P_(L, 1.0, (520, 800), lambda t: (6 * math.sin(t * 5), 12 * math.sin(t * 3), 1, .03 * math.sin(t * 3), 1)); schimmel(e, form(480, 990, 1.35, False, -.05), False, c=(136, 88, 62)); b = P_(L, 1.02); b.f([(-80, 780), (180, 752), (420, 780), (700, 756), (900, 780), (1160, 760), (1160, 2000), (-80, 2000)], (96, 70, 52)); [b.s([(x, y), (x + 90, y - 14), (x + 190, y)], 13, (142, 108, 82)) for x, y in ((90, 850), (420, 830), (720, 870), (260, 940), (620, 960))]; [b.f(kreis(x, y, r), (96, 70, 52)) for x, y, r in ((250, 720, 16), (820, 710, 20), (640, 690, 12), (360, 700, 12))]; return L
def s18():      # Kanone im Schlamm
    L = schlamm(18, 1.15, y=400); b = P_(L, .5); b.f([(-80, 660), (500, 610), (1160, 660), (1160, 1000), (-80, 1000)], (124, 104, 82)); e = P_(L, 1.0, (520, 760), lambda t: (0, 10 * t, 1, -.02 * t, 1)); kanone(e, form(520, 640, 1.2, False, .10)); v = P_(L, 1.03); v.f([(-80, 780), (200, 756), (440, 786), (700, 750), (1160, 780), (1160, 2000), (-80, 2000)], (84, 60, 46)); [v.s([(x, y), (x + 90, y - 14), (x + 190, y)], 13, (130, 98, 74)) for x, y in ((90, 850), (420, 840), (760, 860), (260, 950), (640, 950))]; [v.f(kreis(x, y, r), (84, 60, 46)) for x, y, r in ((330, 716, 22), (720, 700, 18), (560, 730, 14))]; return L
def s19():      # er wartet
    L = grau(19, 1.15); boden(L, 860, ACKER, .5); pfuetzen(L, ((180, 960, 150, 22), (900, 990, 170, 24))); heer(L, 850, 9, .34, .5, 2, (84, 98, 140), tri=True); e = P_(L, 1.0, (480, 1000), wipp(.008, 1.5)); napoleon(e, form(500, 560, 1.1, False, .07), "zu", "ernst"); arm(e, [(150, 1300), (150, 1040), (330, 770)], 128, mal(MANTEL, .86)); e.f(kreis(362, 736, 70, 62), SCHWARZ); e.f(kreis(362, 736, 62, 54), HN["h"]); [finger(e, [(330 + i * 26, 736), (326 + i * 26, 664)], 31, HN["h"]) for i in range(4)]; e.f(kreis(366, 752, 54, 38), HN["h"]); return L
def s20():      # der Boden trocknet
    L = senf(20, 1.1, y=300); s = P_(L, .3, (540, 300), wipp(.05, 1)); [s.f([(540 + 170 * math.cos(a), 330 + 170 * math.sin(a)), (540 + 270 * math.cos(a + .1), 330 + 270 * math.sin(a + .1)), (540 + 170 * math.cos(a + .2), 330 + 170 * math.sin(a + .2))], (250, 206, 96), False) for a in np.arange(0, 6.2, .524)]; sonne(s, 540, 330, 150); boden(L, 700, (140, 106, 76), .5); pfuetzen(L, ((540, 860, 300, 60),), .8, (150, 178, 196)); r = P_(L, .9); [r.s(P, 9, (92, 66, 50)) for P in ([(60, 800), (150, 860), (120, 940), (220, 1000)], [(1000, 780), (920, 850), (980, 930), (880, 1010)], [(150, 860), (230, 840)], [(920, 850), (850, 800)])]
    [(lambda e, x: [e.s([(x, 800 - k), (x + 26, 750 - k), (x - 20, 700 - k), (x + 14, 640 - k)], 20, (246, 240, 226)) for k in (0,)])(P_(L, 1.0, (x, 700), (lambda i: lambda t: (0, -60 * ((t + i * .4) % 1.6), 1, 0, .75 * (1 - ((t + i * .4) % 1.6) / 1.6)))(i)), x) for i, x in enumerate((380, 540, 700))]; return L
def s21():      # Stunden vergehen
    L = stein_(21, .95); uhr(L, 540, 600, 330, 8, bis=11.5, d=2.0, t0=.1, weg=wipp(.03, 2)); return L
def s22():      # Mittag: die Kanonen feuern
    L = pulver(22, 1.1); boden(L, 800, (138, 116, 82), .5); e = P_(L, 1.0, (420, 760), lambda t: (-60 * math.exp(-t * 3) * (t > .02), 0, 1, 0, 1)); kanone(e, form(400, 700, 1.0, False, -.04)); g = P_(L, 1.04, (850, 560), lambda t: (0, 0, .5 + 1.0 * weich(t / .12), .2 * math.sin(t * 20), 1 - weich((t - .5) / .5))); feuer_(g, 850, 550, 200); r = P_(L, 1.02, (850, 560), lambda t: (60 * t, -20 * t, .5 + .5 * weich(t / 1.2), 0, .9 * weich((t - .3) / .4))); [wolke(r, x, y, k, (238, 228, 206)) for x, y, k in ((800, 520, 1.3), (930, 600, 1.2), (860, 420, 1.0))]; uhr(L, 270, 260, 120, 11, 35, tiefe=.7); return L
def s23():      # Blick durchs Fernrohr
    L = eis(23, .95); e = P_(L, 1.0, (450, 1000), wipp(.012, 1.6)); napoleon(e, form(430, 610, 1.12), "offen", "ernst", 14); f = form(486, 596, 1.0, False, -.14); e.f(f([(0, -30), (190, -40), (190, 40), (0, 30)]), (122, 80, 54), False); e.f(f([(190, -50), (400, -62), (400, 62), (190, 50)]), MESS, False); e.f(f([(190, 10), (400, 14), (400, 62), (190, 50)]), mal(MESS, .6), False); e.f(f([(392, -72), (424, -72), (424, 72), (392, 72)]), mal(MESS, .8), False); e.f(f([(-12, -40), (14, -40), (14, 40), (-12, 40)]), SCHWARZ, False); arm(e, [(860, 1300), (820, 960), (690, 660)], 118, mal(MANTEL, .8)); e.f(kreis(690, 620, 62, 56), SCHWARZ); [finger(e, [(652 + i * 26, 640), (644 + i * 26, 556)], 30, HN["h"]) for i in range(4)]; return L
def s24():      # dunkle Kolonne am Horizont
    L = eis(24, 1.05, y=400); m = P_(L, .4); m.f([(-80, 700), (300, 640), (700, 670), (1160, 620), (1160, 2000), (-80, 2000)], (122, 142, 104)); [m.f(kreis(x, 640, 60, 50), (70, 96, 74)) for x in (860, 930, 1000)]; heer(L, 690, 16, .16, .6, 3, PREU, 150, 900, "marsch", lambda t: (-22 * t, 0, 1 + .06 * t, 0, 1), muetze=(26, 24, 34)); heer(L, 740, 15, .2, .65, 4, PREU, 150, 940, "marsch", lambda t: (-26 * t, 0, 1 + .06 * t, 0, 1), muetze=(26, 24, 34))
    r = P_(L, 1.1, (540, 580), lambda t: (26 * math.sin(t * 1.1), 0, 1, 0, 1)); a = [(540 + 400 * math.cos(q), 580 + 400 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 80)]; r.f([(-300, -300), (1400, -300), (1400, 2300), (-300, 2300), (-300, -300), (-300, 580), (140, 580)] + [(540 - 400 * math.cos(q), 580 - 400 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 80)] + [(140, 580), (-300, 580)], (20, 18, 30), False); r.s(a, 26, MESS, False, False); return L
def preussen(L, S, f_=True):
    if f_: f = P_(L, .6, (540, 700), wipp(.03, 4)); fahne(f, form(200, 760, 1.0), (WEISS, (34, 32, 42), WEISS), b=340, h=220); fahne(f, form(700, 760, 1.0), (WEISS, (34, 32, 42), WEISS), b=340, h=220)
    [gemenge(L, y, n, s, t, PREU, (30, 28, 38), schritt_(i, 0), i + 2) for i, (y, n, s, t) in enumerate(S)]
def s25():      # es sind die Preußen
    L = sturm(25, 1.4); preussen(L, ((800, 9, .5, .75), (1000, 6, .82, 1.0))); return L
def s26():      # Reiterangriff
    L = pulver(26, 1.05); boden(L, 840, (142, 120, 84), .5); rauch(L, ((120, 560, 1.2), (900, 500, 1.3)), .4); b = P_(L, .85, (250, 800), lambda t: (-260 + 110 * t, -26 * abs(math.sin(t * 7 + 1)), 1, .03 * math.sin(t * 7 + 1), 1)); reiter(b, form(620, 880, .85), c=(92, 64, 52)); e = P_(L, 1.0, (420, 900), lambda t: (-200 + 90 * t, -34 * abs(math.sin(t * 7)), 1, .035 * math.sin(t * 7), 1)); reiter(e, form(430, 1040, 1.12)); s = P_(L, 1.05, (200, 1000), lambda t: (-120 * (t * 2 % 1), 0, 1, 0, 1 - (t * 2 % 1))); wolke(s, 120, 1000, .6, (222, 200, 160)); return L
def s27():      # die Rotröcke halten stand
    L = siegel(27, .8); boden(L, 700, (120, 116, 84), .4); f = P_(L, .55, (540, 700), wipp(.02, 3)); britisch(f, form(420, 720, 1.0), b=340, h=220); heer(L, 760, 10, .5, .8, 2, ROTR); heer(L, 960, 7, .74, 1.0, 5, ROTR); return L
def s28():      # es werden weniger
    L = grau(28, .95); boden(L, 780, ACKER, .4); pl = [(x, y, s) for y, s, X in ((770, .52, (110, 325, 540, 755, 970)), (990, .8, (200, 760, 430))) for x in X]; weg_ = {0: .3, 3: .6, 7: .95, 1: 1.3, 4: 1.6}
    for i, (x, y, s) in enumerate(pl): e = P_(L, .9 + i * .01, (x, y), (lambda t0: lambda t: (0, 0, 1, 0, 1 - weich((t - t0) / .35)))(weg_[i]) if i in weg_ else wipp(.01, 2, i)); fuss(e, x, y, s, farbe=ROTR)
    return L
def s29():      # Wellington sieht auf die Uhr
    L = sturm(29, 1.25); e = P_(L, 1.0, (420, 1000), wipp(.01, 2)); wellington(e, form(380, 580, 1.08), "eng", "schmerz", 14); uhr(L, 800, 780, 150, 16, 10, tiefe=1.05); h = P_(L, 1.07); arm(h, [(860, 1400), (880, 1180), (820, 990)], 116, (40, 48, 80)); [finger(h, [(740 + i * 44, 980), (736 + i * 44, 910)], 38, HW["h"]) for i in range(4)]; return L
def s30():      # die Nacht oder die Preußen
    L = nachtm(30, 1.3, y=400, k=.4); h = P_(L, .3); h.f([(560, -80), (1160, -80), (1160, 2000), (440, 2000)], (176, 120, 78), False); h.f(kreis(260, 300, 120, n=40), (246, 238, 206)); h.f(kreis(310, 270, 104, n=40), (38, 52, 104)); [stern(h, x, y, 16) for x, y in ((90, 160), (430, 170), (110, 480), (420, 440))]; p = P_(L, .8, (840, 600), schub(260, .4, 1.6)); fahne(p, form(760, 560, .62), (WEISS, (34, 32, 42), WEISS), lang=420); [fuss(p, x, 640, .52, "marsch", farbe=PREU, muetze=(30, 28, 38)) for x in (690, 830, 970)]; e = P_(L, 1.0, (540, 760), wipp(.008, 2)); wellington(e, form(500, 640, .56), "offen", "ernst", koerper=True); return L
def s31():      # Blücher greift ein
    L = eis(31, .95); boden(L, 860, (118, 112, 84), .5); preussen(L, ((780, 10, .46, .7),), False); e = P_(L, 1.0, (500, 900), lambda t: (-160 + 90 * t, -34 * abs(math.sin(t * 7)), 1, .035 * math.sin(t * 7), 1)); reiter(e, form(440, 1050, 1.15), "preu", (206, 200, 198)); uhr(L, 880, 250, 120, 16, 30, tiefe=.7); return L
def s32():      # in die Seite
    L = []; karte(L, 32); r = P_(L, .9); klotz(r, 400, 330, ROTR, 4, 1.2); b = P_(L, .92, (400, 700), lambda t: (-14 * abs(math.sin(t * 9)) * (t > .8), 0, 1, -.03 * weich((t - .8) / .3), 1)); klotz(b, 400, 700, TRI_B, 4, 1.2); zweispitz(b, form(400, 706, .5)); p = P_(L, .95, (860, 700), schub(300, 0, .8)); klotz(p, 960, 700, PREU, 2, 1.2); pfeil(p, (850, 700), (640, 700), PREU, 60); x = P_(L, 1.0, (600, 690), lambda t: (0, 0, .3 + .8 * weich((t - .75) / .15), .1 * math.sin(t * 14), weich((t - .75) / .1))); feuer_(x, 600, 690, 100); return L
def s33():      # an zwei Stellen
    L = pulver(33, .9); e = P_(L, 1.0, (540, 800), lambda t: (0, 0, 1, .06 * math.sin(t * 4), 1)); napoleon(e, form(540, 620, 1.12), "gross", "schmerz", 0); a = P_(L, 1.05, (160, 400), lambda t: (24 * math.sin(t * 8), 0, 1, 0, 1)); pfeil(a, (20, 330), (230, 460), ROTR, 70); b = P_(L, 1.05, (920, 400), lambda t: (-24 * math.sin(t * 8), 0, 1, 0, 1)); pfeil(b, (1060, 330), (850, 460), PREU, 70); return L
def s34():      # halb acht: die Sonne sinkt
    L = abend(34, 1.1, y=760); s = P_(L, .3, (540, 800), lambda t: (0, 22 * t, 1, 0, 1)); sonne(s, 760, 760, 170, (250, 186, 92)); boden(L, 880, (70, 42, 48), .5); heer(L, 890, 12, .26, .5, 3, (74, 46, 62), muetze=(54, 32, 46)); e = P_(L, 1.0, (330, 1000), wipp(.008, 2)); nap(e, 330, 1070, 1.15, True); uhr(L, 760, 300, 150, 19, 30, tiefe=.8); return L
def s35():      # alles auf eine Karte
    L = neu((44, 120, 88), (16, 52, 46), 35, 1.1); k = P_(L, 1.0, (540, 560), lambda t: (0, -700 * (1 - weich((t - .5) / .25)), 1.5 - .5 * weich((t - .5) / .25), -.5 * (1 - weich((t - .5) / .25)) + .06, 1)); f = form(540, 580, 2.3); k.f(f([(-112, -156), (122, -156), (122, 168), (-112, 168)]), (14, 34, 32), False); k.f(f([(-116, -164), (116, -164), (116, 160), (-116, 160)]), PAPIER, False); g = form(540, 700, .92); garde(k, g, augen="eng", koerper=False); [k.text((540 + v * 216, 580 + v * 305), "G", FB(96), TRI_R) for v in (-1, 1)]; return L
def s36():      # die Garde marschiert
    L = abend(36, 1.0, y=500); boden(L, 700, (104, 70, 60), .4); f = P_(L, .6, (540, 700), wipp(.03, 4)); fahne(f, form(480, 740, 1.0), b=340, h=220); gardeheer(L, 800, 8, .5, .75, schritt_(0)); gardeheer(L, 1010, 6, .72, 1.0, schritt_(1)); return L
def s37():      # seine besten Soldaten
    L = kaiser(37, 1.0); strahlen(L, 540, 560, (96, 138, 210), .1); e = P_(L, 1.0, (540, 1000), wipp(.012, 3)); garde(e, form(540, 660, 1.1), augen="eng", tri=True); return L
def s38():      # zurückgeschlagen
    L = abend(38, .9); boden(L, 720, (100, 68, 60), .4); g = P_(L, .8, (780, 700), lambda t: (40 * t, 0, 1, .05 * t, 1)); [gardist(g, x, y, .5) for x, y in ((760, 720), (900, 760), (1020, 710))]; r = P_(L, 1.0, (260, 1000), lambda t: (-12 * abs(math.sin(t * 9)), 0, 1, 0, 1))
    for x, y, s in ((90, 830, .6), (240, 920, .7), (110, 1030, .84)): f = form(x, y, s); fuss(r, x, y, s, farbe=ROTR); r.s(f([(40, -400), (330, -430)]), 20 * s, (106, 66, 48), False, False); r.s(f([(330, -430), (440, -442)]), 11 * s, KUER, False, False); r.s(f([(70, -430), (150, -390), (210, -410)]), 36 * s, ROTR, True, False); r.f(f(kreis(214, -412, 22)), HR["h"])
    for i, (x, y, k) in enumerate(((400, 556, 92), (580, 600, 108), (510, 640, 124))): m = P_(L, 1.03, (x, y), (lambda i: lambda t: (0, 0, .6 + .5 * abs(math.sin(t * 6 + i * 2)), 0, 1.0 if math.sin(t * 6 + i * 2) > 0 else .25))(i)); feuer_(m, x, y, k)
    return L
def s39():      # die anderen sehen es
    L = sturm(39, 1.2); e = P_(L, 1.0, (540, 900), wipp(.02, 6)); [krieger(e, form(x, y, .9), "gross", "auf", b, tri=True, bart_=k, haar=h) for x, y, b, k, h in ((230, 600, 14, True, (110, 70, 46)), (850, 600, -14, False, (60, 44, 40)), (540, 720, 0, False, (150, 100, 60)))]; return L
def s40():      # Flucht
    L = abend(40, .85, y=400); boden(L, 660, (112, 80, 66), .4); [(lambda e, y, s, X: [fuss(e, x, y, s, "marsch", True, True) for x in X])(P_(L, t, (540, y), (lambda i: lambda q: (0, -(20 + 10 * i) * q - 24 * abs(math.sin(q * 9 + i)), 1 - .06 * q, .03 * math.sin(q * 9 + i), 1))(i)), y, s, X) for i, (t, y, s, X) in enumerate(((.7, 740, .36, (150, 330, 520, 700, 900)), (.9, 880, .56, (240, 540, 830)), (1.0, 1060, .84, (330, 760))))]
    d = P_(L, 1.03, (560, 1000), lambda t: (0, 0, 1, .4 * weich(t / .5), 1)); d.f([(470, 930), (650, 930), (640, 1040), (480, 1040)], (214, 170, 84), False); d.f(kreis(560, 930, 90, 26), WEISS); d.s([(470, 940), (520, 1036), (560, 944), (600, 1036), (650, 944)], 7, TRI_R, False, False); return L
def s41():      # verlassenes Feld
    L = nachtm(41, 1.25, x=780, y=260, r=700); h = P_(L, .2); h.f(kreis(790, 260, 86, n=40), (240, 232, 206)); m = P_(L, .4); m.f([(-80, 720), (400, 670), (1160, 710), (1160, 1000), (-80, 1000)], (44, 52, 78)); hof(m, 710, 260, .6, (84, 82, 104)); boden(L, 780, (62, 60, 76), .6); e = P_(L, 1.0); R_ = (96, 72, 70); [e.s([(700 + 130 * math.cos(a), 890 + 130 * math.sin(a)) for a in np.linspace(.3, 5.4, 40)], 24, R_, True, False)]; [e.s([(700, 890), (700 + 124 * math.cos(a), 890 + 124 * math.sin(a))], 16, R_, False, False) for a in np.arange(1, 7) * .785]; tschakoliegt(e, 290, 1010, .62, -1.3); fahne(e, form(470, 1010, .8, False, .32), lang=560); e.s([(120, 960), (330, 860)], 14, (150, 156, 176), False, False); return L
def s42():      # leere Stiefel, so weit man sieht
    L = nachtm(42, 1.1, y=420); boden(L, 480, (58, 58, 78), .4); 
    for j, (y, s, n) in enumerate(((560, .28, 9), (650, .38, 7), (770, .54, 5), (930, .78, 4))): e = P_(L, .5 + j * .15); [(stiefel(e, x - 30 * s, y, s), stiefel(e, x + 90 * s, y + 10 * s, s)) for x in np.linspace(60, 940, n)]
    schild(P_(L, 1.05, (540, 260), auf_(seit("mehr als vierzigtausend", "vierzigtausend"))), form(540, 270, 1.0), "über 40 000", 330, 74, 112, TRI_R); return L
def s43():      # Wellington feiert nicht
    L = grau(43, .85); e = P_(L, 1.0, (540, 1000), wipp(.006, 1.2)); wellington(e, form(540, 560, 1.24, False, .06), "zu", "schmerz", hut_=False); return L
def s44():      # die Waage steht fast gleich
    L = pulver(44, .9, y=420); e = P_(L, .9); e.s([(540, 220), (540, 800)], 30, mal(MESS, .8), False, False); e.f([(400, 800), (680, 800), (640, 760), (440, 760)], mal(MESS, .7), False); w = lambda t: .035 + .05 * math.sin(t * 2.4); b = P_(L, 1.0, (540, 240), lambda t: (0, 0, 1, w(t), 1)); b.s([(200, 240), (880, 240)], 28, MESS, False, False); b.f(kreis(540, 240, 34), mal(MESS, 1.2))
    for v in (-1, 1): x = 540 + v * 335; p = P_(L, 1.02, (x, 240), (lambda v: lambda t: (0, v * 335 * math.sin(w(t)), 1, 0, 1))(v)); [p.s([(x, 240), (x + a, 560)], 8, mal(MESS, .7), False, False) for a in (-140, 140)]; p.f([(x - 160, 556), (x + 160, 556), (x + 90, 620), (x - 90, 620)], MESS); (zweispitz(p, form(x, 590, .5)) if v < 0 else wellhut(p, form(x, 610, .62)))
    return L
def s45():      # Abdankung
    L = siegel(45, .85); p = P_(L, .95, (440, 640), wipp(.008, 2)); f = form(440, 600, .92, False, -.05); blatt(p, f, 340, 420); ft(p, f, 0, -300, "Abdankung", 118, TINTE); ft(p, f, 0, -190, "22. Juni 1815", 74, TRI_R, 0, FK); boegen(p, 200, 540, 440, 52, 5); p.f(f(kreis(180, 320, 56)), TRI_R); k = P_(L, 1.05, (800, 800), lambda t: (0, -500 * (1 - weich(t / .5)) ** 2 - 40 * abs(math.sin(min(t, 1.4) * 5)) * (t > .5) * max(0, 1.4 - t), 1, .35 * weich(t / .7), 1)); krone(k, form(800, 920, 1.1)); return L
def s46():      # an Bord nach Süden
    L = eis(46, .9, y=300); w = P_(L, .3, (300, 300), lambda t: (-20 * t, 0, 1, 0, 1)); wolke(w, 200, 220, 1.2); wolke(w, 900, 180, 1.0); m = P_(L, .5); wellen(m, 780, (52, 96, 128)); e = P_(L, 1.0, (500, 860), lambda t: (120 - 70 * t, 10 * math.sin(t * 2), 1, .03 * math.sin(t * 1.7), 1)); brigg(e, form(520, 820, 1.0, True)); nap(e, 700, 780, .42); v = P_(L, 1.1); wellen(v, 940, (30, 66, 100), 3, (130, 170, 196)); return L
def s47():      # St. Helena auf der Karte
    L = meer(47, .9); m = P_(L, .8); c = (232, 212, 164); sa = [(-60, 260), (120, 300), (250, 420), (330, 520), (260, 680), (200, 800), (130, 920), (90, 1060), (-60, 1100)]; af = [(560, 60), (700, 40), (860, 60), (1140, 60), (1140, 1000), (980, 1000), (900, 860), (860, 700), (850, 560), (800, 470), (680, 450), (580, 390), (540, 280), (530, 160)]
    for P in (sa, af): m.f([(x + 12, y + 16) for x, y in P], (24, 60, 84)); m.f(P, c)
    m.text((128, 560), "Südamerika", FK(56), TINTE, dreh=-62); m.text((890, 250), "Afrika", FK(92), TINTE); p = P_(L, .95, (570, 660), lambda t: (0, 0, 1 + .25 * abs(math.sin(t * 3)), 0, 1)); p.s([(570 + 62 * math.cos(a), 660 + 62 * math.sin(a)) for a in np.linspace(0, 6.4, 40)], 13, TRI_R, True, False); p.f(kreis(570, 660, 15), TINTE); schild(P_(L, 1.0, (540, 850), auf_(.4)), form(520, 830, 1.0), "Sankt Helena", 300, 62, 92); return L
def s48():      # allein auf der Klippe
    L = abend(48, 1.0, y=560); s = P_(L, .3, (360, 600), lambda t: (0, 16 * t, 1, 0, 1)); sonne(s, 330, 600, 140, (252, 196, 110)); m = P_(L, .45); wellen(m, 660, (110, 66, 96), 2, (250, 180, 130)); k = P_(L, .95); k.f([(1160, 640), (820, 690), (600, 760), (500, 860), (470, 1100), (430, 2000), (1160, 2000)], (62, 42, 56), False); k.f([(1160, 640), (820, 690), (600, 760), (640, 800), (1160, 740)], (104, 72, 78), False); e = P_(L, 1.0, (760, 760), wipp(.006, 1.4)); nap(e, 770, 750, 1.0, True); v = P_(L, .6, (300, 300), lambda t: (30 * t, -10 * t, 1, 0, 1)); [v.s([(x - 44, y - 16), (x - 18, y - 24), (x, y), (x + 18, y - 24), (x + 44, y - 16)], 10, (60, 40, 56)) for x, y in ((220, 330), (330, 260), (460, 360))]; return L
def s49():      # mit Regenschirm
    L = grau(49, 1.2); wolken(L, (90, 100, 116)); e = P_(L, 1.0, (540, 1000), wipp(.012, 2)); napoleon(e, form(520, 720, .96), "offen", "ernst", 10); u = P_(L, 1.04, (840, 1000), wipp(.02, 2.2)); u.s([(850, 1080), (850, 300)], 20, (110, 74, 52), False, False); q = u.f([(200 + 330, 400), (600, 240), (760, 150), (850, 130), (940, 150), (1080, 230), (1160, 390), (1040, 350), (950, 392), (850, 350), (740, 396), (640, 354)], TRI_R, False); u.f([(850, 130), (940, 150), (1080, 230), (1160, 390), (1040, 350), (950, 392), (850, 350)], mal(TRI_R, .62), False); u.f(kreis(850, 900, 62), SCHWARZ); u.f(kreis(850, 900, 55), HN["h"]); [finger(u, [(816, 872 + i * 28), (884, 874 + i * 28)], 28, HN["h"]) for i in range(3)]; arm(u, [(720, 1350), (780, 1130), (840, 960)], 116, mal(MANTEL, .8)); return L
def s50():      # die Uhr läuft rückwärts
    L = nachtm(50, 1.4, y=560, k=.8); uhr(L, 540, 580, 320, 11, 30, bis=8.0, d=2.2, t0=.1, weg=wipp(.03, 2)); a = P_(L, .8, (540, 580), lambda t: (0, 0, 1, -.9 * t, 1)); a.s([(540 + 440 * math.cos(q), 580 + 440 * math.sin(q)) for q in np.linspace(-1.2, 1.6, 40)], 26, MESS, True, False); q = -1.2; X, Y = 540 + 440 * math.cos(q), 580 + 440 * math.sin(q); a.f([(X - 74, Y - 30), (X + 34, Y - 60), (X + 22, Y + 56)], MESS, False); return L
def s51():      # Tagtraum: früher Angriff im Sonnenschein
    L = senf(51, 1.2, y=300); s = P_(L, .3); sonne(s, 200, 230, 100); m = P_(L, .4); m.f([(-80, 800), (500, 740), (1160, 790), (1160, 1000), (-80, 1000)], (140, 160, 100)); boden(L, 840, (156, 170, 104), .5); heer(L, 850, 10, .34, .6, 3, art="marsch", weg=schritt_(0, 20), tri=True); e = P_(L, 1.0, (520, 900), lambda t: (-120 + 60 * t, -34 * abs(math.sin(t * 7)), 1, .035 * math.sin(t * 7), 1)); schimmel(e, form(460, 1050, 1.2)); uhr(L, 850, 270, 125, 8, tiefe=.7); return L
def schueler(e, f, augen, mund): mann(e, f, 1, augen, mund, 0, (232, 124, 60), (92, 60, 44), HR); e.f(f([(-84, 196), (0, 250), (84, 196), (110, 250), (0, 330), (-110, 250)]), (196, 94, 44)); [e.s(f([(v * 34, 300), (v * 40, 430)]), 11 * f.s, WEISS, False, False) for v in (-1, 1)]
def pruefung(e, x, y, d, t, note=None, s=.62): f = form(x, y, s, False, d); blatt(e, f, 250, 330); ft(e, f, 0, -250, t, 96); boegen(e, *f([(-190, -150)])[0], 330 * s, 70 * s, 6, (120, 112, 130), 4, 5); note and ft(e, f, 60, 160, note, 300, TRI_R, 10)
def s52():      # die Prüfung
    L = eis(52, 1.0); b = P_(L, .4); kasten(b, 90, 120, 990, 560, (40, 78, 66)); b.s([(90, 120), (990, 120), (990, 560), (90, 560), (90, 120)], 22, (150, 106, 72), False, False); b.text((540, 210), "Prüfung", FB(110), WEISS); e = P_(L, .95, (540, 1000), wipp(.014, 3)); schueler(e, form(540, 620, .98), "zu", "froh"); t = P_(L, 1.0); kasten(t, -80, 980, 1160, 2000, (150, 104, 70)); kasten(t, -80, 980, 1160, 1000, (190, 140, 98)); t.f([(360, 1070), (400, 1000), (690, 1000), (730, 1070)], PAPIER, False); return L
def s53():      # wird ein Spaziergang
    L = siegel(53, 1.0); e = P_(L, .95, (380, 1000), zitter(4, 22)); schueler(e, form(360, 600, 1.02), "gross", "schmerz"); p = P_(L, 1.05, (770, 660), FH(.7, .25, -200)); pruefung(p, 770, 640, .08, "Test", "6", .84); return L
def s54():      # sein Waterloo erleben
    L = grau(54, 1.1, y=620); wolken(L, (78, 88, 102)); boden(L, 840, ACKER, .4); pfuetzen(L, ((160, 930, 150, 22), (930, 950, 160, 24))); e = P_(L, 1.0, (540, 1000), wipp(.01, 1.8)); napoleon(e, form(540, 700, 1.1), "zu", "schmerz"); return L


PLAN = [("s01", None, "regen", "hart"), ("s02", "Es ist der", "regen", "blende"), ("s03", "Im ersten Teil", "", "hart"), ("s04", "Jetzt steht er", "", "hart"), ("s05", "und ihm gegenüber", "", "schlag"), ("s06", "Beide Armeen sind", "", "hart"), ("s07", "Irgendwo in der", "nebel", "blende"), ("s08", "unter dem alten", "", "hart"), ("s09", "Wenn die rechtzeitig", "", "hart"),
        ("s10", "Um acht Uhr", "gold", "blende"), ("s11", "und ist bester", "gold", "hart"), ("s12", "Seine Generäle warnen", "", "hart"), ("s13", "Davon will er", "", "hart"), ("s14", "Wellington ist ein", "", "hart"), ("s15", "Dabei müsste er", "staub", "schlag"), ("s16", "In der Nacht", "regen", "tinte"), ("s17", "geregnet dass die", "regen", "hart"), ("s18", "schweren Kanonen im", "", "hart"), ("s19", "Also wartet er", "", "hart"), ("s20", "bis der Boden", "gold", "hart"), ("s21", "Es vergehen mehrere", "", "hart"),
        ("s22", "Erst gegen Mittag", "funken", "schlag"), ("s23", "Kurz nach eins", "", "blende"), ("s24", "in der Ferne", "", "hart"), ("s25", "Es sind die", "nebel", "schlag"), ("s26", "Am Nachmittag greifen", "staub", "hart"), ("s27", "Wellingtons Männer halten", "", "hart"), ("s28", "aber es werden", "nebel", "hart"), ("s29", "Er weiß dass", "", "blende"), ("s30", "Entweder muss die", "", "hart"),
        ("s31", "Gegen halb fünf", "", "schlag"), ("s32", "und fallen den", "", "hart"), ("s33", "Napoleon muss jetzt", "staub", "hart"), ("s34", "Um halb acht", "glut", "blende"), ("s35", "setzt er alles", "", "hart"), ("s36", "und schickt seine", "glut", "hart"), ("s37", "seine besten Soldaten", "", "hart"), ("s38", "Doch auch sie", "funken", "schlag"), ("s39", "Als die anderen", "", "hart"), ("s40", "sehen laufen sie", "glut", "hart"),
        ("s41", "Am Ende des", "nebel", "tinte"), ("s42", "mehr als vierzigtausend", "", "hart"), ("s43", "Wellington feiert nicht", "", "blende"), ("s44", "Es war die", "", "hart"), ("s45", "Vier Tage später", "", "blende"), ("s46", "diesmal endgültig", "", "hart"), ("s47", "auf die Insel", "", "hart"), ("s48", "Von dort kommt", "staub", "blende"), ("s49", "Der Regen allein", "regen", "hart"), ("s50", "Aber wer weiß", "", "hart"), ("s51", "wenn Napoleon ein", "gold", "blende"), ("s52", "Schick das jemandem", "", "hart"), ("s53", "das wird ein", "", "hart"), ("s54", "Bis heute sagt", "regen", "blende")]
ZITATE = [("Wellington ist ein", "Frühstück", "Napoleon zu seinen Generälen,", "Waterloo, 18. Juni 1815"), ("Entweder muss die", "Preußen", "Wellington in der Schlacht,", "18. Juni 1815"), ("Es war die", "hat", "Wellington über seinen Sieg,", "Juni 1815")]
TITEL = ("s02", [("NAPOLEON", 170, "GARABD.TTF", 100, 8, False), ("TEIL 2: WATERLOO", 266, "GARABD.TTF", 60, 5, True)]); SCHLUSS = [("sein", 130, "GARAIT.TTF", 84, 0, False), ("WATERLOO", 232, "GARABD.TTF", 104, 8, True)]
ZEITEN = {}; STOESSE = [("alles auf eine", 0, .3)]; ERSETZEN = {"achtzehnhundertfünfzehn": "1815", "achtzehnte": "18.", "vierzigtausend": "40 000"}; STICH = (1.0, 1.0, .98)
