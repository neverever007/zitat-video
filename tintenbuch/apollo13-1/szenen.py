"""Apollo 13, Teil 1: Weltraumschwarz, Siebziger-Orange, Senfgelb und Türkis. Eigene Dinge: Apollo-Raumschiff mit Mondlandefähre, Erde und Mond, Astronauten mit Funkhaube, Schalttafel, Sauerstofftank, Kontrollraum, Röhrenfernseher, Flugbahn, Socke. Technik und Karten sind vereinfacht."""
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
ORA, SENF, TUERK, CREME, AVO, ROT_ = (232, 104, 44), (236, 178, 60), (52, 150, 150), (244, 230, 200), (128, 140, 66), (214, 48, 36)
SILBER, SILB2, SILB3, FOLIE, FOLIE2, ALL_ = (214, 218, 220), (140, 150, 158), (62, 72, 84), (232, 168, 58), (150, 90, 30), (8, 12, 20)
WEISS, GRUEN, ANZ = (246, 242, 232), (112, 190, 92), (232, 232, 226)
HA = dict(h=(238, 192, 160), s=(176, 112, 90), t=(50, 32, 38), l=(166, 78, 70), b=(84, 54, 36))
raum = lambda s=3, h=1.0, **a: neu((16, 34, 48), (8, 12, 24), s, h, **dict(dict(c=(90, 190, 200), k=.3), **a))
oran = lambda s=5, h=1.0, **a: neu((236, 128, 62), (150, 56, 36), s, h, **a)
senf = lambda s=7, h=1.0, **a: neu((238, 190, 90), (170, 104, 44), s, h, **a)
tuer_ = lambda s=9, h=1.0, **a: neu((70, 160, 156), (22, 66, 80), s, h, **dict(dict(c=(210, 255, 240), k=.35), **a))
avo = lambda s=11, h=1.0, **a: neu((160, 168, 92), (76, 78, 44), s, h, **a)
crem = lambda s=13, h=1.0, **a: neu((228, 208, 172), (150, 112, 84), s, h, **dict(dict(k=.3), **a))
rotl = lambda s=15, h=1.0, **a: neu((150, 34, 30), (48, 12, 18), s, h, **dict(dict(c=(255, 110, 70), k=.5), **a))


# ── Weltraum ──
def sterne(L, n=46, seed=2, y1=1150): e = P_(L, .08); r = np.random.default_rng(seed); [e.f(kreis(r.uniform(10, 1070), r.uniform(10, y1), r.uniform(1.5, 4.5), n=8), (220, 236, 240)) for _ in range(n)]; [stern(e, r.uniform(20, 1060), r.uniform(20, y1), r.uniform(8, 17), (250, 236, 200)) for _ in range(n // 6)]
def mond(e, x, y, r, k=1.0):
    p = e.f(kreis(x, y, r, n=50), mal((214, 208, 192), k)); e.in_(p, kreis(x + r * .55, y + r * .2, r * 1.0, n=40), mal((158, 152, 144), k))
    for a, b, c in ((-.45, -.35, .2), (-.1, .3, .26), (.35, -.45, .15), (-.6, .25, .11), (.05, -.12, .12), (.5, .2, .17), (.2, .68, .12), (-.3, .72, .09), (-.05, -.72, .12)):
        e.in_(p, kreis(x + a * r, y + b * r, c * r), mal((118, 112, 110), k)); e.in_(p, kreis(x + (a + .03) * r, y + (b + .035) * r, c * r * .82), mal((176, 170, 158), k))
def erde(e, x, y, r):
    p = e.f(kreis(x, y, r, n=50), (48, 122, 178)); g = lambda q: [(x + a * r, y + b * r) for a, b in q]
    for q in ([(-.75, -.6), (-.3, -.8), (.05, -.62), (-.08, -.35), (-.3, -.22), (-.28, -.02), (-.5, -.12), (-.72, -.3)], [(-.22, .02), (.08, .06), (.22, .28), (.02, .55), (-.06, .85), (-.2, .5)], [(.5, -.6), (.9, -.5), (1.0, .1), (.7, .2), (.52, -.1), (.42, -.35)]): e.in_(p, g(q), (116, 150, 82))
    for q in ([(-.95, -.1), (-.4, .06), (.2, -.06), (.3, .02), (-.4, .17), (-.9, .05)], [(-.1, -.72), (.4, -.5), (.8, -.42), (.3, -.38)], [(.1, .6), (.6, .42), (.8, .5), (.3, .72)], [(-.8, .45), (-.4, .5), (-.35, .6), (-.7, .58)]): e.in_(p, g(q), WEISS)
    e.in_(p, g([(.25, -1.2), (.55, -.5), (.6, .2), (.3, 1.2), (1.3, 1.2), (1.3, -1.2)]), (18, 46, 86))
def faehre(e, f, k=1.0, licht_=True):
    """Mondlandefähre aufrecht, Mitte zwischen Ober- und Unterteil"""
    s = f.s; M_ = lambda c: mal(c, k)
    for v in (-1, 1): e.s(f([(v * 90, 40), (v * 176, 196)]), 13 * s, M_(FOLIE2), False, False); e.s(f([(v * 104, 112), (v * 150, 150)]), 9 * s, M_(FOLIE2), False, False); e.f(f([(v * 146, 192), (v * 206, 192), (v * 198, 212), (v * 154, 212)]), M_(SILBER), False)
    e.f(f([(-30, 108), (30, 108), (48, 158), (-48, 158)]), M_(SILB3), False)
    p = e.f(f([(-120, 4), (120, 4), (128, 30), (128, 92), (104, 114), (-104, 114), (-128, 92), (-128, 30)]), M_(FOLIE), False); e.in_(p, f([(50, 0), (130, 0), (130, 120), (50, 120)]), M_(FOLIE2), False); [e.s(f([(a, 8), (b, 110)]), 5 * s, M_(FOLIE2), False, False) for a, b in ((-50, -50), (-110, -80), (-80, -110), (-40, 20), (20, -30))]; e.s(f([(-122, 8), (122, 8)]), 9 * s, M_(FOLIE2), False, False)
    p = e.f(f([(-94, 2), (-112, -36), (-104, -88), (-62, -126), (62, -126), (104, -88), (112, -36), (94, 2)]), M_(SILBER), False); e.in_(p, f([(46, -140), (60, 10), (140, 10), (140, -140)]), M_(SILB2), False); e.s(f([(-106, -44), (106, -44)]), 4 * s, M_(SILB3), False, False)
    e.f(f([(-34, -140), (34, -140), (30, -124), (-30, -124)]), M_(SILB3), False); e.f(f([(-24, -36), (24, -36), (24, 2), (-24, 2)]), M_(SILB3), False)
    for v in (-1, 1): e.f(f([(v * 26, -94), (v * 78, -88), (v * 48, -52)]), SCHWARZ, False); e.f(f([(v * 34, -88), (v * 68, -84), (v * 48, -60)]), (255, 214, 110) if licht_ else (30, 40, 50), False)
def apollo(e, x, y, s=1.0, d=0.0, lm=True, loch=False, k=1.0, licht_=True):
    """Ganzes Raumschiff: links die Landefähre, Mitte die Kapsel, rechts der Antriebsteil"""
    f = form(x, y, s, False, d); M_ = lambda c: mal(c, k)
    e.f(f([(326, -30), (350, -26), (432, -84), (432, 84), (350, 26), (326, 30)]), M_((150, 92, 62)), False); e.f(f([(352, 6), (432, 40), (432, 84), (350, 26)]), M_((70, 42, 36)), False)
    p = e.f(f([(40, -98), (330, -98), (330, 98), (40, 98)]), M_(SILBER), False); e.in_(p, f([(0, 30), (400, 30), (400, 120), (0, 120)]), M_(SILB2), False); e.in_(p, f([(0, 70), (400, 70), (400, 120), (0, 120)]), M_(SILB3), False); [e.s(f([(a, -96), (a, 96)]), 5 * s, M_(SILB3), False, False) for a in (66, 300)]
    for a in (88, 112): e.s(f([(a, -94), (a, 94)]), 10 * s, M_(ORA), False, False)
    if not loch: ft(e, f, 212, -24, "USA", 70, M_((40, 50, 66)))
    p = e.f(f([(40, -98), (40, 98), (-88, 34), (-88, -34)]), M_((232, 232, 226)), False); e.in_(p, f([(60, 20), (60, 120), (-100, 60), (-100, 8)]), M_(SILB2), False); e.f(f([(-40, -32), (-8, -42), (-8, -10), (-40, -8)]), SCHWARZ, False); e.f(f([(-34, -26), (-14, -34), (-14, -15), (-34, -14)]), (255, 214, 110) if licht_ else (30, 40, 50), False)
    if loch: e.f(f([(130, -98), (280, -98), (262, -60), (290, -30), (256, 6), (270, 50), (214, 34), (176, 62), (168, 16), (128, 2), (152, -40)]), (14, 10, 14), False); e.f(f(kreis(208, -38, 32)), M_(FOLIE2)); e.f(f(kreis(202, -44, 20)), (255, 130, 60)); [e.s(f([(a, b), (c, g)]), 6 * s, M_(SILB2), False, False) for a, b, c, g in ((150, -40, 190, -70), (256, 0, 228, -20), (176, 56, 190, 10))]
    e.f(f([(-88, -24), (-108, -24), (-108, 24), (-88, 24)]), M_(SILB3), False)
    if lm: q = f([(-240, 0)])[0]; faehre(e, form(q[0], q[1], s, False, d + math.pi / 2), k, licht_)
def gas(L, x, y, n=18, seed=1, rx=260, ry=-420, t=1.05, c=(196, 226, 232)):
    """Ausströmendes Gas: endlose Wölkchen"""
    r = np.random.default_rng(seed)
    for i in range(n):
        ph, a, g = i / n, r.uniform(-.45, .45), r.uniform(.7, 1.3); e = E(t, mitte=(x, y), unschaerfe=7)
        def w(q, ph=ph, a=a, g=g): u = (q * .55 + ph) % 1; return (rx * u * g + 150 * a * u, ry * u + 260 * a * u, .35 + 2.4 * u, a * 3 * u, .62 * (1 - u) * min(1, u * 9))
        e.weg = w; [e.f(kreis(x + b, y + d, z), c) for b, d, z in ((0, 0, 34), (26, 12, 24), (-24, 10, 26), (4, -20, 24))]; L.append(e)
def funk(L, x, y, r0, v=1, n=3, c=SENF, von=-.6, bis=.6, t0=0):
    for i in range(n): e = P_(L, 1.05, (x, y), lambda t, i=i: (0, 0, .4 + ((t * .8 + i / n) % 1) * 1.6, 0, max(0, 1 - ((t * .8 + i / n) % 1)))); e.s([(x + v * r0 * math.cos(a), y + r0 * math.sin(a)) for a in np.linspace(von, bis, 12)], 15, c, True, False)


# ── Menschen ──
def headset(e, f, v=1, c=(60, 66, 76)):
    s = f.s; e.s(f([(-134, -10), (-140, -120), (-84, -208), (0, -232), (84, -208), (140, -120), (134, -10)]), 20 * s, c, True, False)
    for w in (-1, 1): e.f(f(kreis(w * 134, 6, 30, 46)), SCHWARZ); e.f(f(kreis(w * 134, 6, 23, 38)), ORA)
    e.s(f([(v * 134, 40), (v * 122, 120), (v * 66, 152)]), 10 * s, SCHWARZ, True, False); e.f(f(kreis(v * 62, 153, 19, 13)), SCHWARZ)
def haare(e, f, art, seite=1):
    s = f.s; c = {"jack": (120, 74, 42), "jim": (150, 112, 70), "fred": (46, 34, 34), "ken": (178, 138, 84), "grau": (150, 146, 140)}.get(art, (60, 42, 34))
    if art == "jim": q = [(-116, -46), (-132, -116), (-90, -180), (0, -200), (90, -180), (132, -116), (116, -46), (106, -98), (66, -146), (0, -134), (-66, -146), (-106, -98)]
    elif art == "ken": q = [(-116, -40), (-130, -116), (-86, -176), (0, -192), (86, -176), (130, -116), (116, -40), (108, -100), (78, -152), (0, -158), (-78, -152), (-108, -100)]
    elif art == "fred": q = [(-118, -30), (-138, -120), (-90, -200), (0, -216), (90, -200), (138, -120), (118, -30), (106, -96), (60, -120), (0, -112), (-60, -120), (-106, -96)]
    else: q = [(-118, -20), (-146, -110), (-104, -198), (-10, -226), (96, -204), (148, -120), (118, -24), (106, -92), (40, -106), (-40, -152), (-92, -104)]
    p = e.f(f(q), c); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), mal(c, .58), False); e.rillen(p, 1.1, 22 * s, 6 * s, mal(c, 1.5), 0, .5, 5)
def overall(e, f, name=None, farbe=ANZ, seite=1, lang=1400):
    s = f.s; p = e.f(f([(-70, 176), (-170, 224), (-300, 290), (-366, 460), (-392, lang), (392, lang), (366, 460), (300, 290), (170, 224), (70, 176)]), farbe)
    e.in_(p, f([(seite * 110, 100), (seite * 140, 420), (seite * 100, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .66)); e.in_(p, f([(seite * 262, 100), (seite * 262, 480), (seite * 236, lang), (seite * 600, lang), (seite * 600, 100)]), mal(farbe, .34)); e.rillen(p, .2, 34 * s, 7 * s, mal(farbe, .6), 1 if seite > 0 else 0, .45)
    e.s(f([(0, 300), (0, 1000)]), 9 * s, mal(farbe, .45), False, False); q = e.f(f([(-94, 180), (0, 236), (94, 180), (104, 240), (0, 310), (-104, 240)]), mal(farbe, .84)); e.s(f([(-104, 240), (0, 310), (104, 240)]), 7 * s, mal(farbe, .45))
    e.f(f(kreis(182, 332, 46)), (30, 50, 82)); e.f(f(kreis(182, 332, 36)), SENF); stern(e, *f([(182, 332)])[0], 30 * s, WEISS)
    if name: e.f(f([(-282, 302), (-96, 302), (-96, 362), (-282, 362)]), (30, 50, 82), False); ft(e, f, -189, 329, name, 42, WEISS)
def astro(e, f, wer="jack", augen="offen", mund="ernst", blickx=0, seite=1, mic=1, name=True, koerper=True):
    C = dict(HA, h={"jim": (240, 198, 164), "fred": (226, 178, 146), "ken": (244, 204, 176)}.get(wer, HA["h"]))
    if koerper: hals(e, f, C); overall(e, f, {"jack": "SWIGERT", "jim": "LOVELL", "fred": "HAISE", "ken": "MATTINGLY"}[wer] if name else None, seite=seite)
    kopf(e, f, C, seite, augen, mund, blickx, {"jim": 1.03, "fred": .95, "ken": .97}.get(wer, 1.0)); haare(e, f, wer, seite)
    if mic: headset(e, f, mic)
def lotse(e, f, art="grau", augen="offen", mund="ernst", blickx=0, seite=1, brille=True, kraw=ORA, weste=False):
    """Mann im Kontrollraum: weißes Hemd, schmale Krawatte, Brille"""
    hals(e, f, HR); overall(e, f, None, (236, 232, 220), seite); s = f.s; e.f(f(kreis(182, 332, 54)), (236, 232, 220))
    e.f(f([(-26, 262), (26, 262), (18, 320), (46, 760), (0, 830), (-46, 760), (-18, 320)]), kraw, False); e.f(f([(120, 440), (230, 440), (230, 560), (120, 560)]), mal((236, 232, 220), .8), False); [e.s(f([(x, 420), (x, 480)]), 9 * s, c, False, False) for x, c in ((146, ROT_), (172, (40, 60, 110)))]
    kopf(e, f, HR, seite, augen, mund, blickx); haare(e, f, art, seite)
    if brille:
        for v in (-1, 1): e.s(f([(v * 14, -46), (v * 92, -46), (v * 92, 16), (v * 22, 18), (v * 14, -46)]), 9 * s, SCHWARZ, False, False)
        e.s(f([(-16, -32), (16, -32)]), 9 * s, SCHWARZ, False, False)
    headset(e, f, -1)
def maennlein(e, f, wer="jack", pose="steht", farbe=ANZ):
    """Kleine ganze Figur, Hüfte bei (0, 0), rund 440 hoch"""
    s = f.s; H_ = HA["h"]; c = {"jack": (120, 74, 42), "jim": (170, 126, 78), "fred": (46, 34, 34)}.get(wer, (60, 42, 34))
    B = {"steht": ((-34, 180), (34, 180)), "schwebt": ((-76, 150), (20, 190)), "sitzt": ((-60, 110), (60, 110)), "rennt": ((-110, 150), (80, 150))}[pose]; A = {"steht": ((-112, 10), (112, 10)), "schwebt": ((-150, -170), (150, -80)), "sitzt": ((-90, 10), (90, 10)), "rennt": ((-130, -40), (130, -90))}[pose]
    for v, b in zip((-1, 1), B): e.s(f([(v * 32, -10), b]), 64 * s, SCHWARZ, False, False); e.s(f([(v * 32, -10), b]), 52 * s, mal(farbe, .84 if v < 0 else .6), False, False); e.f(f(kreis(b[0], b[1] + 8, 38, 24)), (52, 58, 68))
    for v, a in zip((-1, 1), A): m = (v * 96, (a[1] - 100) / 2 - 10); e.s(f([(v * 56, -130), m, a]), 50 * s, SCHWARZ, True, False); e.s(f([(v * 56, -130), m, a]), 40 * s, mal(farbe, .95 if v < 0 else .7), True, False); e.f(f(kreis(a[0], a[1], 24)), H_)
    p = e.f(f([(-44, -170), (-78, -140), (-70, 20), (70, 20), (78, -140), (44, -170)]), farbe); e.in_(p, f([(26, -200), (26, 40), (100, 40), (100, -200)]), mal(farbe, .66), False); e.f(f(kreis(30, -110, 14)), SENF); e.s(f([(0, -150), (0, 14)]), 5 * s, mal(farbe, .5), False, False)
    e.f(f(kreis(0, -226, 60, 66)), H_); e.in_(f(kreis(0, -226, 60, 66)), f([(28, -300), (22, -226), (34, -150), (90, -150), (90, -300)]), HA["s"]); [(e.f(f(kreis(v * 22, -226, 11, 13)), WEISS), e.f(f(kreis(v * 22 + 2, -226, 6)), SCHWARZ)) for v in (-1, 1)]; e.s(f([(-16, -192), (0, -188), (16, -192)]), 7 * s, HA["l"])
    e.f(f([(-62, -226), (-64, -272), (-30, -304), (20, -308), (62, -274), (62, -226), (48, -256), (0, -266), (-46, -254)]), c)


# ── Räume und Geräte ──
def tafel_(e, x0, y0, x1, y1, seed=1, c=(92, 104, 108), rot_=0):
    """Schalttafel mit Kippschaltern, Knöpfen und Lämpchen"""
    r = np.random.default_rng(seed); kasten(e, x0, y0, x1, y1, mal(c, .4)); kasten(e, x0 + 8, y0 + 8, x1 - 8, y1 - 8, c)
    for yy in np.arange(y0 + 44, y1 - 24, 74):
        for xx in np.arange(x0 + 44, x1 - 24, 72):
            k = r.integers(0, 4)
            if k == 0: e.f(kreis(xx, yy, 24), mal(c, .5)); e.f(kreis(xx, yy, 18), CREME); e.s([(xx, yy), (xx + 13 * math.cos(yy + xx), yy - 12)], 5, ROT_, False, False)
            elif k == 1: kasten(e, xx - 20, yy - 20, xx + 20, yy + 20, ROT_ if r.random() < rot_ else (AVO if r.random() < .5 else SENF)); kasten(e, xx - 12, yy - 14, xx + 12, yy - 6, mal(WEISS, .9))
            else: e.f(kreis(xx, yy, 17), mal(c, .5)); e.s([(xx, yy), (xx, yy + (-26 if r.random() < .6 else 26))], 13, WEISS, False, False)
def kabine(L, s=1, k=1.0, fenster=True, rot_=0, k2=1.0):
    L += neu(mal((96, 116, 118), k), mal((36, 46, 56), k), s, 1.0, k=.3 * k2); e = P_(L, .4); tafel_(e, -40, -40, 1120, 190, s, mal((92, 104, 108), k), rot_); tafel_(e, -40, 190, 150, 1300, s + 3, mal((80, 94, 100), k), rot_); tafel_(e, 930, 190, 1120, 1300, s + 5, mal((80, 94, 100), k), rot_)
    return e
def fenster(e, x, y, r, rund=True): e.f(kreis(x, y, r * 1.24, n=40), SILB3); e.f(kreis(x, y, r * 1.16, n=40), SILB2); [e.f(kreis(x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a), r * .045), SILB3) for a in np.arange(0, 6.28, .628)]; return e.f(kreis(x, y, r, n=40), ALL_)
def tv(e, x, y, b, h, schirm=(40, 60, 64), holz_=(140, 78, 44)):
    """Röhrenfernseher mit Holzgehäuse; gibt den Schirm zurück"""
    [e.s([(x + v * b * .7, y + h), (x + v * b * .95, y + h + b * .5)], 24, mal(holz_, .5), False, False) for v in (-1, 1)]; [e.s([(x, y - h), (x + v * b * .55, y - h - b * .6)], 10, SILB2, False, False) for v in (-1, 1)]
    e.f([(x - b * 1.05, y - h), (x + b * 1.05, y - h), (x + b * 1.05, y + h), (x - b * 1.05, y + h)], TINTE, False); e.f([(x - b, y - h * .94), (x + b, y - h * .94), (x + b, y + h * .94), (x - b, y + h * .94)], holz_, False); [e.f(kreis(x + b * .8, y + h * q, b * .09), CREME) for q in (-.5, -.1)]; [e.s([(x + b * .7, y + h * q), (x + b * .9, y + h * q)], 7, mal(holz_, .5), False, False) for q in (.3, .42, .54, .66)]
    return e.f([(x - b * .9, y - h * .7), (x - b * .15, y - h * .82), (x + b * .55, y - h * .7), (x + b * .6, y), (x + b * .55, y + h * .7), (x - b * .15, y + h * .82), (x - b * .9, y + h * .7), (x - b * .95, y)], schirm)
def blase(e, x0, y0, x1, y1, zx, zy, c=CREME): sprech(e, x0 - 9, y0 - 9, x1 + 9, y1 + 9, zx, zy + 14, TINTE); sprech(e, x0, y0, x1, y1, zx, zy, c)
def plakette(L, t, y=180, g=92, b=300, t0=.1, h=66, d=-.02): schild(P_(L, 1.12, (540, y), auf_(t0)), form(540, y, 1.0, False, d), t, b, h, g)
def haken(e, x, y, r, c=GRUEN): e.s([(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)], r * .42, SCHWARZ, False, False); e.s([(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)], r * .3, c, False, False)
def tank(e, f, offen=False, c=SILBER):
    p = e.f(f(kreis(0, 0, 250, n=40)), SCHWARZ); p = e.f(f(kreis(0, 0, 238, n=40)), c); e.in_(p, f(kreis(90, 60, 230, n=40)), mal(c, .66)); e.f(f([(-40, -300), (40, -300), (40, -226), (-40, -226)]), SILB3, False); e.f(f([(-64, -318), (64, -318), (64, -290), (-64, -290)]), SILB2, False)
    if offen: e.f(f(kreis(0, 10, 190, n=40)), SILB3); e.f(f(kreis(0, 10, 176, n=40)), (58, 128, 168))
    return p
def messer(e, x, y, r, t="", winkel=0, zeiger=True):
    e.f(kreis(x, y, r * 1.1, n=40), SCHWARZ); e.f(kreis(x, y, r, n=40), CREME); [e.s([(x + r * .74 * math.cos(a), y + r * .74 * math.sin(a)), (x + r * .9 * math.cos(a), y + r * .9 * math.sin(a))], r * .035, TINTE, False, False) for a in np.linspace(math.pi * .8, math.pi * 2.2, 11)]; e.s([(x + r * .82 * math.cos(a), y + r * .82 * math.sin(a)) for a in np.linspace(math.pi * .8, math.pi * 1.1, 9)], r * .1, ROT_, True, False)
    if t: e.text((x, y + r * .5), t, FB(int(r * .26)), TINTE)
def nadel_(L, x, y, r, weg): e = P_(L, 1.0, (x, y), weg); e.s([(x, y + r * .15), (x, y - r * .78)], r * .07, ROT_, False, False); e.f(kreis(x, y, r * .1), TINTE)
def zack(e, x, y, r1, r2, n, c, seed=1): g = np.random.default_rng(seed); e.f([(x + (r1 if i % 2 else r2) * g.uniform(.8, 1.15) * math.cos(i * math.pi / n), y + (r1 if i % 2 else r2) * g.uniform(.8, 1.15) * math.sin(i * math.pi / n)) for i in range(2 * n)], c, False)
def explosion(L, x, y, r, t0=0):
    for k, c, s in ((1.0, ROT_, 1), (.76, ORA, 2), (.52, SENF, 3), (.3, WEISS, 4)): e = P_(L, 1.05, (x, y), lambda t, s=s: (0, 0, .15 + .85 * weich((t - t0) / .22) + .10 * max(0, t - t0) + .03 * math.sin(t * 30 + s), .05 * math.sin(t * 9 + s), 1 if t >= t0 else 0)); zack(e, x, y, r * k * .55, r * k, 13, c, s)
def truemmer(L, x, y, n=14, seed=3, t0=0):
    r = np.random.default_rng(seed)
    for i in range(n): a, v, b = r.uniform(0, 6.28), r.uniform(200, 560), r.uniform(12, 34); e = P_(L, 1.15, (x, y), lambda t, a=a, v=v: (v * max(0, t - t0) * math.cos(a), v * max(0, t - t0) * math.sin(a), 1, a * 2 * t, 1 if t >= t0 else 0)); e.f([(x - b, y - b * .5), (x + b * .6, y - b), (x + b, y + b * .6), (x - b * .4, y + b * .8)], (SILBER, SILB2, FOLIE)[i % 3], False)


# ── Einstellungen ──
SCHW = lambda a=14, d=.02, w=1.3: (lambda t: (a * .7 * math.sin(t * w), a * math.sin(t * w * 1.3 + .6), 1, d * math.sin(t * w), 1))
def s01():      # Astronaut im Helm, Alarmlicht, die Erde spiegelt sich
    L = rotl(1, 1.5, y=520, r=900, k=.9); strahlen(L, 540, 560, (214, 70, 40), .25); e = P_(L, 1.0, (540, 640), SCHW(8, .012)); f = form(540, 560, 1.5); overall(e, f, "SWIGERT"); e.f(f([(-190, 190), (190, 190), (214, 262), (-214, 262)]), SILB2, False); [e.f(f(kreis(x, 226, 11)), SILB3) for x in (-150, -75, 0, 75, 150)]
    e.f(f(kreis(0, -6, 262, 258, 40)), SCHWARZ); e.f(f(kreis(0, -6, 250, 246, 40)), ANZ); e.f(f(kreis(0, 4, 208, 212, 40)), (20, 34, 48)); astro(e, form(540, 572, 1.22), "jack", "gross", "auf", 0, koerper=False, mic=1)
    g = P_(L, 1.02, (540, 640), SCHW(8, .012)); g.s(f([(-176, -60), (-150, -130), (-92, -184)]), 20, (235, 250, 255, 190)); g.s(f([(-186, 10), (-184, -22)]), 18, (235, 250, 255, 190)); schein_(L, 120, 180, 460, 1.0, 1.1, (255, 70, 40)); return L
def s02():      # der Satz, gestempelt
    L = senf(2, 1.1); strahlen(L, 540, 560, (246, 206, 120), .1); e = P_(L, 1.0, (540, 560), wipp(.01)); blase(e, 130, 330, 950, 810, 330, 960); e.text((540, 480), "Houston, wir haben", FB(92), TINTE); e.text((540, 620), "ein Problem!", FB(120), TINTE)
    s_ = P_(L, 1.1, (540, 640), lambda t: (0, 0, 1 + 1.4 * (1 - weich((t - .75) / .18)), 0, 1 if t > .75 else 0)); f = form(600, 750, 1.0, False, -.16); s_.f(f([(-300, -92), (300, -92), (300, 92), (-300, 92)]), ROT_, False); s_.s(f([(-280, -74), (280, -74), (280, 74), (-280, 74), (-280, -74)]), 9, WEISS, False, False); ft(s_, f, 0, -4, "FALSCH", 136, WEISS); return L
def s03():      # Kino
    L = neu((52, 22, 30), (16, 8, 14), 3, 1.0, k=.2); e = P_(L, .5); kasten(e, 110, 200, 970, 760, TINTE); kasten(e, 130, 220, 950, 740, (26, 56, 74)); r = np.random.default_rng(3); [e.f(kreis(r.uniform(140, 940), r.uniform(230, 730), 3.5, n=8), WEISS) for _ in range(40)]; mond(e, 300, 400, 96)
    a = P_(L, .55, (540, 480), lambda t: (-22 * t + 30, 6 * t, 1, .01 * t, 1)); apollo(a, 610, 440, .62, -.15); e2 = P_(L, .6); kasten(e2, 130, 650, 950, 740, (10, 14, 22)); e2.text((540, 694), "„Houston, wir haben ein Problem“", FK(54), SENF)
    for v in (-1, 1): q = e2.f([(540 + v * 430, 120), (540 + v * 640, 120), (540 + v * 640, 1100), (540 + v * 450, 1100), (540 + v * 480, 600)], (168, 36, 36)); e2.rillen(q, 1.57, 44, 14, (84, 14, 22), 0, 1, 2)
    kasten(e2, -60, 60, 1140, 176, (168, 36, 36)); l = E(.7, True); l.strahl([(520, 2000), (560, 2000), (950, 740), (130, 740)], (180, 220, 230), .25); L.append(l)
    for r_, y in ((0, 900), (1, 1060)):
        b = P_(L, .9 + r_ * .15, (540, 1000), lambda t, r_=r_: (0, 5 * math.sin(t * 2 + r_), 1, 0, 1)); [(b.f(kreis(x, y, 52, 60), (30, 18, 26)), b.f([(x - 96, y + 300), (x - 90, y + 80), (x - 40, y + 50), (x + 40, y + 50), (x + 90, y + 80), (x + 96, y + 300)], (30, 18, 26))) for x in np.arange(100 + r_ * 90, 1060, 190)]
    return L
def s04():      # Jack Swigert, Titel
    L = tuer_(4, 1.15, k=.6); strahlen(L, 540, 600, (110, 190, 180), .1); e = P_(L, 1.0, (540, 800), wipp(.01, 1.6)); astro(e, form(540, 640, 1.35), "jack", "offen", "froh", 6); return L
def s05():      # Kalenderblatt
    L = oran(5, 1.1); strahlen(L, 540, 600, (246, 160, 84), .08); e = P_(L, 1.0, (540, 260), wipp(.02, 2.4)); f = form(540, 620, 1.0); blatt(e, f, 320, 380); e.f(f([(-320, -380), (320, -380), (320, -210), (-320, -210)]), ROT_, False); ft(e, f, 0, -300, "April 1970", 104, WEISS); ft(e, f, 0, 40, "13", 400, TINTE); ft(e, f, 0, 300, "Montagabend", 76, ROT_); [e.f(f(kreis(x, -380, 22)), TINTE) for x in (-180, 180)]
    m = P_(L, 1.1, (860, 260), auf_(.5)); m.f(kreis(880, 250, 70, n=30), (250, 232, 176)); m.f(kreis(910, 234, 58, n=30), mal((236, 128, 62), 1.0)); return L
def s06():      # beiläufig ins Mikrofon
    L = []; kabine(L, 6, 1.1); e = P_(L, 1.0, (540, 800), wipp(.012, 2)); astro(e, form(540, 560, 1.5), "jack", "eng", "ernst", 10, mic=1); return L
def s07():      # Funkspruch zur Erde
    L = raum(7, 1.4); sterne(L, 50, 7); e = P_(L, .8); erde(e, 190, 560, 210); a = P_(L, 1.0, (760, 380), SCHW(12)); apollo(a, 740, 340, .62, -.12)
    for i in range(4): w = P_(L, 1.05, (540, 440), lambda t, i=i: (170 - ((t * .7 + i / 4) % 1) * 300, -40 + ((t * .7 + i / 4) % 1) * 90, .7 + .5 * ((t * .7 + i / 4) % 1), 0, math.sin(math.pi * ((t * .7 + i / 4) % 1)))); w.s([(470 - 60 * math.cos(q) + 40, 450 + 110 * math.sin(q)) for q in np.linspace(-.8, .8, 9)], 15, SENF, True, False)
    return L
def s08():      # vorn ahnungslos, hinten ein Loch
    L = raum(8, 1.4); sterne(L, 46, 8); e = P_(L, 1.0, (540, 560), SCHW(10, .012)); apollo(e, 380, 640, 1.9, -.06, lm=False, loch=True)
    b = P_(L, 1.05, (540, 560), SCHW(10, .012)); b.f(kreis(300, 380, 176, n=40), TINTE); b.f(kreis(300, 380, 164, n=40), TUERK); astro(b, form(300, 384, .78), "jack", "offen", "froh", 0, koerper=False); b.f([(300, 540), (350, 536), (350, 620)], TINTE, False); gas(L, 770, 540, 12, 8, 160, -420); w = P_(L, 1.1, (850, 250), auf_(.9)); w.f([(850, 150), (960, 340), (740, 340)], TINTE, False); w.f([(850, 176), (936, 326), (764, 326)], SENF, False); w.text((850, 276), "!", FB(130), TINTE); return L
def s09():      # unterwegs zum Mond
    L = raum(9, 1.5); sterne(L, 60, 9); e = P_(L, .7); erde(e, 170, 980, 260); mond(e, 880, 300, 150); q = kurve([(300, 760), (480, 560), (760, 380)], False); d = P_(L, .8); [d.s([q[i], q[i + 1]], 13, SENF, False, False) for i in range(0, len(q) - 1, 2)]
    a = P_(L, 1.0, (520, 560), lambda t: (34 * t - 50, -26 * t + 40, 1, 0, 1)); apollo(a, 530, 560, .62, math.pi - .62); return L
def flagge(e, x, y, s=1.0, offen=False, k=1.0):
    e.s([(x, y), (x, y - 330 * s)], 13 * s, WEISS if not offen else SILB2, False, False)
    if offen: P = [(x, y - 330 * s), (x + 210 * s, y - 330 * s), (x + 210 * s, y - 200 * s), (x, y - 200 * s), (x, y - 330 * s)]; [[e.s([np.array(a) + (np.array(b) - a) * u, np.array(a) + (np.array(b) - a) * (u + .1)], 9 * s, SENF, False, False) for u in np.arange(0, .95, .2)] for a, b in zip(P, P[1:])]; return
    kasten(e, x, y - 330 * s, x + 210 * s, y - 200 * s, WEISS); [kasten(e, x, y - (330 - i * 18.6) * s, x + 210 * s, y - (330 - i * 18.6 - 9.3) * s, ROT_) for i in range(7)]; kasten(e, x, y - 330 * s, x + 90 * s, y - 264 * s, (36, 58, 110)); [e.f(kreis(x + a * s, y - b * s, 4 * s, n=6), WEISS) for a in (16, 38, 60, 80) for b in (314, 297, 280)]
def s10():      # zwei Flaggen stehen, die dritte fehlt
    L = raum(10, 1.4); sterne(L, 40, 10, 700); e = P_(L, .3); erde(e, 860, 260, 90); m = P_(L, .8); m.f([(-80, 900), (200, 840), (540, 820), (900, 850), (1160, 910), (1160, 2000), (-80, 2000)], (178, 172, 160)); [(m.f(kreis(x, y, r, r * .3), (118, 112, 108)), m.f(kreis(x + 5, y + r * .07, r * .84, r * .2), (150, 144, 136))) for x, y, r in ((160, 1000, 100), (820, 1060, 130), (480, 1120, 90), (980, 920, 60), (420, 920, 44))]
    for i, x in enumerate((110, 430, 750)): g = P_(L, 1.0, (x, 880), auf_(.1 + .25 * i)); flagge(g, x, 890, 1.15, i == 2); g.text((x + 120, 440), f"{i + 1}." if i < 2 else "3. ?", FB(100), SENF if i == 2 else WEISS)
    return L
def s11():      # die drei
    L = oran(11, 1.05); strahlen(L, 540, 560, (246, 156, 80), .06)
    for i, (w, x, y, n, p) in enumerate((("jim", 240, 560, "Jim Lovell", "An Bord sind"), ("fred", 840, 560, "Fred Haise", "Fred Haise"), ("jack", 540, 640, "Jack Swigert", "und eben Swigert"))):
        t0 = (0, seit("An Bord sind", "Fred Haise") - .2, seit("An Bord sind", "eben Swigert") - .1)[i]; e = P_(L, .9 + .1 * (i == 2), (x, 900), lambda t, t0=t0: (0, 240 * (1 - weich((t - t0) / .3)), 1, 0, weich((t - t0) / .15) if t0 else 1)); astro(e, form(x, y, .98), w, "offen", "froh" if w != "fred" else "ernst", name=False); schild(e, form(x, y - 330 if w != "jack" else y - 330), n, 168 if w != "jack" else 190, 44, 58)
    return L
def s12():      # Mannschaftsliste, ein Name getauscht
    L = crem(12, 1.0); e = P_(L, 1.0, (540, 560), wipp(.008)); f = form(540, 590, 1.0, False, -.03); blatt(e, f, 360, 400); ft(e, f, 0, -310, "Apollo 13", 100, ROT_); [ft(e, f, 0, y, t, 92) for y, t in ((-170, "Lovell"), (-40, "Haise"), (90, "Mattingly"))]
    k = P_(L, 1.02, (540, 680), lambda t: (0, 0, 1, 0, 1 if t > .35 else 0)); k.s(f([(-210, 110), (210, 74)]), 20, ROT_, False, False); n = P_(L, 1.03, (540, 820), auf_(.8)); ft(n, f, 0, 236, "Swigert", 120, (30, 90, 110), fo=FK); return L
def s13():      # Ken Mattingly
    L = avo(13, 1.15); e = P_(L, 1.0, (540, 800), wipp(.01)); astro(e, form(540, 520, 1.35), "ken", "offen", "ernst", -6, mic=0, name=False); plakette(L, "Ken Mattingly", 1010, 92, 330); return L
def punkte(e, f, seed=1, n=26):
    r = np.random.default_rng(seed); [e.f(f(kreis(x, y, r.uniform(6, 11))), (206, 62, 58)) for x, y in zip(r.uniform(-86, 86, n), r.uniform(-120, 160, n)) if abs(y + 14) > 30 or abs(x) < 14]
def s14():      # Röteln
    L = avo(14, 1.1); e = P_(L, .95, (290, 800), wipp(.015, 2)); f = form(290, 600, 1.12); hals(e, f, HA); gewand(e, f, TUERK); kopf(e, f, dict(HA, h=(246, 200, 176)), 1, "eng", "schmerz"); haare(e, f, "x"); punkte(e, f, 3)
    a = P_(L, 1.0, (790, 800), lambda t: (30 * weich(t / .6), 0, 1, .03 * weich(t / .5), 1)); astro(a, form(790, 560, 1.12), "ken", "gross", "ernst", -12, mic=0, name=False, seite=1)
    r = np.random.default_rng(6)
    for i in range(7): v = P_(L, 1.1, (430, 600), lambda t, i=i: (((t * .45 + i / 7) % 1) * 260, 46 * math.sin(i * 2 + t), .7 + .2 * math.sin(t * 5 + i), t, math.sin(math.pi * ((t * .45 + i / 7) % 1)))); y = 420 + i * 62; zack(v, 430, y, 18, 34, 7, ROT_, i); v.f(kreis(430, y, 15), ORA)
    return L
def s15():      # eingeschlafen vor dem Fernseher
    L = avo(15, .95); w = P_(L, .3); [w.f(kreis(x, y, 46, n=16), (176, 164, 84)) for x in range(40, 1100, 190) for y in range(100, 900, 190)]; [w.f(kreis(x, y, 24, n=16), ORA) for x in range(40, 1100, 190) for y in range(100, 900, 190)]; boden(L, 960, (112, 70, 48))
    e = P_(L, .9, (290, 800)); tv(e, 250, 740, 210, 180, (150, 200, 200)); mond(e, 205, 740, 70); s_ = P_(L, 1.0, (760, 800), lambda t: (0, 7 * math.sin(t * 1.9), 1, 0, 1)); s_.f([(530, 1080), (520, 560), (600, 420), (900, 420), (1000, 560), (1000, 1080)], (196, 84, 44)); s_.f([(600, 1080), (600, 600), (900, 600), (900, 1080)], (150, 54, 32)); f = form(750, 620, .9, False, .2); gewand(s_, form(750, 640, .74), TUERK); kopf(s_, f, HR, 1, "zu", "auf"); haare(s_, f, "x"); [s_.f([(x - 46, 860), (x + 46, 850), (x + 52, 1080), (x - 52, 1080)], (214, 100, 54)) for x in (552, 966)]
    for i in range(3): z = P_(L, 1.1, (880, 330), lambda t, i=i: (20 * math.sin(t * 2 + i), -((t * .5 + i / 3) % 1) * 190, .6 + .7 * ((t * .5 + i / 3) % 1), 0, math.sin(math.pi * ((t * .5 + i / 3) % 1)))); z.text((900, 380), "Z", FB(130), WEISS)
    return L
def s16():      # Mondflug als Punkt auf der Alltagsliste
    L = crem(16, 1.05); e = P_(L, 1.0, (540, 600), wipp(.008)); f = form(540, 610, 1.0, False, .02); blatt(e, f, 370, 400); ft(e, f, 0, -300, "Diese Woche", 100, ROT_)
    for i, t in enumerate(("Einkaufen", "Rasen mähen", "Mondflug")): y = -140 + i * 170; ft(e, f, 60, y, t, 92); e.s(f([(-320, y - 38), (-244, y - 38), (-244, y + 38), (-320, y + 38), (-320, y - 38)]), 9, TINTE, False, False); q = f([(-280, y)])[0]; h = P_(L, 1.04, tuple(q), auf_(.25 + .35 * i, .2)); haken(h, q[0], q[1] - 8, 48, (70, 140, 70))
    return L
def s17():      # Fernsehsendung aus dem Raumschiff
    L = []; kabine(L, 17, 1.15); b = P_(L, .9, (400, 600), SCHW(18, .05, 1.1)); maennlein(b, form(380, 560, 1.25, False, -.12), "jim", "schwebt"); c = P_(L, .8, (700, 400), SCHW(14, .06, 1.5)); maennlein(c, form(700, 470, .95, False, .25), "fred", "schwebt")
    k = P_(L, 1.1, (790, 900), SCHW(8, .02, 1.7)); k.f([(620, 800), (900, 800), (900, 1000), (620, 1000)], TINTE, False); k.f([(632, 812), (888, 812), (888, 988), (632, 988)], SILB3, False); k.f([(560, 850), (632, 870), (632, 940), (560, 960)], TINTE, False); k.f(kreis(560, 905, 22, 54), (90, 160, 180)); k.f(kreis(850, 842, 17), ROT_); k.text((765, 916), "TV", FB(88), CREME); griff(k, 850, 960, -1, HA, ANZ, .8)
    l = P_(L, 1.12, (850, 842), lambda t: (0, 0, 1, 0, 1 if (t * 1.6) % 1 < .5 else 0)); l.f(kreis(850, 842, 22), (255, 110, 80)); return L
def s18():      # drei Sender, keiner zeigt es
    L = tuer_(18, .95); boden(L, 1010, (110, 70, 50)); rg = P_(L, .8); kasten(rg, -80, 664, 1160, 700, (110, 70, 50)); kasten(rg, -80, 700, 1160, 712, (50, 32, 30))
    for i, (x, y, c) in enumerate(((290, 420, ORA), (790, 420, SENF), (540, 830, (190, 90, 110)))):
        e = P_(L, .9 + .05 * i, (x, y)); p = tv(e, x, y, 200, 150, c)
        if i == 0: e.f(kreis(x - 40, y - 24, 34), HR["h"]); e.f([(x - 90, y + 100), (x - 76, y + 30), (x - 4, y + 30), (x + 10, y + 100)], (40, 60, 110)); e.s([(x - 6, y + 40), (x + 50, y - 40)], 20, HR["h"], False, False); e.s([(x + 50, y - 40), (x + 66, y - 96)], 15, (120, 74, 44), False, False)      # Baseball
        if i == 1: [e.f(kreis(x - 40 + a * 42, y - 30, 26), HR["h"]) for a in (-1, 1)]; [e.f([(x - 40 + a * 42 - 34, y + 90), (x - 40 + a * 42, y - 4), (x - 40 + a * 42 + 34, y + 90)], (60, 90, 120) if a < 0 else ROT_, False) for a in (-1, 1)]; [e.f(kreis(x - 40 + a * 90, y - 60, 12), WEISS) for a in (-1, 1)]
        if i == 2: e.text((x - 36, y), "Werbung", FK(64), WEISS)
        k = P_(L, 1.08, (x, y), auf_(.3 + .3 * i, .2)); k.f(kreis(x + 150, y - 130, 66), TINTE); k.f(kreis(x + 150, y - 130, 58), CREME); apollo(k, x + 150, y - 130, .12, -.5); k.s([(x + 104, y - 84), (x + 196, y - 176)], 15, ROT_, False, False)
    return L
def pult(e, x, y, s=1.0, rot_=0, seed=1):
    f = form(x, y, s); e.f(f([(-150, 0), (150, 0), (150, 260), (-150, 260)]), mal(AVO, .5), False); e.f(f([(-140, -150), (140, -150), (150, 0), (-150, 0)]), mal(AVO, 1.0), False); e.f(f([(-110, -130), (20, -130), (24, -24), (-114, -24)]), TINTE, False); e.f(f([(-102, -122), (12, -122), (15, -32), (-105, -32)]), (70, 190, 170), False); [e.s(f([(-90, y_), (-90 + w, y_)]), 6 * s, (20, 70, 70), False, False) for y_, w in ((-106, 80), (-88, 50), (-70, 84), (-52, 64))]; r = np.random.default_rng(seed); [e.f(f(kreis(54 + 32 * i, -110 + j * 32, 11)), ROT_ if r.random() < rot_ else (SENF, CREME, ORA)[(i + j) % 3]) for i in range(3) for j in range(3)]
def kontrolle(L, s=1, k=1.0, rot_=0):
    """Kontrollraum in Houston mit großer Wand"""
    L += neu(mal((70, 108, 108), k), mal((28, 44, 50), k), s, 1.0, k=.35); e = P_(L, .4); kasten(e, 110, 170, 970, 600, TINTE); kasten(e, 126, 186, 954, 584, (20, 70, 84)); return e
def rueck(e, x, y, s, h=(60, 42, 34)): f = form(x, y, s); e.f(f([(-44, 40), (-110, 70), (-130, 300), (130, 300), (110, 70), (44, 40)]), (236, 232, 220)); e.f(f([(30, 30), (70, 300), (140, 300), (116, 70)]), (168, 164, 156)); e.f(f([(-30, 20), (30, 20), (34, 60), (-34, 60)]), HR["s"], False); e.f(f(kreis(0, -20, 56, 64)), h); e.s(f([(-60, -14), (-50, -72), (0, -96), (50, -72), (60, -14)]), 11 * s, TINTE, True, False); [e.f(f(kreis(v * 60, -8, 15, 24)), ORA) for v in (-1, 1)]
def s19():      # Kontrollraum
    L = []; e = kontrolle(L, 19, 1.25); erde(e, 260, 400, 92); mond(e, 830, 320, 64); q = kurve([(340, 340), (560, 250), (770, 290)], False); [e.s([q[i], q[i + 1]], 9, SENF, False, False) for i in range(0, len(q) - 1, 2)]; a = P_(L, .45, (600, 262), lambda t: (0, 0, 1 + .15 * math.sin(t * 5), 0, 1)); stern(a, 620, 256, 34, WEISS); e.text((540, 520), "HOUSTON", FB(76), CREME)
    for r_, (y, s_, n) in enumerate(((760, .72, 4), (960, 1.0, 3))):
        b = P_(L, .8 + .2 * r_, (540, y)); xs = np.linspace(170, 910, n) if r_ == 0 else np.linspace(160, 920, n); [pult(b, x, y, s_, 0, int(x)) for x in xs]; c = P_(L, .84 + .2 * r_, (540, y), lambda t, r_=r_: (0, 4 * math.sin(t * 2 + r_), 1, 0, 1)); [rueck(c, x, y + 30 * s_, s_ * .92, ((60, 42, 34), (150, 146, 140), (120, 74, 42), (30, 26, 30))[(i + r_) % 4]) for i, x in enumerate(xs)]
    return L
def s20():      # Tank mit Rührer
    L = tuer_(20, 1.1); e = P_(L, 1.0, (540, 620)); f = form(540, 640, 1.35); tank(e, f, True); e.s(f([(0, -230), (0, 120)]), 22, SILBER, False, False); ft(e, f, 0, 305, "Sauerstoff", 74, WEISS)
    for i in range(3): r_ = P_(L, 1.03, (540, 660), lambda t, i=i: (0, 0, 1, t * 5 + i * 2.1, .85)); r_.s([(540 + (90 + i * 40) * math.cos(a), 660 + (90 + i * 40) * math.sin(a)) for a in np.linspace(0, 1.5, 9)], 15, (190, 232, 240))
    p = P_(L, 1.05, (540, 700), lambda t: (0, 0, 1, t * 7, 1)); [p.f([(540, 700), (540 + 92 * math.cos(a - .3), 700 + 92 * math.sin(a - .3)), (540 + 104 * math.cos(a + .3), 700 + 104 * math.sin(a + .3))], CREME, False) for a in (0, 2.09, 4.19)]; p.f(kreis(540, 700, 24), SILB3); return L
def s21():      # Anzeige
    L = crem(21, .95); e = P_(L, 1.0, (540, 600)); kasten(e, 90, 180, 990, 1020, SILB3); kasten(e, 106, 196, 974, 1004, (110, 124, 126)); [e.f(kreis(x, y, 20), SILB3) for x in (146, 934) for y in (236, 964)]; messer(e, 540, 590, 340, "Tank"); nadel_(L, 540, 590, 340, lambda t: (0, 0, 1, .3 + .55 * math.sin(t * 7) * math.exp(-t * .9) + .08 * math.sin(t * 19), 1)); return L
def s22():      # Schalter
    L = []; kabine(L, 22, .95); t1 = .75; e = P_(L, .9, (540, 560)); kasten(e, 250, 250, 830, 900, SILB3); kasten(e, 266, 266, 814, 884, (128, 142, 144)); e.text((540, 340), "TANKS", FB(92), TINTE); e.f(kreis(540, 600, 110), SILB3); e.f(kreis(540, 600, 84), SILB2); e.text((540, 826), "RÜHREN", FB(70), TINTE)
    h = P_(L, 1.0, (540, 600), lambda t: (0, 0, 1, -.55 + 1.1 * weich((t - t1) / .1), 1)); [h.s([(540, 600), (540, 430)], w, c, False, False) for w, c in ((64, TINTE), (48, WEISS))]; h.f(kreis(540, 430, 34), ROT_)
    a = P_(L, 1.1, (540, 560), lambda t: (-210 + 230 * weich((t - t1 + .25) / .35), 20 * weich((t - t1) / .1), 1, 0, 1)); arm(a, [(-160, 900), (80, 720), (270, 560)], 170, ANZ); a.f(kreis(310, 520, 84, 78), SCHWARZ); a.f(kreis(310, 520, 77, 71), HA["h"]); finger(a, [(330, 490), (420, 450), (500, 445)], 46, HA["h"]); [finger(a, [(330 + i * 6, 520 + i * 34), (392 - i * 8, 524 + i * 30), (372, 548 + i * 26)], 38, HA["h"]) for i in range(2)]; return L
def s23():      # Stille davor
    L = raum(23, 1.5); sterne(L, 56, 23); m = P_(L, .5); mond(m, 860, 250, 120); a = P_(L, 1.0, (540, 620), lambda t: (-12 * t, 0, 1, 0, 1)); apollo(a, 540, 620, 1.1, -.06); g = P_(L, 1.05, (790, 600), lambda t: (-12 * t, 0, .8 + .5 * ((t * 2.2) % 1), 0, .7 * (1 - (t * 2.2) % 1))); g.s(kreis(765, 590, 120, n=30) + [(885, 590)], 11, ROT_, True, False); return L
def s24():      # Knall
    L = oran(24, 1.2, k=1); sterne(L, 20, 24); strahlen(L, 740, 560, (255, 200, 90), .3); a = P_(L, 1.0, (540, 620), lambda t: (26 * math.sin(t * 43) * math.exp(-t * 2), 20 * math.sin(t * 37) * math.exp(-t * 2), 1, .05 * math.sin(t * 24) * math.exp(-t * 2), 1)); apollo(a, 500, 660, 1.15, -.1, loch=True); explosion(L, 740, 540, 350); truemmer(L, 740, 540, 18); k = P_(L, 1.2, (540, 260), lambda t: (8 * math.sin(t * 40), 0, .5 + .5 * weich(t / .15), -.06, 1)); [k.text((540 + d, 250 + d), "KNALL!", FB(210), c, dreh=5) for d, c in ((10, TINTE), (0, WEISS))]; return L
def s25():      # Warnlampen
    L = rotl(25, 1.1); e = P_(L, 1.0, (540, 600)); kasten(e, 90, 180, 990, 1060, SILB3); kasten(e, 106, 196, 974, 1044, (60, 66, 72)); 
    for i, t in enumerate(("TANK 1", "STROM", "ALARM", "TANK 2", "ANTENNE", "DRUCK", "LEITUNG B", "KURS")): x, y = 320 + 440 * (i % 2), 300 + 212 * (i // 2); kasten(e, x - 196, y - 86, x + 196, y + 86, TINTE); kasten(e, x - 186, y - 76, x + 186, y + 76, (110, 40, 34)); l = P_(L, 1.02, (x, y), lambda t, i=i: (0, 0, 1, 0, 1 if t > i * .07 and (t * 2.4 + i * .37) % 1 < .72 else 0)); kasten(l, x - 186, y - 76, x + 186, y + 76, (ROT_, SENF, (255, 120, 50))[i % 3]); e2 = P_(L, 1.03); e2.text((x, y), t, FB(62), WEISS if i % 3 != 1 else TINTE)
    schein_(L, 540, 600, 760, .5, 1.05, (255, 90, 50)); return L
def s26():      # Strom fällt
    L = rotl(26, .9); e = P_(L, 1.0, (540, 600)); messer(e, 540, 560, 360, "Strom"); nadel_(L, 540, 560, 360, lambda t: (0, 0, 1, 1.6 - 3.4 * weich(t / 1.1) + .05 * math.sin(t * 30), 1)); schein_(L, 120, 160, 420, .9, 1.1, (255, 70, 40)); return L
def s27():      # Houston zweifelt
    L = []; e = kontrolle(L, 27, 1.2); [e.s([(160, 260 + i * 60), (160 + w, 260 + i * 60)], 13, (90, 200, 180), False, False) for i, w in enumerate((300, 200, 360, 240, 320))]; g = P_(L, 1.0, (540, 800), wipp(.014, 2.2)); lotse(g, form(540, 560, 1.35), "grau", "eng", "ernst", 8); b = P_(L, 1.1, (860, 260), auf_(.6)); blase(b, 640, 130, 1030, 310, 720, 400); b.text((835, 218), "Messfehler?", FB(68), TINTE); return L
def s28():      # alles gleichzeitig rot
    L = rotl(28, .9); e = P_(L, 1.0, (540, 600)); blatt(e, form(540, 600, 1.0), 400, 420); N_ = ("Sauerstoff", "Strom", "Antenne", "Druck", "Steuerung")
    for i, t in enumerate(N_): y = 270 + i * 164; e.text((190, y), t, FB(94), TINTE, "lm"); k = P_(L, 1.04, (840, y), auf_(.15 + .36 * i, .15)); kreuz(k, 840, y, 44, ROT_, 24)
    return L
def s29():      # Lovell am Fenster
    L = []; kabine(L, 29, .8, k2=.6); e = P_(L, .8, (760, 500)); p = fenster(e, 760, 470, 200); r = np.random.default_rng(4); [e.f(kreis(760 + 180 * a * math.cos(b), 470 + 180 * a * math.sin(b), 4, n=8), WEISS) for a, b in zip(r.random(24), r.uniform(0, 6.28, 24))]; a = P_(L, 1.0, (340, 900), lambda t: (34 * weich(t / 1.6), 0, 1, .03 * weich(t / 1.6), 1)); astro(a, form(330, 640, 1.2), "jim", "offen", "ernst", 15, seite=-1, mic=-1); schein_(L, 760, 470, 420, .45, 1.05, (190, 230, 240)); return L
def s30():      # er sieht es
    L = tuer_(30, .7, k=.4); strahlen(L, 540, 560, (40, 110, 116), .1); e = P_(L, 1.0, (540, 620), lambda t: (0, 0, 1 + .045 * t, 0, 1)); astro(e, form(540, 580, 2.0), "jim", "gross", "auf", 6); return L
def s31():      # Blick hinaus: Gas
    L = raum(31, 1.3); sterne(L, 50, 31); gas(L, 760, 820, 22, 31, -420, -560, .9); e = P_(L, 1.1); ring = [(540 + 470 * math.cos(a), 470 + 430 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]; e.f([(-100, -100), (1180, -100), (1180, 2000), (-100, 2000), (-100, 470)] + [(540 - 470, 470)] + [(540 - 470 * math.cos(a), 470 + 430 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)] + [(70, 470), (-100, 470)], (74, 88, 94), False); e.s(ring, 52, SILB2, False, False); e.s(ring, 12, SILB3, False, False); [e.f(kreis(540 + 470 * math.cos(a), 470 + 430 * math.sin(a), 13), SILB3) for a in np.arange(0, 6.28, .449)]; return L
def s32():      # von außen: das Gas zieht hinaus
    L = raum(32, 1.45); sterne(L, 60, 32); e = P_(L, .4); erde(e, 150, 250, 70); gas(L, 720, 560, 24, 32, 330, -470, .95); a = P_(L, 1.0, (540, 600), lambda t: (-10 * t, 0, 1, .03 * t - .05, 1)); apollo(a, 530, 600, .96, .08, loch=True); gas(L, 700, 560, 8, 33, 240, -360, 1.05); return L
def s33():      # Sauerstoff
    L = tuer_(33, 1.15); strahlen(L, 540, 600, (100, 184, 176), .08); e = P_(L, 1.0, (540, 640), wipp(.02, 9)); f = form(540, 660, 1.3); tank(e, f); ft(e, f, 0, -20, "O", 210, (24, 80, 96)); ft(e, f, 92, 50, "2", 110, (24, 80, 96)); e.s(f([(120, -226), (150, -150), (110, -100), (170, -40)]), 17, TINTE, False); gas(L, 730, 440, 16, 5, 260, -340, 1.1, WEISS); return L
def s34():      # Atmen, Strom, Wasser
    L = raum(34, 1.7, k=.5); T0 = ("Den brauchen sie", "Atmen", "Strom und das", "Trinkwasser"); ts = (.15, seit(T0[0], T0[2]) - .15, seit(T0[0], T0[3]) - .15)
    for i, (y, c, t) in enumerate(((300, TUERK, "Atmen"), (600, SENF, "Strom"), (900, ORA, "Trinken"))):
        e = P_(L, 1.0, (540, y), auf_(ts[i])); kasten(e, 130, y - 128, 950, y + 128, TINTE); kasten(e, 142, y - 116, 938, y + 116, c); e.text((640, y), t, FB(120), TINTE if i == 1 else WEISS); x = 290
        if i == 0: [e.f([(x + v * 12, y - 30), (x + v * 50, y - 74), (x + v * 86, y + 10), (x + v * 80, y + 74), (x + v * 16, y + 54)], (244, 170, 150)) for v in (-1, 1)]; e.s([(x, y - 100), (x, y - 10)], 17, WEISS, False, False); [e.s([(x, y - 20), (x + v * 40, y + 16)], 11, WEISS, False, False) for v in (-1, 1)]
        if i == 1: e.f(kreis(x, y - 24, 66), (255, 244, 190)); kasten(e, x - 30, y + 36, x + 30, y + 88, SILB3); e.s([(x - 20, y + 36), (x - 24, y - 20), (x, y + 2), (x + 24, y - 20), (x + 20, y + 36)], 8, ORA, False, False)
        if i == 2: e.f([(x - 62, y - 90), (x + 62, y - 90), (x + 46, y + 90), (x - 46, y + 90)], (232, 244, 246), False); e.f([(x - 54, y - 30), (x + 54, y - 30), (x + 42, y + 82), (x - 42, y + 82)], (70, 150, 200), False)
    return L
def s35():      # geplatzter Tank
    L = oran(35, .9); strahlen(L, 540, 620, (240, 130, 60), .1); e = P_(L, 1.0, (540, 640), wipp(.012, 3)); f = form(540, 640, 1.35); tank(e, f); g = form(570, 610, 1.35); e.f(g([(-60, -190), (10, -90), (60, -170), (76, -60), (190, -70), (110, 10), (180, 90), (70, 70), (40, 170), (-10, 84), (-110, 120), (-60, 20), (-150, -30), (-56, -60)]), TINTE, False); e.f(g([(-30, -100), (10, -50), (40, -80), (50, -30), (100, -30), (60, 10), (90, 50), (30, 40), (10, 80), (-10, 40), (-60, 50), (-30, 10), (-70, -20), (-24, -34)]), (255, 130, 50), False); truemmer(L, 570, 610, 12, 7, .1); gas(L, 570, 560, 12, 7, 260, -430, 1.1, (230, 220, 210)); return L
def s36():      # Lichter gehen aus, Sanduhr
    L = raum(36, 1.2); sterne(L, 40, 36); a = P_(L, .9, (540, 800), SCHW(8)); apollo(a, 540, 890, .95, .05, loch=True, k=.8); b = P_(L, .92, (540, 800), lambda t: (5.6 * math.sin(t * 1.3), 8 * math.sin(t * 1.69 + .6), 1, .02 * math.sin(t * 1.3), weich((t - .7) / .5))); apollo(b, 540, 890, .95, .05, loch=True, k=.34, licht_=False)
    e = P_(L, 1.05, (540, 420), lambda t: (0, 0, 1, .03 * math.sin(t * 2), 1)); x, y = 540, 400; [kasten(e, x - 150, y + v * 220 - 20, x + 150, y + v * 220 + 20, (150, 86, 48)) for v in (-1, 1)]; [e.f([(x - 120, y + v * 200), (x + 120, y + v * 200), (x + 110, y + v * 110), (x + 12, y), (x - 12, y), (x - 110, y + v * 110)], (190, 220, 222), False) for v in (-1, 1)]; e.f([(x - 62, y - 62), (x + 62, y - 62), (x + 10, y), (x - 10, y)], ORA, False); e.f([(x - 114, y + 196), (x + 114, y + 196), (x + 70, y + 120), (x, y + 84), (x - 70, y + 120)], ORA, False); e.s([(x, y), (x, y + 110)], 9, ORA, False, False); return L
def s37():      # mehr als 300.000 Kilometer
    L = raum(37, 1.5); sterne(L, 70, 37); e = P_(L, .6); erde(e, 190, 900, 100); a = P_(L, 1.0, (820, 340), SCHW(10)); apollo(a, 770, 360, .5, -.3, loch=True); m = P_(L, .8); m.s([(290, 830), (650, 480)], 11, SENF, False, False); [m.f(k, SENF, False) for k in ([(268, 850), (322, 838), (284, 796)], [(674, 460), (620, 472), (656, 514)])]
    p = P_(L, 1.1, (540, 640), auf_(.35)); schild(p, form(540, 650, 1.0, False, -.03), "über 300.000 km", 370, 70, 98); return L
def s38():      # Wenden verboten
    L = crem(38, .9); e = P_(L, 1.0, (540, 540), lambda t: (0, 0, 1, .05 * math.sin(t * 6) * math.exp(-t), 1)); kasten(e, 518, 860, 562, 1400, SILB3); e.f(kreis(540, 560, 350, n=50), TINTE); e.f(kreis(540, 560, 338, n=50), ROT_); e.f(kreis(540, 560, 268, n=50), WEISS); e.s([(440, 720), (440, 520), (480, 430), (550, 410), (620, 440), (650, 520), (650, 610)], 50, TINTE, True, False); e.f([(576, 590), (724, 590), (650, 716)], TINTE, False); k = P_(L, 1.02, (540, 560), lambda t: (0, 0, 1, 0, 1 if t > .5 else 0)); k.s([(345, 365), (735, 755)], 52, ROT_, False, False); return L
def bahnkurve(): return kurve([(270, 1010), (330, 760), (470, 500), (640, 300), (800, 200), (930, 270), (950, 420), (830, 520), (640, 640), (480, 820), (390, 1000)], False)
def s39():      # um den Mond herum
    L = raum(39, 1.5); sterne(L, 60, 39); e = P_(L, .7); mond(e, 790, 370, 118); erde(e, 250, 1060, 150); q = bahnkurve(); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; P = lambda u: np.array((np.interp(u * c[-1], c, q[:, 0]), np.interp(u * c[-1], c, q[:, 1]))); d = P_(L, .7); [d.s([P(u), P(u + .012)], 11, SENF, False, False) for u in np.arange(.06, .94, .026)]
    def w(t): u = .2 + .62 * weich(t / 4.2); a, b = P(u), P(u + .01); return (a[0] - 540, a[1] - 700, 1, math.atan2(b[1] - a[1], b[0] - a[0]) - math.pi, 1)
    s_ = P_(L, .7, (540, 700), w); apollo(s_, 540, 700, .27, 0, loch=True); return L
def s40():      # fast vier Tage
    L = senf(40, 1.0)
    for i in range(4): x, y = 320 + 440 * (i % 2), 390 + 400 * (i // 2); e = P_(L, 1.0, (x, y), auf_(.1 + .2 * i)); f = form(x, y, .5, False, (-.03, .03, .02, -.03)[i]); blatt(e, f, 330, 330); e.f(f([(-330, -330), (330, -330), (330, -170), (-330, -170)]), ROT_ if i < 3 else ORA, False); ft(e, f, 0, -250, "Tag", 130, WEISS); ft(e, f, 0, 80, str(i + 1), 330, TINTE)
    return L
def s41():      # die Landefähre leuchtet
    L = raum(41, 1.5); sterne(L, 50, 41); a = P_(L, 1.0, (540, 620), SCHW(9, .012)); apollo(a, 620, 620, 1.12, -.05, k=.5, loch=True, licht_=False); f = form(620, 620, 1.12, False, -.05); q = f([(-240, 0)])[0]; faehre(a, form(q[0], q[1], 1.12, False, -.05 + math.pi / 2)); schein_(L, q[0], q[1], 420, .55); r = P_(L, 1.05, (q[0], q[1]), lambda t: (0, 0, 1 + .05 * math.sin(t * 5), 0, weich((t - .3) / .2))); r.s(kreis(q[0], q[1], 260, n=40) + [(q[0] + 260, q[1])], 15, SENF, True, False); p = P_(L, 1.1, (400, 260), auf_(.8)); schild(p, form(450, 240), "Mondlandefähre", 330, 64, 86); return L
def s42():      # eigener Sauerstoff, eigener Strom
    L = tuer_(42, 1.0); strahlen(L, 540, 560, (90, 176, 168), .06); e = P_(L, 1.0, (540, 560), SCHW(8, .015)); faehre(e, form(540, 560, 1.85)); T0 = "Sie hat eigenen"; a = P_(L, 1.08, (200, 880), auf_(seit(T0, "eigenen Sauerstoff und") - .1)); tank(a, form(230, 900, .5)); a.text((230, 896), "Luft", FB(80), TINTE)
    b = P_(L, 1.08, (850, 880), auf_(seit(T0, "und eigenen Strom") + .1)); kasten(b, 720, 800, 980, 1020, TINTE); kasten(b, 732, 812, 968, 1008, ORA); kasten(b, 770, 770, 820, 802, SILB2); kasten(b, 880, 770, 930, 802, SILB2); b.f([(862, 830), (800, 924), (846, 924), (826, 996), (906, 890), (858, 890), (890, 830)], SENF, False); return L
def s43():      # durch den Tunnel
    L = neu((58, 70, 78), (20, 26, 34), 43, 1.0, k=.2); e = P_(L, .5); [e.f(kreis(540, 560, r, n=50), c) for r, c in ((520, SILB3), (486, (96, 110, 116)), (400, SILB3), (372, (78, 92, 98)), (290, SILB3), (266, (255, 214, 120)))]; [e.s([(540 + 300 * math.cos(a), 560 + 300 * math.sin(a)), (540 + 500 * math.cos(a), 560 + 500 * math.sin(a))], 13, SILB3, False, False) for a in np.arange(0, 6.28, .524)]; schein_(L, 540, 560, 420, .5)
    for i, (w, x, y, s_) in enumerate((("fred", 540, 560, .5), ("jim", 440, 690, .82), ("jack", 690, 860, 1.2))): a = P_(L, .8 + .15 * i, (x, y), lambda t, i=i: (-16 * t * i * (1 if i == 2 else -.5), -24 * t * (i + .4), 1 - .05 * t, .05 * math.sin(t * 2 + i), 1)); maennlein(a, form(x, y, s_, False, (.1, -.3, .25)[i]), w, "schwebt")
    return L
def s44():      # Rettungsboot
    L = raum(44, 1.6); sterne(L, 50, 44); m = P_(L, .3); mond(m, 880, 230, 110); a = P_(L, 1.0, (540, 700), lambda t: (14 * math.sin(t * 1.5), 16 * math.sin(t * 2.1), 1, .05 * math.sin(t * 1.7), 1)); faehre(a, form(540, 540, 1.6)); [maennlein(a, form(540 + (i - 1) * 190, 790 + 14 * abs(i - 1), .74), w, "steht") for i, w in enumerate(("jim", "fred", "jack"))]
    p = a.f([(110, 830), (970, 830), (880, 1040), (700, 1090), (380, 1090), (200, 1040)], ORA); a.in_(p, [(0, 960), (1080, 960), (1080, 1200), (0, 1200)], mal(ORA, .6), False); a.s([(100, 832), (980, 832)], 28, CREME, False, False); rr = form(540, 950, .62); a.f(rr(kreis(0, 0, 120, n=40)), WEISS); [a.in_(rr(kreis(0, 0, 120, n=40)), rr([(0, 0), (150 * math.cos(q - .3), 150 * math.sin(q - .3)), (150 * math.cos(q + .3), 150 * math.sin(q + .3))]), ROT_, False) for q in np.arange(.78, 6.3, 1.571)]; a.f(rr(kreis(0, 0, 62, n=30)), mal(ORA, .9)); return L
def s45():      # gebaut für zwei, für zwei Tage
    L = crem(45, 1.0); e = P_(L, .9, (540, 560)); kasten(e, 100, 190, 980, 1060, TINTE); kasten(e, 112, 202, 968, 1048, (34, 84, 112)); [e.s([(x, 202), (x, 1048)], 3, (70, 126, 150), False, False) for x in range(160, 968, 60)]; [e.s([(112, y), (968, y)], 3, (70, 126, 150), False, False) for y in range(250, 1048, 60)]; faehre(e, form(540, 480, 1.35)); T0 = "Allerdings wurde sie"
    a = P_(L, 1.05, (320, 870), auf_(seit(T0, "zwei Männer") - .1)); [maennlein(a, form(x, 890, .58), w) for x, w in ((230, "jim"), (380, "fred"))]; b = P_(L, 1.05, (760, 870), auf_(seit(T0, "ungefähr zwei Tage"))); [(kasten(b, x - 78, 780, x + 78, 960, TINTE), kasten(b, x - 70, 788, x + 70, 952, PAPIER), kasten(b, x - 70, 788, x + 70, 832, ROT_), b.text((x, 890), str(i + 1), FB(108), TINTE)) for i, x in enumerate((680, 860))]; return L
def s46():      # drei eingezwängt
    L = []; kabine(L, 46, .75, k2=.6); [astro(P_(L, .9 + .06 * i, (x, 900), lambda t, i=i: (5 * math.sin(t * 2 + i * 2), 5 * math.sin(t * 1.7 + i), 1, .015 * math.sin(t * 1.5 + i), 1)), form(x, y, 1.05, False, d), w, a, "ernst", bx, name=False) for i, (w, x, y, d, a, bx) in enumerate((("fred", 230, 610, .06, "offen", 10), ("jack", 850, 610, -.06, "eng", -10), ("jim", 540, 690, 0, "offen", 0)))]
    t0 = seit("Jetzt sitzen drei", "es müssen vier"); schild(P_(L, 1.12, (540, 190), lambda t: (0, 0, 1, 0, 1 if t < t0 else 0)), form(540, 190), "3 Männer", 250, 66, 104); schild(P_(L, 1.12, (540, 190), auf_(t0)), form(540, 190), "3 Männer, 4 Tage", 390, 66, 104); return L
def s47():      # Sauerstoff reicht
    L = tuer_(47, 1.0); e = P_(L, .95, (400, 640)); tank(e, form(540, 560, 1.15)); e.text((540, 560), "Sauerstoff", FB(96), TINTE); h = P_(L, 1.05, (760, 800), auf_(seit("Und bald merken", "nicht der Sauerstoff"), .2)); h.f(kreis(780, 800, 130), TINTE); h.f(kreis(780, 800, 118), WEISS); haken(h, 780, 800, 70); return L
def s48():      # die ausgeatmete Luft
    L = neu((110, 112, 70), (40, 42, 34), 48, 1.0, k=.4); e = P_(L, 1.0, (400, 800), wipp(.012)); astro(e, form(330, 600, 1.35), "jim", "eng", "auf", 14, seite=-1, mic=0, name=False)
    for i in range(12): r = np.random.default_rng(i); g = E(1.05, mitte=(480, 770), unschaerfe=5, weg=lambda t, i=i: (((t * .42 + i / 12) % 1) * 420, -((t * .42 + i / 12) % 1) * (120 + 50 * (i % 5)), .4 + 1.9 * ((t * .42 + i / 12) % 1), .4 * (i % 3), .7 * min(1, 6 * ((t * .42 + i / 12) % 1)) * (1 - ((t * .42 + i / 12) % 1) ** 3))); [g.f(kreis(480 + a, 770 + b, c), (186, 190, 110)) for a, b, c in ((0, 0, 44), (34, 10, 32), (-30, 12, 32), (4, -28, 30))]; L.append(g)
    t = P_(L, 1.12, (790, 480), auf_(.7)); [(t.text((780 + d, 470 + d), "CO", FB(190), c), t.text((935 + d, 540 + d), "2", FB(110), c)) for d, c in ((8, TINTE), (0, WEISS))]; return L
def s49():      # die Socke
    L = oran(49, 1.15, k=.8); strahlen(L, 540, 600, (255, 178, 90), .15); e = P_(L, 1.0, (540, 260), lambda t: (0, 0, 1, .07 * math.sin(t * 2.3), 1)); P = [(390, 270), (670, 270), (676, 560), (690, 700), (800, 790), (880, 880), (860, 980), (760, 1020), (600, 990), (450, 900), (390, 780), (396, 560)]; e.f([(x + (x - 620) * .035, y + (y - 640) * .03) for x, y in P], TINTE); p = e.f(P, CREME); [e.in_(p, [(300, y), (800, y), (800, y + 34), (300, y + 34)], c, False) for y, c in ((300, TUERK), (362, ROT_), (424, TUERK))]; e.in_(p, kreis(440, 880, 110), SENF); e.in_(p, kreis(880, 950, 120), SENF); e.in_(p, [(620, 200), (640, 600), (700, 760), (1000, 900), (1000, 200)], mal(CREME, .74)); e.f(kreis(560, 760, 46, 38), TINTE); e.f(kreis(560, 760, 34, 27), HA["h"]); [e.s([(x, 226 + 20), (x, 300)], 5, mal(CREME, .5), False, False) for x in range(410, 660, 36)]
    for v, x in ((-1, 400), (1, 660)): e.s([(x, 210), (x, 310)], 26, (150, 90, 50), False, False)
    w = P_(L, .8); w.s([(-60, 214), (540, 236), (1140, 214)], 10, TINTE, True, False); f_ = P_(L, 1.1, (880, 420), auf_(.8)); [f_.text((900 + d, 430 + d), "?", FB(330), c) for d, c in ((10, TINTE), (0, WEISS))]; return L
def s50():      # hinter den Mond
    L = raum(50, 1.5); sterne(L, 60, 50); e = P_(L, .5); mond(e, 760, 780, 330); d = P_(L, .3); erde(d, 170, 920, 80); gas(L, 560, 560, 12, 50, 260, -200, .95); a = P_(L, 1.0, (440, 560), lambda t: (26 * t - 50, 12 * t - 10, 1, .012 * t, 1)); apollo(a, 420, 600, .78, math.pi + .25, loch=True); return L


PLAN = [("s01", None, "", "hart"), ("s02", "zitieren fast alle", "", "schlag"), ("s03", "Houston wir haben", "staub", "blende"), ("s04", "In Wirklichkeit sagt", "", "hart"), ("s05", "am Abend des", "", "hart"), ("s06", "fast beiläufig", "", "hart"), ("s07", "Okay Houston wir", "", "hart"), ("s08", "Er weiß da", "", "hart"), ("s09", "Apollo dreizehn ist", "", "tinte"), ("s10", "es soll die", "", "hart"), ("s11", "An Bord sind", "", "hart"),
        ("s12", "Der ist erst", "", "hart"), ("s13", "weil sein Kollege", "", "hart"), ("s14", "mit Röteln in", "", "hart"), ("s15", "Auf der Erde", "staub", "blende"), ("s16", "Mondlandungen gelten schon", "", "hart"), ("s17", "Kurz vorher haben", "", "hart"), ("s18", "und die großen", "", "hart"), ("s19", "Dann bittet die", "", "blende"), ("s20", "Swigert soll die", "", "hart"), ("s21", "damit die Anzeigen", "", "hart"),
        ("s22", "Er legt einen", "", "hart"), ("s23", "kurz darauf gibt", "", "hart"), ("s24", "lauten Knall", "funken", "schlag"), ("s25", "Lampen leuchten auf", "", "hart"), ("s26", "der Strom fällt", "", "hart"), ("s27", "In Houston glauben", "", "hart"), ("s28", "denn so viele", "", "hart"), ("s29", "Eine Viertelstunde später", "staub", "tinte"), ("s30", "Was er sieht", "", "schlag"), ("s31", "Da strömt etwas", "", "hart"), ("s32", "Es ist irgendein", "", "hart"),
        ("s33", "Es ist der", "", "hart"), ("s34", "Den brauchen sie", "", "hart"), ("s35", "Einer der Tanks", "funken", "schlag"), ("s36", "Das Raumschiff wird", "", "hart"), ("s37", "und sie sind mehr", "", "hart"), ("s38", "Einfach umdrehen geht", "", "schlag"), ("s39", "Sie müssen erst", "", "hart"), ("s40", "Das dauert fast", "", "hart"), ("s41", "Zum Glück hängt", "gold", "tinte"), ("s42", "Sie hat eigenen", "", "hart"), ("s43", "Also klettern die", "staub", "hart"),
        ("s44", "und benutzen sie", "", "hart"), ("s45", "Allerdings wurde sie", "", "hart"), ("s46", "Jetzt sitzen drei", "", "hart"), ("s47", "Und bald merken", "", "hart"), ("s48", "Es ist die Luft", "", "schlag"), ("s49", "Wie eine alte", "", "blende"), ("s50", "Folge uns damit", "gold", "tinte")]
ZITATE = [("Okay Houston wir", "Problem", "Jack Swigert", "Apollo 13, 13. April 1970"), ("Da strömt etwas", "Gas", "Jim Lovell", "Apollo 13, 13. April 1970")]
TITEL = ("s04", [("APOLLO 13", 170, "GARABD.TTF", 118, 8, False), ("TEIL 1", 276, "GARABD.TTF", 62, 8, False)]); SCHLUSS = [("Fortsetzung in", 150, "GARAIT.TTF", 92, 0, False), ("TEIL 2", 264, "GARABD.TTF", 110, 8, True)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"neunzehnhundertsiebzig": "1970", "dreizehnten": "13.", "dreizehn": "13", "dreihunderttausend": "300.000"}; STICH = (1.03, 1.0, .97)
