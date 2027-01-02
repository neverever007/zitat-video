"""Apollo 13, Teil 2: Eisblau, Klebebandsilber, Signalorange und Pazifikblau. Eigene Dinge: Klebebandrolle, eckige und runde Filter, Basteladapter, Kapsel im Feuer, Fallschirme, Stoppuhr, Lautsprecher. Technik vereinfacht."""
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


def pult(e, x, y, s=1.0, rot_=0, seed=1):
    f = form(x, y, s); e.f(f([(-150, 0), (150, 0), (150, 260), (-150, 260)]), mal(AVO, .5), False); e.f(f([(-140, -150), (140, -150), (150, 0), (-150, 0)]), mal(AVO, 1.0), False); e.f(f([(-110, -130), (20, -130), (24, -24), (-114, -24)]), TINTE, False); e.f(f([(-102, -122), (12, -122), (15, -32), (-105, -32)]), (70, 190, 170), False); [e.s(f([(-90, y_), (-90 + w, y_)]), 6 * s, (20, 70, 70), False, False) for y_, w in ((-106, 80), (-88, 50), (-70, 84), (-52, 64))]; r = np.random.default_rng(seed); [e.f(f(kreis(54 + 32 * i, -110 + j * 32, 11)), ROT_ if r.random() < rot_ else (SENF, CREME, ORA)[(i + j) % 3]) for i in range(3) for j in range(3)]
def kontrolle(L, s=1, k=1.0, rot_=0):
    """Kontrollraum in Houston mit großer Wand"""
    L += neu(mal((70, 108, 108), k), mal((28, 44, 50), k), s, 1.0, k=.35); e = P_(L, .4); kasten(e, 110, 170, 970, 600, TINTE); kasten(e, 126, 186, 954, 584, (20, 70, 84)); return e
def rueck(e, x, y, s, h=(60, 42, 34)): f = form(x, y, s); e.f(f([(-44, 40), (-110, 70), (-130, 300), (130, 300), (110, 70), (44, 40)]), (236, 232, 220)); e.f(f([(30, 30), (70, 300), (140, 300), (116, 70)]), (168, 164, 156)); e.f(f([(-30, 20), (30, 20), (34, 60), (-34, 60)]), HR["s"], False); e.f(f(kreis(0, -20, 56, 64)), h); e.s(f([(-60, -14), (-50, -72), (0, -96), (50, -72), (60, -14)]), 11 * s, TINTE, True, False); [e.f(f(kreis(v * 60, -8, 15, 24)), ORA) for v in (-1, 1)]

# ── Dinge dieser Folge: Klebeband, Filter, Basteladapter, Kapsel, Fallschirme ──
BAND, BAND2, BAND3, PAPPE, EIS, EIS2, MEER, MEER2 = (188, 196, 200), (128, 138, 146), (72, 82, 92), (190, 138, 84), (168, 214, 232), (54, 104, 140), (36, 110, 148), (14, 52, 84)
eis = lambda s=17, h=1.0, **a: neu((96, 154, 184), (30, 58, 88), s, h, **dict(dict(c=(200, 236, 255), k=.4), **a))
see = lambda s=19, h=1.0, **a: neu((120, 190, 214), (40, 110, 150), s, h, **dict(dict(c=(255, 236, 190), k=.5), **a))
SCHW = lambda a=14, d=.02, w=1.3: (lambda t: (a * .7 * math.sin(t * w), a * math.sin(t * w * 1.3 + .6), 1, d * math.sin(t * w), 1))
def quad(e, f, x0, y0, x1, y1, c, rand=8):
    if rand: e.f(f([(x0 - rand, y0 - rand), (x1 + rand, y0 - rand), (x1 + rand, y1 + rand), (x0 - rand, y1 + rand)]), TINTE, False)
    return e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), c, False)
def streifen(e, a, b, w=70, c=BAND, seed=1):
    """Klebebandstreifen mit gezackten Enden und Gewebe"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L_ = np.hypot(*d); d /= L_; n = np.array([-d[1], d[0]]); r = np.random.default_rng(seed); z = lambda p, v: [p + n * w * (k / 5 - .5) + d * v * (r.uniform(4, 11) if k % 2 else 0) for k in range(6)]
    e.f([p + n * 0 for p in z(a - d * 5, -1)[::-1]] + z(b + d * 5, 1), TINTE, False); q = [p for p in [a + n * (w / 2 - 5)] + [b + n * (w / 2 - 5), b - n * (w / 2 - 5), a - n * (w / 2 - 5)]]; p = e.f(q, c, False); e.in_(p, [a + n * w * .18, b + n * w * .18, b + n * w, a + n * w], mal(c, .72), False)
    [e.s([a + d * t_ + n * (w / 2 - 8), a + d * t_ - n * (w / 2 - 8)], 3, mal(c, .8), False, False) for t_ in np.arange(14, L_ - 6, 17)]
def rolle(e, f):
    """Rolle Klebeband, Außenmaß 200"""
    e.f(f(kreis(34, 22, 210, n=50)), TINTE); e.f(f(kreis(30, 18, 200, n=50)), BAND3); e.f(f(kreis(0, 0, 208, n=50)), TINTE); p = e.f(f(kreis(0, 0, 199, n=50)), BAND); e.in_(p, f(kreis(70, 50, 190, n=40)), BAND2); [e.s(f(kreis(0, 0, r, n=50) + [(r, 0)]), 4 * f.s, mal(BAND, .62), True, False) for r in (182, 165, 148, 131)]
    e.f(f(kreis(0, 0, 118, n=40)), TINTE); e.f(f(kreis(0, 0, 110, n=40)), PAPPE); e.f(f(kreis(0, 0, 90, n=40)), TINTE); e.f(f(kreis(8, 6, 84, n=40)), (44, 32, 40)); e.s(f([(-170, -60), (-130, -130), (-60, -172)]), 15 * f.s, WEISS)
def eckig(e, f, c=(206, 202, 186)):
    """Eckige Filterkartusche"""
    e.f(f([(-158, -128), (-108, -188), (198, -188), (198, 108), (140, 168), (-158, 168)]), TINTE, False); e.f(f([(-150, -120), (-104, -180), (190, -180), (140, -120)]), mal(c, 1.12), False); e.f(f([(140, -120), (190, -180), (190, 104), (140, 160)]), mal(c, .5), False); e.f(f([(-150, -120), (140, -120), (140, 160), (-150, 160)]), c, False); quad(e, f, -120, -90, 110, 130, (70, 76, 84), 0)
    [e.f(f(kreis(-92 + 36 * i, -62 + 42 * j, 12)), mal(c, .9)) for i in range(6) for j in range(5)]
def rund_(e, f, c=(206, 202, 186)):
    """Runde Filterkartusche"""
    e.f(f([(-128, -130), (128, -130), (128, 150), (0, 188), (-128, 150)]), TINTE, False); p = e.f(f([(-120, -130), (120, -130), (120, 146), (60, 170), (0, 176), (-60, 170), (-120, 146)]), c, False); e.in_(p, f([(40, -200), (200, -200), (200, 250), (40, 250)]), mal(c, .6), False); [e.s(f([(-118, y), (-50, y + 24), (0, y + 28), (50, y + 24), (118, y)]), 9 * f.s, mal(c, .5), True, False) for y in (-60, 20, 100)]; e.f(f(kreis(0, -130, 128, 52, 30)), TINTE); e.f(f(kreis(0, -130, 118, 43, 30)), mal(c, 1.12)); e.f(f(kreis(0, -130, 90, 30, 30)), (70, 76, 84)); [e.f(f(kreis(-60 + 30 * i, -130, 9, 6)), c) for i in range(5)]
def schlauch(e, pts, w=64, c=(96, 104, 112)):
    e.s(pts, w + 14, TINTE, True, False); e.s(pts, w, c, True, False); q = kurve(pts, False); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    for u in np.arange(10, d[-1] - 4, 24):
        p = np.array((np.interp(u, d, q[:, 0]), np.interp(u, d, q[:, 1]))); r = np.array((np.interp(u + 3, d, q[:, 0]), np.interp(u + 3, d, q[:, 1]))) - p; r /= np.hypot(*r) + 1e-6; n = np.array((-r[1], r[0])) * w * .46; e.s([p - n, p + n], 7, mal(c, .5), False, False)
def socke(e, f):
    P = [(-150, -300), (130, -300), (136, -10), (150, 100), (250, 180), (310, 260), (290, 350), (200, 390), (60, 370), (-90, 290), (-150, 190), (-144, -10)]; e.f(f([(x * 1.045, y * 1.035) for x, y in P]), TINTE); p = e.f(f(P), CREME); [e.in_(p, f([(-240, y), (260, y), (260, y + 36), (-240, y + 36)]), c, False) for y, c in ((-270, TUERK), (-208, ROT_), (-146, TUERK))]; e.in_(p, f(kreis(-100, 290, 112)), SENF); e.in_(p, f(kreis(330, 330, 130)), SENF); e.in_(p, f([(80, -400), (100, 0), (160, 130), (460, 310), (460, -400)]), mal(CREME, .74)); e.f(f(kreis(20, 170, 44, 36)), TINTE); e.f(f(kreis(20, 170, 32, 25)), HA["h"])
def tuete(e, f):
    p = e.f(f([(-170, -190), (170, -190), (190, 210), (-190, 210)]), TINTE, False); p = e.f(f([(-160, -180), (160, -180), (180, 200), (-180, 200)]), (176, 212, 222), False); e.in_(p, f([(60, -200), (200, -200), (200, 220), (90, 220)]), (122, 168, 186), False); [e.s(f(q), 9 * f.s, WEISS) for q in ([(-120, -130), (-90, 0), (-130, 120)], [(-40, -150), (-10, -40), (-50, 60)], [(60, 20), (30, 100), (70, 180)])]; e.s(f([(-160, -160), (160, -160)]), 15 * f.s, ROT_, False, False)
def pappe(e, f):
    e.f(f([(-190, -150), (200, -170), (190, 160), (-200, 150)]), TINTE, False); p = e.f(f([(-180, -140), (190, -160), (180, 150), (-190, 140)]), PAPPE, False); e.in_(p, f([(-200, 70), (200, 60), (200, 200), (-200, 200)]), mal(PAPPE, .74), False); [e.s(f([(x, 142), (x + 11, 108), (x + 22, 142)]), 5 * f.s, mal(PAPPE, .45), False, False) for x in range(-180, 160, 24)]; e.s(f([(-184, 104), (184, 104)]), 5 * f.s, mal(PAPPE, .45), False, False)
def geraet(e, f):
    """Der gebastelte Adapter: eckiger Filter in Tüte und Pappe, Schlauch, Socke, kreuz und quer verklebt"""
    schlauch(e, f([(20, -150), (40, -300), (170, -370), (300, -300), (330, -130), (330, 40)]), 74 * f.s); eckig(e, f); e.f(f([(-170, -130), (160, -134), (172, 20), (110, 40), (40, 10), (-60, 44), (-172, 20)]), (168, 204, 214)); [e.s(f(q), 8 * f.s, WEISS) for q in ([(-130, -100), (-110, -30), (-140, 10)], [(60, -90), (90, -30), (70, 10)])]; e.f(f([(-96, -160), (120, -172), (124, -60), (-92, -52)]), TINTE, False); e.f(f([(-88, -152), (112, -164), (116, -68), (-84, -60)]), PAPPE, False)
    g = lambda a, b, w, s: streifen(e, f([a])[0], f([b])[0], w * f.s, seed=s); g((-190, 76), (200, 40), 62, 1); g((-130, -190), (-60, 180), 56, 2); g((130, -180), (70, 176), 56, 3); g((-60, -190), (110, -150), 58, 4); socke(e, form(*f([(-30, 110)])[0], f.s * .3, False, .5)); g((-130, 150), (60, 120), 46, 5)
def kapsel(e, f, glut=0, k=1.0, boden_=True):
    """Apollo-Kapsel: Kegel, stumpfe Seite mit Hitzeschild unten"""
    M_ = lambda c: mal(c, k); e.f(f([(-58, -172), (58, -172), (204, 96), (190, 138), (0, 170), (-190, 138), (-204, 96)]), TINTE, False); p = e.f(f([(-50, -164), (50, -164), (194, 96), (-194, 96)]), M_((206, 200, 190)), False); e.in_(p, f([(20, -200), (80, 200), (300, 200), (300, -200)]), M_(SILB2), False); e.in_(p, f([(50, -200), (136, 200), (300, 200), (300, -200)]), M_(SILB3), False); [e.s(f([(-a, y), (a, y)]), 5 * f.s, M_(SILB3), False, False) for a, y in ((84, -92), (136, 0))]
    for v in (-1, 1): e.f(f([(v * 26, -62), (v * 74, -52), (v * 84, -4), (v * 26, -8)]), SCHWARZ, False); e.f(f([(v * 34, -52), (v * 66, -46), (v * 72, -14), (v * 34, -16)]), (255, 214, 110), False)
    if boden_: e.f(f([(-194, 96), (194, 96), (182, 130), (90, 152), (0, 158), (-90, 152), (-182, 130)]), M_((132, 84, 60)) if not glut else (255, 190, 90))
def schirm(e, x, y, r, zx, zy):
    """Fallschirm in Orange und Weiß"""
    for v in np.linspace(-.96, .96, 7): e.s([(x + v * r, y + r * .12), (zx, zy)], 4, TINTE, False, False)
    b = [(x + r * math.cos(a), y - r * .78 * math.sin(a)) for a in np.linspace(0, math.pi, 24)]; u = [(x - r + 2 * r * i / 12, y + r * (.16 if i % 2 else .02)) for i in range(13)]; e.s(b, 20, TINTE, True, False); p = e.f(b + u, WEISS, False)
    for i in range(3): a, c = (-.95 + i * .76), (-.95 + i * .76 + .38); e.in_(p, [(x, y - r * .9), (x + c * r, y + r * .3), (x + a * r, y + r * .3)], ORA, False)
    e.in_(p, [(x + r * .5, y - r), (x + r * .78, y + r * .3), (x + r * 2, y + r * .3), (x + r * 2, y - r)], (120, 60, 50, 255), False)
def welle(L, y, c, t=.9, a=18, n=7, w=1.1): e = P_(L, t, weg=lambda q: (26 * math.sin(q * w), 7 * math.sin(q * w * 1.5), 1, 0, 1)); e.f([(-120, 2000)] + [(x, y + a * math.sin(x * .013 * n / 4)) for x in range(-120, 1221, 30)] + [(1220, 2000)], c, False); e.s([(x, y + a * math.sin(x * .013 * n / 4)) for x in range(-120, 1221, 30)], 9, mal(c, 1.5), True, False)
def atem(L, x, y, v=1, n=7, c=(226, 242, 248), k=.6, rx=230):
    for i in range(n):
        g = E(1.08, mitte=(x, y), unschaerfe=7, weg=lambda t, i=i: (v * rx * ((t * .5 + i / n) % 1), -70 * ((t * .5 + i / n) % 1), .4 + 1.5 * ((t * .5 + i / n) % 1), .3 * (i % 3), k * min(1, 6 * ((t * .5 + i / n) % 1)) * (1 - (t * .5 + i / n) % 1))); [g.f(kreis(x + a, y + b, r), c) for a, b, r in ((0, 0, 36), (28, 8, 26), (-26, 10, 26))]; L.append(g)
def co2(e, x, y, g=190, c=WEISS): [(e.text((x + d, y + d), "CO", FB(g), q, "rm"), e.text((x + g * .08 + d, y + g * .36 + d), "2", FB(int(g * .58)), q, "lm")) for d, q in ((7, TINTE), (0, c))]
def uhr(L, x, y, r, t="", von=0, bis=1, dauer=3.0):
    e = P_(L, 1.0, (x, y)); kasten(e, x - r * .12, y - r * 1.3, x + r * .12, y - r, SILB3); kasten(e, x - r * .2, y - r * 1.36, x + r * .2, y - r * 1.2, SILB2); e.f(kreis(x, y, r * 1.12, n=50), TINTE); e.f(kreis(x, y, r * 1.08, n=50), SILB2); e.f(kreis(x, y, r, n=50), CREME); [e.s([(x + r * .8 * math.cos(a), y + r * .8 * math.sin(a)), (x + r * .93 * math.cos(a), y + r * .93 * math.sin(a))], r * .04, TINTE, False, False) for a in np.arange(0, 6.28, .5236)]
    if t: e.text((x, y + r * .42), t, FB(int(r * .26)), ROT_)
    z = P_(L, 1.0, (x, y), lambda q: (0, 0, 1, 6.283 * (von + (bis - von) * min(1, q / dauer)), 1)); z.s([(x, y + r * .16), (x, y - r * .76)], r * .07, ROT_, False, False); z.f(kreis(x, y, r * .09), TINTE)
def sitzreihe(e, y, s=1.0, aug="offen", mund="ernst"): [astro(e, form(x, y + d, s), w, aug, mund, b, name=False) for w, x, d, b in (("fred", 230, 0, 8), ("jim", 850, 0, -8), ("jack", 540, 70, 0))]


# ── Einstellungen ──
def s01():      # Lovell hält die Rolle Klebeband hoch
    L = oran(1, 1.2, k=.9); strahlen(L, 700, 560, (255, 176, 84), .2); e = P_(L, .95, (340, 800), wipp(.012, 2)); astro(e, form(320, 560, 1.2), "jim", "gross", "ernst", 15, seite=-1, mic=-1, name=False); a = P_(L, 1.1, (740, 660), lambda t: (0, 8 * math.sin(t * 2.2), 1, .05 * math.sin(t * 1.9), 1)); streifen(a, (760, 860), (250, 985), 92); rolle(a, form(740, 660, 1.06)); griff(a, 790, 850, -1, HA, ANZ, 1.0); return L
def s02():      # Rückblick: das beschädigte Schiff, Titel
    L = raum(2, 1.6); sterne(L, 60, 2); m = P_(L, .4); mond(m, 900, 470, 90); a = P_(L, 1.0, (540, 700), lambda t: (-10 * t, 0, 1, .02 * t, 1)); apollo(a, 540, 720, 1.05, -.08); return L
def s03():
    L = oran(3, 1.1, k=.9); sterne(L, 20, 3); strahlen(L, 700, 600, (255, 190, 90), .3); a = P_(L, 1.0, (540, 620), lambda t: (22 * math.sin(t * 43) * math.exp(-t * 2), 16 * math.sin(t * 37) * math.exp(-t * 2), 1, .04 * math.sin(t * 24) * math.exp(-t * 2), 1)); tank(a, form(540, 640, 1.3)); t0 = seit("ein Sauerstofftank", "explodiert"); explosion(L, 560, 620, 420, t0); truemmer(L, 560, 620, 18, 3, t0); return L
def s04():      # drei Mann in der Landefähre
    L = []; kabine(L, 4, .85, k2=.7); e = P_(L, 1.0, (540, 800), SCHW(7, .01)); sitzreihe(e, 600, 1.0); return L
def s05():      # Rettungsboot im Weltall
    L = raum(5, 1.7); sterne(L, 60, 5); m = P_(L, .3); erde(m, 170, 260, 80); a = P_(L, 1.0, (540, 700), lambda t: (14 * math.sin(t * 1.5), 16 * math.sin(t * 2.1), 1, .07 * math.sin(t * 1.7), 1)); [(a.s([(540 + v * 60, 860), (540 + v * 470, 1010)], 24, TINTE, False, False), a.s([(540 + v * 60, 860), (540 + v * 470, 1010)], 15, HOLZ, False, False)) for v in (-1, 1)]; [maennlein(a, form(540 + (i - 1) * 200, 760, .95), w, "steht") for i, w in enumerate(("jim", "fred", "jack"))]
    p = a.f([(100, 800), (980, 800), (890, 1000), (700, 1050), (380, 1050), (190, 1000)], ORA); a.in_(p, [(0, 920), (1080, 920), (1080, 1200), (0, 1200)], mal(ORA, .6), False); a.s([(90, 802), (990, 802)], 28, CREME, False, False); a.text((540, 890), "APOLLO 13", FB(92), WEISS); return L
def s06():      # um den Mond nach Hause
    L = raum(6, 1.5); sterne(L, 60, 6); e = P_(L, .7); mond(e, 790, 370, 130); erde(e, 250, 950, 150); q = kurve([(390, 860), (520, 560), (640, 270), (800, 170), (960, 270), (980, 430), (850, 580), (640, 720), (410, 930)], False); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; P = lambda u: np.array((np.interp(u * c[-1], c, q[:, 0]), np.interp(u * c[-1], c, q[:, 1]))); d = P_(L, .7); [d.s([P(u), P(u + .012)], 11, SENF, False, False) for u in np.arange(.02, .97, .026)]
    def w(t): u = .28 + .62 * weich(t / 3.2); a, b = P(u), P(u + .01); return (a[0] - 540, a[1] - 700, 1, math.atan2(b[1] - a[1], b[0] - a[0]) - math.pi, 1)
    apollo(P_(L, .7, (540, 700), w), 540, 700, .3, 0, loch=True); return L
def s07():      # alles abgeschaltet
    L = neu((52, 62, 74), (16, 20, 30), 7, 1.0, k=.25); e = P_(L, 1.0, (540, 600)); kasten(e, 90, 170, 990, 1050, TINTE); kasten(e, 104, 184, 976, 1036, (84, 96, 104))
    for i, t in enumerate(("LICHT", "HEIZUNG", "COMPUTER", "NAVIGATION")):
        y = 290 + 200 * i; e.text((180, y), t, FB(84), WEISS, "lm"); e.f(kreis(870, y, 62), TINTE); e.f(kreis(870, y, 50), (60, 66, 72)); t0 = .2 + .42 * i; l = P_(L, 1.01, (870, y), lambda q, t0=t0: (0, 0, 1, 0, 1 if q < t0 else 0)); l.f(kreis(870, y, 50), (255, 214, 100)); l.f(kreis(858, y - 12, 20), WEISS); k = P_(L, 1.02, (870, y), auf_(t0, .15)); k.text((870, y - 3), "AUS", FB(46), (240, 110, 90))
    return L
def s08():      # Kälte
    L = eis(8, .95); e = P_(L, 1.0, (420, 800), lambda t: (5 * math.sin(t * 46), 0, 1, .006 * math.sin(t * 39), 1)); f = form(420, 590, 1.3); astro(e, f, "fred", "eng", "schmerz", 0, name=False); [e.f(f([(v * 12 - 9, 70), (v * 12 + 9, 70), (v * 12, 100)]), (210, 240, 250), False) for v in (-1, 1)]; atem(L, 480, 760)
    t = P_(L, 1.08, (880, 560)); t.s([(880, 300), (880, 800)], 104, TINTE, True, False); t.s([(880, 304), (880, 796)], 84, WEISS, True, False); t.f(kreis(880, 840, 82), TINTE); t.f(kreis(880, 840, 70), (70, 130, 200)); t.s([(880, 840), (880, 690)], 34, (70, 130, 200), False, False); [t.s([(900, y), (918, y)], 6, TINTE, False, False) for y in range(330, 780, 50)]; return L
def s09():      # Wasser an den Wänden
    L = eis(9, .7); e = P_(L, .8); tafel_(e, 60, 130, 1020, 1120, 9, (70, 100, 122)); r = np.random.default_rng(9)
    for i in range(16):
        x, y, s_, v, ph = r.uniform(90, 990), r.uniform(150, 700), r.uniform(.8, 1.6), r.uniform(90, 200), r.uniform(0, 1); d = P_(L, 1.05, (x, y), lambda t, v=v, ph=ph: (0, v * t, 1, 0, 1)); d.s([(x, y - 210 * s_), (x, y)], 11 * s_, (186, 224, 240)); d.f([(x, y - 40 * s_), (x + 26 * s_, y + 12 * s_), (x, y + 38 * s_), (x - 26 * s_, y + 12 * s_)], TINTE); d.f([(x, y - 30 * s_), (x + 20 * s_, y + 12 * s_), (x, y + 30 * s_), (x - 20 * s_, y + 12 * s_)], (150, 210, 236)); d.f(kreis(x - 6 * s_, y + 8 * s_, 5 * s_), WEISS)
    return L
def s10():      # ein kleines Glas
    L = tuer_(10, 1.0); strahlen(L, 540, 640, (100, 184, 180), .06); e = P_(L, 1.0, (540, 700), wipp(.02, 2)); e.f([(400, 420), (680, 420), (650, 860), (430, 860)], TINTE, False); e.f([(412, 428), (668, 428), (640, 848), (440, 848)], (214, 236, 240), False); p = e.f([(424, 600), (656, 600), (640, 848), (440, 848)], (64, 146, 200), False); e.in_(p, [(590, 560), (680, 560), (680, 860), (570, 860)], (36, 96, 150), False); e.s([(444, 460), (460, 790)], 17, WEISS, False, False); [finger(e, [(760, 620 + i * 62), (640, 612 + i * 62), (560, 620 + i * 62)], 54, HA["h"]) for i in range(3)]; arm(e, [(1200, 1000), (980, 820), (800, 700)], 170, ANZ); e.f(kreis(770, 690, 96, 104), HA["h"])
    plakette(L, "1 Glas am Tag", 250, 96, 320, .5); return L
def s11():      # unsichtbare Gefahr
    L = neu((92, 98, 74), (30, 34, 32), 11, 1.0, k=.4); w = E(.5, mitte=(540, 500), unschaerfe=16, weg=lambda t: (20 * math.sin(t), 0, 1 + .05 * t, .03 * t, .75)); [w.f(kreis(x, y, r), (150, 160, 84)) for x, y, r in ((180, 300, 130), (330, 220, 120), (540, 190, 140), (740, 230, 130), (900, 330, 140), (960, 520, 100), (110, 480, 100))]; L.append(w); e = P_(L, 1.0, (540, 800), lambda t: (18 * math.sin(t * 2.4), 0, 1, .02 * math.sin(t * 2.4), 1)); astro(e, form(540, 620, 1.3), "jack", "gross", "ernst", -14); k = P_(L, 1.1, (860, 400), lambda t: (0, 0, 1 + .05 * math.sin(t * 5), 0, 1)); [k.text((890 + d, 400 + d), "?", FB(300), c) for d, c in ((9, TINTE), (0, WEISS))]; [k.text((180 + d, 400 + d), "?", FB(240), c) for d, c in ((9, TINTE), (0, WEISS))]; return L
def s12():      # CO2 steigt
    L = neu((110, 112, 70), (40, 42, 34), 12, 1.0, k=.4); e = P_(L, 1.0, (330, 800), lambda t: (0, 0, 1 + .012 * math.sin(t * 2.6), 0, 1)); astro(e, form(300, 620, 1.15), "jim", "eng", "auf", 12, seite=-1, mic=0, name=False); atem(L, 400, 765, 1, 8, (186, 190, 110), .75, 300); k = P_(L, 1.08, (840, 600)); kasten(k, 760, 330, 920, 1010, TINTE); kasten(k, 774, 344, 906, 996, (60, 64, 62)); co2(k, 860, 240, 150)
    for i in range(7): c = (GRUEN, GRUEN, SENF, SENF, ORA, ROT_, ROT_)[i]; b = P_(L, 1.09, (840, 950 - i * 92), lambda t, i=i: (0, 0, 1, 0, 1 if t > i * .55 - .3 else 0)); kasten(b, 786, 916 - i * 92, 894, 984 - i * 92, c)
    return L
def s13():      # runder Filter
    L = tuer_(13, 1.1); strahlen(L, 540, 600, (110, 196, 186), .08); e = P_(L, 1.0, (540, 620), wipp(.015, 2)); rund_(e, form(540, 620, 1.6)); schild(e, form(540, 660, 1.0, False, -.03), "Filter", 180, 66, 104)
    for i in range(4): g = E(1.05, mitte=(540, 330), unschaerfe=6, weg=lambda t, i=i: (60 * (i - 1.5) * (1 - (t * .8 + i / 4) % 1), 210 * ((t * .8 + i / 4) % 1) - 100, 1 - .5 * ((t * .8 + i / 4) % 1), 0, .8 * math.sin(math.pi * ((t * .8 + i / 4) % 1)))); [g.f(kreis(540 + a, 300 + b, 38), (186, 190, 110)) for a, b in ((0, 0), (34, 10), (-34, 10))]; L.append(g)
    return L
def s14():      # reicht nicht für drei
    L = rotl(14, 1.0); e = P_(L, 1.0, (540, 400)); [rund_(e, form(x, 380, .8)) for x in (370, 710)]; m = P_(L, 1.0, (540, 850)); [maennlein(m, form(240 + 300 * i, 880, .8), w, "steht") for i, w in enumerate(("jim", "jack", "fred"))]; t0 = seit("aber die in", "reichen nicht"); [haken(P_(L, 1.05, (x + 74, 690), auf_(.3 + .25 * i, .2)), x + 74, 690, 40) for i, x in enumerate((240, 540))]; kreuz(P_(L, 1.05, (914, 690), auf_(t0, .15)), 914, 690, 44, WEISS, 26); return L
def s15():      # Vorrat im großen Schiff
    L = []; kabine(L, 15, 1.05); e = P_(L, 1.0, (540, 620)); kasten(e, 170, 220, 910, 1040, TINTE); kasten(e, 186, 236, 894, 1024, (40, 48, 58)); [(eckig(e, form(x, y, .74))) for y in (880, 630, 380) for x in (360, 680)]; [kasten(e, 186, y, 894, y + 18, SILB2) for y in (504, 754, 1006)]; return L
def s16():      # eckig passt nicht in rund
    L = senf(16, 1.1); e = P_(L, .9, (540, 700)); kasten(e, 90, 620, 990, 1060, TINTE); kasten(e, 104, 634, 976, 1046, (120, 132, 138)); e.f(kreis(540, 830, 178, 150, 40), TINTE); e.f(kreis(540, 830, 160, 133, 40), SILB3); e.f(kreis(540, 838, 140, 114, 40), SCHWARZ); [e.f(kreis(540 + 205 * math.cos(a), 830 + 174 * math.sin(a), 12), SILB3) for a in np.arange(.2, 6.4, .785)]
    def w(t): u = (t * 1.1) % 1; return (0, 150 * weich(u / .3) if u < .3 else 150 - 150 * weich((u - .3) / .5), 1, .06 * math.sin(t * 3), 1)
    k = P_(L, 1.1, (540, 400), w); eckig(k, form(530, 400, 1.15)); t_ = P_(L, 1.12, (210, 540), auf_(.35)); schild(t_, form(210, 330, 1, False, -.05), "eckig", 130, 50, 78); r_ = P_(L, 1.12, (850, 940), auf_(seit("Nur sind die", "rund"))); schild(r_, form(850, 960, 1, False, .04), "rund", 120, 50, 78); return L
def s17():      # Ingenieure sammeln Material
    L = []; kontrolle(L, 17, 1.3).text((540, 268), "HOUSTON", FB(110), CREME)
    for i, (x, a, v) in enumerate(((270, "grau", 1), (820, "x", -1))): e = P_(L, .9, (x, 900), wipp(.02, 2.6, i * 2)); lotse(e, form(x, 610, .95), a, "offen", "ernst", 12 * v, brille=i == 0, kraw=(ORA, TUERK)[i])
    b = P_(L, 1.1, (540, 930), lambda t: (0, 5 * math.sin(t * 6), 1, 0, 1)); schlauch(b, [(440, 900), (420, 760), (520, 690), (590, 780)], 50); socke(b, form(680, 800, .34, False, .2)); b.f([(300, 850), (790, 850), (750, 1100), (340, 1100)], TINTE, False); b.f([(314, 862), (776, 862), (738, 1088), (352, 1088)], PAPPE, False); b.text((545, 960), "an Bord", FB(88), TINTE); return L
def s18():      # Tisch von oben
    L = neu((150, 98, 64), (84, 48, 40), 18, 1.0, k=.4); e = P_(L, .6); [e.s([(-20, y), (1100, y + 8)], 7, (92, 54, 42), False, False) for y in range(120, 1100, 130)]
    T_ = [lambda e: schlauch(e, [(140, 260), (300, 200), (360, 320), (230, 420), (330, 500)], 58), lambda e: rolle(e, form(780, 330, .68)), lambda e: pappe(e, form(290, 700, .72, False, -.1)), lambda e: tuete(e, form(560, 590, .62, False, .1)), lambda e: socke(e, form(800, 740, .6, False, .1)), lambda e: (blatt(e, form(500, 920, .36, False, .06), 360, 260), e.text((500, 920), "Checkliste", FB(54), ROT_))]
    for i, g in enumerate(T_): m = ((280, 350), (780, 330), (290, 700), (560, 590), (800, 740), (500, 920))[i]; g(P_(L, 1.0 + .01 * i, m, auf_(.05 + .3 * i, .22)))
    return L
def s19():      # Rätsel: eckig zu rund, Zeit läuft
    L = tuer_(19, .95); strahlen(L, 540, 560, (70, 156, 156), .1); e = P_(L, 1.0, (540, 500)); eckig(e, form(220, 760, .85)); rund_(e, form(860, 770, .85)); q = P_(L, 1.05, (540, 760), lambda t: (0, 0, 1 + .09 * math.sin(t * 6), 0, 1)); [q.text((540 + d, 760 + d), "?", FB(360), c) for d, c in ((10, TINTE), (0, SENF))]; uhr(L, 540, 370, 165, "", 0, 2, 3.0); return L
def s20():      # Anleitung vorlesen
    L = []; kontrolle(L, 20, 1.2); g = P_(L, 1.0, (540, 800), wipp(.012, 2.2)); lotse(g, form(540, 520, 1.25), "grau", "eng", "auf", -4); b = P_(L, 1.1, (540, 950)); f = form(540, 960, .9); blatt(b, f, 330, 200); ft(b, f, 0, -120, "Bauanleitung", 84, ROT_); boegen(b, 290, 930, 500, 50, 3, TINTE, 2, 6); [(b.f(kreis(540 + v * 300, 1010, 54, 62), SCHWARZ), b.f(kreis(540 + v * 300, 1010, 47, 55), HR["h"])) for v in (-1, 1)]; return L
def s21():      # über Funk ins All
    L = raum(21, 1.6); sterne(L, 60, 21); e = P_(L, .7); erde(e, 170, 920, 230); a = P_(L, 1.0, (820, 330), SCHW(8)); faehre(a, form(830, 320, 1.0, False, .1))
    for i in range(3): x, y = 350 + 165 * i, 760 - 150 * i; z = P_(L, 1.05, (x, y), auf_(.1 + .5 * i, .2)); z.f(kreis(x, y, 78), TINTE); z.f(kreis(x, y, 68), (SENF, ORA, TUERK)[i]); z.text((x, y - 4), str(i + 1), FB(108), TINTE if i < 1 else WEISS)
    return L
def s22():      # Lovell, Jahrzehnte später
    L = crem(22, .95); w = P_(L, .4); quad(w, form(810, 340), -170, -180, 170, 180, (110, 70, 48), 10); quad(w, form(810, 340), -140, -150, 140, 150, ALL_, 0); mond(w, 810, 340, 96); e = P_(L, 1.0, (440, 800), wipp(.012, 1.7)); f = form(430, 590, 1.3); C = dict(HA, h=(236, 194, 164), b=(190, 186, 180)); hals(e, f, C); gewand(e, f, (52, 66, 92), 1); kopf(e, f, C, 1, "offen", "froh", 8, 1.03, alt=True); haare(e, f, "jim"); p = e.f(f([(-116, -46), (-132, -116), (-90, -180), (0, -200), (90, -180), (132, -116), (116, -46), (106, -98), (66, -146), (0, -134), (-66, -146), (-106, -98)]), (214, 212, 206)); e.rillen(p, 1.1, 28, 7, (150, 148, 144), 0, .5, 5); schild(P_(L, 1.1, (800, 640), auf_(.5)), form(790, 620, 1, False, -.03), "Jim Lovell", 220, 56, 80); return L
def s23():      # Zitat: Schlauch, Klebeband, Socke
    L = oran(23, 1.1); strahlen(L, 540, 480, (250, 166, 90), .08); a = lambda p: seit("Schlauch Klebeband und", p) - .1; schlauch(P_(L, 1.0, (200, 480), auf_(0, .2)), [(110, 690), (110, 420), (250, 320), (320, 450), (240, 560), (300, 690)], 70); rolle(P_(L, 1.02, (540, 380), auf_(seit("Schlauch Klebeband und", "Klebeband und eine") - .1, .2)), form(570, 380, .78)); socke(P_(L, 1.03, (850, 520), auf_(a("alte Socke"), .2)), form(830, 540, .74)); return L
def s24():      # Pappe und Tüte
    L = avo(24, 1.1); strahlen(L, 540, 560, (176, 184, 108), .06); pappe(P_(L, 1.0, (310, 560), auf_(.25, .25)), form(310, 480, 1.05, False, -.08)); tuete(P_(L, 1.03, (760, 700), auf_(seit("Dazu kommen noch", "Plastiktüte") - .1, .25)), form(760, 760, 1.15, False, .06)); return L
def s25():      # das Gebilde
    L = senf(25, 1.1); strahlen(L, 540, 680, (252, 214, 130), .15); geraet(P_(L, 1.0, (540, 740), lambda t: (0, 5 * math.sin(t * 2), 1, .03 * math.sin(t * 2.1), 1)), form(490, 740, 1.45)); return L
def s26():      # es funktioniert
    L = tuer_(26, 1.1); strahlen(L, 540, 600, (110, 196, 186), .2); e = P_(L, .95, (540, 800), wipp(.015, 4)); astro(e, form(350, 540, 1.15), "jim", "offen", "lach", 12, name=False, seite=-1, mic=-1); geraet(P_(L, 1.05, (770, 840), lambda t: (0, 9 * math.sin(t * 5), 1, .02 * math.sin(t * 4), 1)), form(730, 860, .8)); h = P_(L, 1.1, (880, 420), auf_(.35)); h.f(kreis(860, 380, 110), TINTE); h.f(kreis(860, 380, 98), WEISS); haken(h, 860, 380, 58); return L
def s27():      # der Wert sinkt
    L = avo(27, 1.0); e = P_(L, 1.0, (540, 600)); x, y, r = 540, 600, 350; e.f(kreis(x, y, r * 1.1, n=50), TINTE); e.f(kreis(x, y, r, n=50), CREME); [e.s([(x + r * .8 * math.cos(a), y + r * .8 * math.sin(a)) for a in np.linspace(p, q, 9)], 44, c, True, False) for p, q, c in ((math.pi * .85, math.pi * 1.25, GRUEN), (math.pi * 1.28, math.pi * 1.7, SENF), (math.pi * 1.73, math.pi * 2.15, ROT_))]; co2(e, 560, 780, 130, TINTE); nadel_(L, x, y, r * .92, lambda t: (0, 0, 1, 1.55 - 2.75 * weich((t - .2) / 1.3) + .03 * math.sin(t * 17), 1)); return L
def s28():      # zurück an der Erde
    L = raum(28, 1.7); sterne(L, 50, 28, 500); e = P_(L, .5); erde(e, 540, 1180, 620); k = P_(L, 1.0, (300, 400), lambda t: (16 * t, 22 * t, 1, .02 * t, 1)); kapsel(k, form(330, 400, .7, False, -.7)); b = P_(L, 1.1, (790, 360), auf_(.3)); f = form(790, 370, .55, False, .04); blatt(b, f, 320, 340); b.f(f([(-320, -340), (320, -340), (320, -170), (-320, -170)]), ROT_, False); ft(b, f, 0, -260, "April 1970", 104, WEISS); ft(b, f, 0, 80, "17", 360, TINTE); return L
def feuer_(L, x, y, s=1.0, n=9, d=0.0, t=.95):
    """Glühende Luft, die vom Hitzeschild nach oben wegzieht"""
    for k, (c, g) in enumerate(((ROT_, 1.0), (ORA, .78), (SENF, .55))): e = P_(L, t, (x, y), lambda q, k=k: (5 * math.sin(q * 31 + k), 7 * math.sin(q * 27 + k * 2), 1 + .03 * math.sin(q * 23 + k), .012 * math.sin(q * 19 + k), 1)); f = form(x, y, s * (.72 + .28 * g), False, d); e.f(f([(0, 230 * g), (-170 * g - 60, 190 * g), (-250 * g - 30, 40), (-270 * g, -170), (-330 * g, -560 * g), (-170 * g, -330 * g), (-120 * g, -760 * g), (0, -420 * g), (110 * g, -820 * g), (170 * g, -340 * g), (320 * g, -600 * g), (270 * g, -170), (250 * g + 30, 40), (170 * g + 60, 190 * g)]), c)
def s29():      # Eintritt in die Atmosphäre
    L = neu((18, 30, 62), (170, 74, 50), 29, 1.2, k=.5, y=900, c=(255, 150, 80)); sterne(L, 30, 29, 420); d = .5; feuer_(L, 560, 680, .8, d=d); kapsel(P_(L, 1.0, (560, 680), lambda t: (4 * math.sin(t * 37), 4 * math.sin(t * 29), 1, .01 * math.sin(t * 21), 1)), form(560, 680, .95, False, d), 1); schein_(L, 490, 830, 460, .6, 1.05, (255, 170, 80)); return L
def s30():      # Funk fällt aus
    L = neu((28, 50, 76), (16, 24, 40), 30, 1.1, k=.3); sterne(L, 40, 30, 700); e = P_(L, 1.0, (360, 800)); e.f([(300, 1100), (350, 760), (410, 760), (460, 1100)], TINTE, False); e.f([(314, 1100), (358, 770), (402, 770), (446, 1100)], SILB2, False); f = form(400, 640, 1.25, False, -.6); e.s(f([(0, 0), (150, 0)]), 20, TINTE, False, False); e.f(f([(0, -190), (60, -110), (80, 0), (60, 110), (0, 190), (-60, 110), (-80, 0), (-60, -110)]), TINTE); e.f(f([(0, -178), (48, -100), (66, 0), (48, 100), (0, 178), (-52, 100), (-70, 0), (-52, -100)]), SILBER); e.f(f([(10, -160), (44, -90), (58, 0), (44, 90), (10, 160), (0, 90), (-4, 0), (0, -90)]), SILB3); e.f(f(kreis(155, 0, 20)), ROT_)
    t0 = 1.0
    for i in range(3): w = P_(L, 1.05, (640, 470), lambda t, i=i: (0, 0, 1, 0, max(0, 1 - weich((t - t0) / .35)) * (.5 + .5 * math.sin(t * 7 - i)))); r = 90 + 80 * i; w.s([(560 + r * math.cos(a), 530 + r * math.sin(a)) for a in np.linspace(-1.25, .05, 12)], 20, SENF, True, False)
    k = P_(L, 1.1, (790, 400), auf_(t0 + .1)); kreuz(k, 800, 390, 90, ROT_, 44); return L
def s31():      # Hitzeschild mit Riss
    L = rotl(31, 1.0); strahlen(L, 540, 600, (170, 46, 36), .06); e = P_(L, 1.0, (540, 620), wipp(.01, 2)); e.f(kreis(540, 620, 390, n=60), TINTE); p = e.f(kreis(540, 620, 374, n=60), (150, 98, 66)); e.in_(p, kreis(680, 740, 380, n=50), (106, 64, 50)); [e.s(kreis(540, 620, r, n=50) + [(540 + r, 620)], 6, (96, 56, 44), True, False) for r in (90, 180, 270)]; [e.s([(540 + 90 * math.cos(a), 620 + 90 * math.sin(a)), (540 + 366 * math.cos(a), 620 + 366 * math.sin(a))], 6, (96, 56, 44), False, False) for a in np.arange(0, 6.28, .5236)]; e.text((540, 330), "Hitzeschild", FB(88), CREME)
    r_ = P_(L, 1.02, (540, 620), auf_(seit("Diesmal weiß aber", "Hitzeschild") - .1, .2)); r_.s([(760, 400), (660, 500), (690, 580), (560, 660), (600, 760), (480, 880)], 34, SCHWARZ, False); [r_.s(q, 17, SCHWARZ, False) for q in ([(660, 500), (560, 490)], [(560, 660), (430, 640)], [(600, 760), (710, 800)])]; q = P_(L, 1.1, (300, 640), auf_(1.2)); [q.text((310 + d, 700 + d), "?", FB(380), c) for d, c in ((10, TINTE), (0, WEISS))]; return L
def s32():      # verglühen
    L = oran(32, 1.1, k=1.0); strahlen(L, 540, 640, (255, 170, 70), .5); feuer_(L, 540, 700, 1.15); kapsel(P_(L, 1.0, (540, 700), lambda t: (9 * math.sin(t * 41), 9 * math.sin(t * 33), 1, .03 * math.sin(t * 25), 1)), form(540, 700, 1.1), 1, .4); schein_(L, 540, 860, 520, .8, 1.05, (255, 190, 90)); return L
def s33():      # Swigert am Funk
    L = []; kabine(L, 33, .8, k2=.6); L.append(licht(200, 500, 700, (255, 140, 70), .6)); e = P_(L, 1.0, (540, 800), lambda t: (3 * math.sin(t * 27), 3 * math.sin(t * 23), 1 + .02 * t, 0, 1)); astro(e, form(540, 570, 1.45), "jack", "offen", "ernst", 4); return L
def s34():      # alle drei im Anflug
    L = neu((96, 60, 56), (30, 24, 36), 34, 1.1, k=.5, c=(255, 160, 90)); e = P_(L, .95, (540, 700), lambda t: (3 * math.sin(t * 25), 3 * math.sin(t * 29), 1, 0, 1)); [e.f([(x - 130, 1100), (x - 130, 330), (x - 80, 240), (x + 80, 240), (x + 130, 330), (x + 130, 1100)], (72, 66, 70)) for x in (200, 540, 880)]; [astro(e, form(x, 470, .84), w, "offen", m, b, name=False, mic=1) for w, x, m, b in (("fred", 200, "ernst", 6), ("jack", 540, "froh", 0), ("jim", 880, "ernst", -6))]; return L
def s35():      # Houston hört zu
    L = []; kontrolle(L, 35, 1.25); e = P_(L, 1.0, (540, 700), wipp(.008, 1.5)); [lotse(e, form(x, y, s_), a, au, "ernst", b, brille=br, kraw=k) for x, y, s_, a, au, b, br, k in ((210, 420, .8, "x", "gross", 8, False, TUERK), (870, 420, .8, "fred", "offen", -8, True, SENF), (540, 500, .95, "grau", "gross", 0, True, ORA))]; return L
def s36():      # wie ein Abschied
    L = neu((58, 78, 98), (18, 24, 38), 36, 1.0, k=.3); w = P_(L, .5); p = fenster(w, 800, 400, 190); w.in_(p, kreis(800, 660, 230, n=40), (48, 122, 178)); kapsel(P_(L, .55, (800, 360), lambda t: (-10 * t, 14 * t, 1 - .1 * t, 0, 1)), form(810, 360, .24, False, .5)); e = P_(L, 1.0, (360, 800), wipp(.01, 1.2)); lotse(e, form(350, 640, 1.2), "x", "zu", "ernst", 0, seite=-1, brille=False, kraw=ROT_); return L
def s37():      # Leitung tot
    L = neu((20, 40, 44), (8, 14, 20), 37, 1.0, k=.2); e = P_(L, 1.0, (540, 560)); kasten(e, 90, 240, 990, 920, TINTE); kasten(e, 106, 256, 974, 904, SILB3); p = e.f([(150, 300), (540, 284), (930, 300), (944, 580), (930, 860), (540, 876), (150, 860), (136, 580)], (10, 46, 44)); [e.in_(p, [(x, 250), (x + 4, 250), (x + 4, 900), (x, 900)], (22, 78, 74), False) for x in range(180, 940, 76)]; [e.in_(p, [(100, y), (980, y), (980, y + 4), (100, y + 4)], (22, 78, 74), False) for y in range(330, 880, 76)]
    w = P_(L, 1.01, (540, 580), lambda t: (0, 0, 1, 0, 1 if t < .45 else 0)); r = np.random.default_rng(3); w.s([(150 + i * 26, 580 + (r.uniform(60, 190) if i % 2 else -r.uniform(60, 190))) for i in range(31)], 12, (120, 255, 190), False, False); g = P_(L, 1.01, (540, 580), lambda t: (0, 0, 1, 0, 1 if t >= .45 else 0)); g.s([(146, 580), (934, 580)], 13, (120, 255, 190), False, False); schild(P_(L, 1.1, (540, 750), auf_(.7)), form(540, 750, 1, False, -.03), "keine Verbindung", 360, 60, 84, ROT_); return L
def s38():      # drei Minuten
    L = eis(38, .8); uhr(L, 540, 620, 350, "3 Minuten", 0, 3, 3.5); return L
def s39():      # Houston ruft, keine Antwort
    L = []; kontrolle(L, 39, 1.0); e = P_(L, 1.0, (400, 800), lambda t: (0, 0, 1 + .02 * weich(t / .2), 0, 1)); lotse(e, form(360, 620, 1.25), "grau", "gross", "auf", 12, seite=-1); blase(P_(L, 1.1, (780, 300), lambda t: (0, 0, .3 + .7 * weich(t / .2), 0, 1)), 560, 170, 1010, 370, 560, 560); P_(L, 1.11, (780, 270), auf_(0, .2)).text((785, 264), "Apollo 13?", FB(88), TINTE); t0 = seit("Houston ruft", "keine Antwort"); b = P_(L, 1.1, (850, 720), auf_(t0)); kasten(b, 730, 620, 990, 900, TINTE); kasten(b, 742, 632, 978, 888, HOLZ); [b.s([(770, y), (950, y)], 13, (130, 90, 60), False, False) for y in range(668, 870, 36)]; b.text((860, 965), "…", FB(150), WEISS); return L
def s40():      # die vierte Minute
    L = eis(40, .55); w = P_(L, .8, (540, 420)); w.f(kreis(540, 420, 262, n=50), TINTE); w.f(kreis(540, 420, 244, n=50), CREME); [w.text((540 + 192 * math.sin(k * .5236), 420 - 192 * math.cos(k * .5236)), str(k), FB(52), TINTE) for k in range(1, 13)]; z = P_(L, .81, (540, 420), lambda t: (0, 0, 1, math.floor(t * 2) * .10472 * 2 - 1, 1)); z.s([(540, 470), (540, 240)], 11, ROT_, False, False); z2 = P_(L, .81); z2.s([(540, 420), (620, 330)], 20, TINTE, False, False); z2.s([(540, 420), (500, 250)], 15, TINTE, False, False); z2.f(kreis(540, 420, 17), TINTE)
    e = P_(L, 1.0, (540, 1000)); [rueck(e, x, 900, 1.15, h) for x, h in ((190, (60, 42, 34)), (540, (150, 146, 140)), (890, (120, 74, 42)))]; return L
def s41():      # Swigerts Stimme aus dem Lautsprecher
    L = senf(41, 1.15, k=.9); strahlen(L, 540, 600, (255, 216, 120), .3); e = P_(L, 1.0, (540, 640), lambda t: (4 * math.sin(t * 33), 0, 1 + .015 * math.sin(t * 21), 0, 1)); kasten(e, 300, 380, 780, 940, TINTE); kasten(e, 314, 394, 766, 926, HOLZ); e.f(kreis(540, 640, 196, n=50), TINTE); e.f(kreis(540, 640, 180, n=50), SILB3); [e.f(kreis(540 + 34 * i, 640 + 34 * j, 9), SILBER) for i in range(-4, 5) for j in range(-4, 5) if i * i + j * j < 21]; e.text((540, 882), "FUNK", FB(64), CREME); [funk(L, 540 + v * 260, 640, 90, v, 3, ROT_) for v in (-1, 1)]; b = P_(L, 1.12, (540, 250), auf_(.5)); blase(b, 290, 150, 790, 320, 540, 420); b.text((540, 228), "Swigert!", FB(104), TINTE); return L
def s42():      # auf den Bildschirmen
    L = []; kontrolle(L, 42, 1.25); s_ = P_(L, .6, (540, 400)); kasten(s_, 130, 150, 950, 690, TINTE); kasten(s_, 146, 166, 934, 674, (120, 190, 214)); [schirm(s_, x, y, 98, 540, 540) for x, y in ((400, 340), (680, 340), (540, 290))]; kapsel(s_, form(540, 580, .3)); l = E(.7, True, flacker=.3); l.schein(540, 420, 640, (200, 240, 255), .3); L.append(l)
    for i, x in enumerate((170, 420, 670, 920)): e = P_(L, 1.0, (x, 1000), lambda t, i=i: (0, -46 * abs(math.sin(t * 5 + i)) * weich((t - .3) / .3), 1, 0, 1)); [e.s([(x + v * 90, 950), (x + v * 120, 780), (x + v * 90, 660)], 44, (236, 232, 220), True, False) for v in (-1, 1)]; [e.f(kreis(x + v * 90, 645, 30), HR["h"]) for v in (-1, 1)]; rueck(e, x, 870, .95, ((60, 42, 34), (150, 146, 140), (120, 74, 42), (30, 26, 30))[i])
    return L
def s43():      # drei Fallschirme über dem Pazifik
    L = see(43, 1.15); w = P_(L, .2); [[w.f(kreis(x + a * 60, y + abs(a) * 16, 58 - abs(a) * 12, 34), (238, 244, 240)) for a in (-1, 0, 1)] for x, y in ((170, 560), (920, 640), (860, 200))]; a = P_(L, 1.0, (540, 500), lambda t: (14 * math.sin(t * 1.2), 26 * t - 20, 1, .035 * math.sin(t * 1.3), 1)); [schirm(a, x, y, 190, 540, 700) for x, y in ((310, 400), (770, 400), (540, 300))]; kapsel(a, form(540, 790, .62)); welle(L, 1000, MEER, .7); welle(L, 1070, MEER2, 1.1, 24); return L
def s44():      # alle drei leben
    L = see(44, 1.15); strahlen(L, 540, 560, (170, 222, 232), .1); welle(L, 760, MEER, .5); b = P_(L, .7); kasten(b, -80, 890, 1160, 2000, SILB3); kasten(b, -80, 890, 1160, 906, SILB2)
    [astro(P_(L, 1.0 + .03 * i, (x, 900), lambda t, i=i: (0, -14 * abs(math.sin(t * 4 + i)), 1, .02 * math.sin(t * 3 + i), 1)), form(x, y, .98), w, "offen", "lach", bx, name=False, mic=0) for i, (w, x, y, bx) in enumerate((("fred", 220, 520, 8), ("jim", 860, 520, -8), ("jack", 540, 580, 0)))]; return L
def s45():      # der Mond bleibt fern
    L = raum(45, 1.3); sterne(L, 60, 45); m = P_(L, .3); mond(m, 540, 400, 210); schein_(L, 540, 400, 520, .35, .35, (210, 220, 220)); w = P_(L, .8); w.f([(-80, 950), (300, 900), (700, 920), (1160, 970), (1160, 2000), (-80, 2000)], (18, 30, 36)); e = P_(L, 1.0); [figur(e, x, 1040, .85, c, h) for x, c, h in ((300, (70, 92, 120), HAAR), (540, (120, 84, 60), (50, 36, 36)), (780, (84, 104, 84), (110, 72, 44)))]; return L
def s46():      # erfolgreicher Fehlschlag
    L = crem(46, 1.05); e = P_(L, 1.0, (540, 560), wipp(.006)); f = form(540, 600, 1.0, False, .02); blatt(e, f, 390, 420); ft(e, f, 0, -310, "NASA", 130, (30, 60, 120)); ft(e, f, 0, -180, "Apollo 13", 104); apollo(e, 540, 590, .55, -.1, loch=True); T0 = "Bei der NASA"; t0 = seit(T0, "erfolgreichen Fehlschlag"); g = form(540, 840, 1.0, False, -.08)
    for dy, t, c, tt, b in ((-68, "erfolgreicher", (70, 140, 70), t0, 320), (74, "FEHLSCHLAG", ROT_, seit(T0, "Fehlschlag"), 350)): s_ = P_(L, 1.1, (540, 840 + dy), lambda q, tt=tt: (0, 0, 1 + 1.2 * (1 - weich((q - tt) / .15)), 0, 1 if q > tt else 0)); s_.f(g([(-b, dy - 62), (b, dy - 62), (b, dy + 62), (-b, dy + 62)]), c, False); ft(s_, g, 0, dy - 5, t, 96, WEISS)
    return L
def s47():      # Ken Mattingly blieb zu Hause
    L = avo(47, .95); w = P_(L, .5, (780, 420)); quad(w, form(790, 430), -210, -250, 210, 250, WEISS, 12); quad(w, form(790, 430), -185, -225, 185, 225, (26, 42, 70), 0); mond(w, 840, 330, 62); [stern(w, x, y, 12) for x, y in ((660, 280), (700, 520), (900, 560))]; kasten(w, 783, 200, 797, 660, WEISS); kasten(w, 600, 425, 980, 439, WEISS); e = P_(L, 1.0, (350, 800), wipp(.01, 1.5)); f = form(350, 590, 1.25); C = dict(HA, h=(244, 204, 176)); hals(e, f, C); gewand(e, f, (150, 66, 52)); kopf(e, f, C, 1, "offen", "ernst", 16, .97); haare(e, f, "ken"); schild(P_(L, 1.1, (760, 860), auf_(.4)), form(750, 880, 1, False, -.03), "Ken Mattingly", 270, 58, 80); return L
def s48():      # er plant die Rückkehr
    L = []; kontrolle(L, 48, 1.25); g = P_(L, 1.0, (400, 800), wipp(.012, 2)); f = form(360, 560, 1.2); C = dict(HA, h=(244, 204, 176)); hals(g, f, C); overall(g, f, None, (236, 232, 220)); g.f(f([(-26, 262), (26, 262), (18, 320), (46, 760), (-46, 760), (-18, 320)]), TUERK, False); kopf(g, f, C, 1, "eng", "ernst", 14, .97); haare(g, f, "ken"); headset(g, f, 1); b = P_(L, 1.08, (780, 740), wipp(.01, 1.6)); f = form(770, 720, .8, False, .03); blatt(b, f, 270, 350); ft(b, f, 0, -270, "Rückkehr", 100, ROT_)
    for i, t in enumerate(("Strom", "Kurs", "Landung")): y = -120 + i * 150; ft(b, f, 60, y, t, 84); q = f([(-180, y)])[0]; haken(P_(L, 1.09, tuple(q), auf_(.5 + .5 * i, .2)), q[0], q[1], 36)
    return L
def s49():      # nie Röteln bekommen
    L = tuer_(49, 1.15); strahlen(L, 540, 600, (110, 196, 186), .08); e = P_(L, 1.0, (540, 800), wipp(.012, 2)); f = form(500, 600, 1.45); C = dict(HA, h=(244, 204, 176)); hals(e, f, C); gewand(e, f, (150, 66, 52)); kopf(e, f, C, 1, "offen", "froh", 8, .97); haare(e, f, "ken"); g = P_(L, 1.1, (700, 680), lambda t: (-150 * weich((t - .2) / 1.3), -40 * weich((t - .2) / 1.3), 1, .05 * math.sin(t * 2), 1)); g.s([(840, 820), (1000, 1000)], 54, TINTE, False, False); g.s([(840, 820), (996, 996)], 38, HOLZ, False, False); r_ = [(740 + 150 * math.cos(a), 710 + 150 * math.sin(a)) for a in np.linspace(0, 6.283, 50)]; g.s(r_, 40, TINTE, True, False); g.s(r_, 24, SENF, True, False); g.f(kreis(740, 710, 138, n=40), (210, 240, 246, 70)); g.s([(660, 680), (680, 630), (720, 604)], 13, WEISS); schild(P_(L, 1.12, (540, 210), auf_(1.0)), form(540, 200), "0 Pünktchen", 300, 62, 92); return L
def s50():      # jemand, der alles klebt
    L = avo(50, 1.15); boden(L, 930, (120, 74, 48)); t = P_(L, 1.0, (540, 700)); kasten(t, 90, 830, 990, 880, TINTE); kasten(t, 100, 838, 980, 872, HOLZ); [kasten(t, x, 880, x + 44, 1200, mal(HOLZ, .8)) for x in (150, 890)]
    t.f([(150, 580), (370, 580), (350, 830), (170, 830)], TINTE, False); t.f([(162, 590), (358, 590), (340, 820), (180, 820)], ORA, False); t.s([(366, 630), (440, 650), (420, 750), (350, 760)], 26, TINTE, True, False); streifen(t, (140, 720), (390, 660), 50, seed=2)      # Tasse
    t.s([(560, 820), (560, 640)], 26, TINTE, False, False); t.s([(560, 640), (620, 500)], 26, TINTE, False, False); t.f([(560, 520), (620, 360), (760, 440), (700, 590)], TINTE, False); t.f([(572, 516), (624, 376), (746, 446), (696, 574)], TUERK, False); t.f([(490, 830), (640, 830), (620, 800), (510, 800)], TINTE, False); streifen(t, (505, 690), (625, 620), 48, seed=3); streifen(t, (590, 430), (720, 520), 44, seed=4)      # Lampe
    t.f([(770, 600), (950, 600), (950, 830), (770, 830)], TINTE, False); t.f([(780, 610), (940, 610), (940, 820), (780, 820)], ROT_, False); t.f(kreis(860, 680, 40), CREME); [t.s([(790 + i * 20, 770), (790 + i * 20, 805)], 8, CREME, False, False) for i in range(8)]; t.s([(910, 600), (950, 450)], 10, SILB2, False, False); streifen(t, (755, 650), (965, 790), 52, seed=5); schein_(L, 720, 640, 300, .5, 1.1); return L
def s51():      # Schlussbild: geflicktes Raumschiff vor der Erde
    L = raum(51, 1.7); sterne(L, 60, 51); e = P_(L, .4); erde(e, 540, 1400, 520); a = P_(L, 1.0, (540, 640), SCHW(12, .03)); kapsel(a, form(540, 610, 1.3)); [streifen(a, (p[0], p[1] + 55), (q[0], q[1] + 55), 74, seed=i) for i, (p, q) in enumerate((((380, 480), (660, 640)), ((660, 460), (400, 650)), ((330, 720), (560, 690))))]; return L


PLAN = [("s01", None, "", "hart"), ("s02", "Im ersten Teil", "", "blende"), ("s03", "ein Sauerstofftank", "funken", "hart"), ("s04", "Die drei Astronauten", "staub", "tinte"), ("s05", "wie in einem", "", "hart"), ("s06", "und fliegen um", "", "hart"), ("s07", "Alles was Strom", "", "hart"), ("s08", "Es wird so", "nebel", "blende"), ("s09", "dass an den", "nebel", "hart"), ("s10", "Zu trinken gibt", "", "hart"),
        ("s11", "Das Gefährlichste sehen", "nebel", "tinte"), ("s12", "Mit jedem Atemzug", "", "hart"), ("s13", "Dagegen gibt es", "", "hart"), ("s14", "aber die in", "", "hart"), ("s15", "Im großen Raumschiff", "", "hart"), ("s16", "Nur sind die", "", "schlag"), ("s17", "In Houston suchen", "", "blende"), ("s18", "alles zusammen was", "", "hart"), ("s19", "Daraus muss ein", "", "hart"), ("s20", "Dann lesen sie", "", "hart"), ("s21", "über Funk vor", "", "hart"),
        ("s22", "Lovell erinnert sich", "staub", "blende"), ("s23", "Schlauch Klebeband und", "", "schlag"), ("s24", "Dazu kommen noch", "", "hart"), ("s25", "Es sieht furchtbar", "", "schlag"), ("s26", "Aber es funktioniert", "", "hart"), ("s27", "der Wert sinkt", "", "hart"), ("s28", "Am siebzehnten April", "", "tinte"), ("s29", "Vor dem Eintritt", "glut", "hart"), ("s30", "wird für ein", "", "hart"), ("s31", "Diesmal weiß aber", "", "schlag"), ("s32", "Falls ja verglühen", "funken", "hart"),
        ("s33", "Kurz bevor es", "", "tinte"), ("s34", "Wir alle hier", "glut", "hart"), ("s35", "für eure großartige", "", "hart"), ("s36", "Es klingt wie", "", "blende"), ("s37", "Dann ist die", "", "hart"), ("s38", "Drei Minuten vergehen", "", "tinte"), ("s39", "Houston ruft", "", "hart"), ("s40", "Die vierte Minute", "", "hart"), ("s41", "Und dann hört", "", "schlag"), ("s42", "und auf den", "", "hart"), ("s43", "drei Fallschirme über", "", "blende"),
        ("s44", "Alle drei leben", "gold", "hart"), ("s45", "Zum Mond ist", "", "tinte"), ("s46", "Bei der NASA", "", "hart"), ("s47", "Und Ken Mattingly", "", "hart"), ("s48", "Der hat in", "", "hart"), ("s49", "Die Röteln hat", "", "hart"), ("s50", "Schick das jemandem", "", "blende"), ("s51", "mit Klebeband repariert", "gold", "hart")]
ZITATE = [("Schlauch Klebeband und", "Socke", "Jim Lovell", "Rückblick auf Apollo 13"), ("Wir alle hier", "danken", "Jack Swigert", "Apollo 13, 17. April 1970")]
TITEL = ("s02", [("APOLLO 13", 200, "GARABD.TTF", 118, 8, False), ("TEIL 2", 310, "GARABD.TTF", 68, 8, False)]); SCHLUSS = [("Apollo 13", 150, "GARAIT.TTF", 92, 0, False), ("WIEDER ZU HAUSE", 256, "GARABD.TTF", 76, 5, True)]
ZEITEN = {}; STOESSE = [("explodiert", 0, 0)]; ERSETZEN = {"dreizehn": "13", "siebzehnten": "17."}; STICH = (1.0, 1.0, 1.01)
