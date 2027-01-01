"""Schiller auf der Flucht: Kirschrot, Sonnengelb und Taubenblau. Eigene Figuren: Friedrich Schiller (frei, in Uniform, älter), Herzog Carl Eugen, Andreas Streicher, Goethe, Theaterbesucher; Mannheimer Theater, Kaserne, Zelle, Feuerwerk über dem Schloss, Kutsche. Schriftstücke sind nachempfunden."""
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
def griff(e, x, y, v, C, aermel, s=1.0, n=4): arm(e, [(x - v * 420 * s, y + 420 * s), (x - v * 230 * s, y + 190 * s), (x - v * 60 * s, y + 20 * s)], 118 * s, aermel); e.f(kreis(x - v * 44 * s, y, 62 * s, 74 * s), SCHWARZ); e.f(kreis(x - v * 44 * s, y, 56 * s, 68 * s), C["h"]); [finger(e, [(x - v * 40 * s, y - 44 * s + i * 32 * s), (x + v * 44 * s, y - 50 * s + i * 34 * s)], 32 * s, C["h"]) for i in range(n)]
def sprech(e, x0, y0, x1, y1, zx, zy, c=FELLW): e.f([(x0 + 30, y0), ((x0 + x1) / 2, y0 - 12), (x1 - 30, y0), (x1 + 6, (y0 + y1) / 2), (x1 - 30, y1), ((x0 + x1) / 2, y1 + 10), (x0 + 30, y1), (x0 - 6, (y0 + y1) / 2)], c); m = min(max(zx, x0 + 90), x1 - 90); e.f([(m - 46, y1 - 14), (m + 46, y1 - 14), (zx, zy)], c, False)
def zeige(e, x, y, v, C, aermel): arm(e, [(x + v * 60, y + 620), (x + v * 40, y + 330), (x, y + 90)], 124, aermel); e.f(kreis(x, y, 80, 84), SCHWARZ); finger(e, [(x - 50, y - 10), (x - 54, y - 140), (x - 56, y - 260)], 40, C["h"]); e.f(kreis(x, y + 2, 72, 76), C["h"]); [finger(e, [(x - 6 + i * 34, y - 52 + i * 8), (x - 8 + i * 34, y + 4 + i * 6)], 33, C["h"]) for i in range(3)]; finger(e, [(x - 62, y + 40), (x - 10, y + 32), (x + 34, y + 20)], 33, C["h"])
def tuerf(e, x0, y0, x1, y1, c=(110, 66, 54)):
    kasten(e, x0 - 26, y0 - 26, x1 + 26, y1, mal(c, .5)); kasten(e, x0, y0, x1, y1, c); w = x1 - x0; hh = y1 - y0
    for a, b in ((.08, .45), (.52, .94)): kasten(e, x0 + w * .12, y0 + hh * a, x1 - w * .12, y0 + hh * b, mal(c, .7)); kasten(e, x0 + w * .16, y0 + hh * a + 14, x1 - w * .16, y0 + hh * b - 14, mal(c, 1.15))
    e.f(kreis(x1 - w * .07, y0 + hh * .5, 17), MESS)
def schein_(L, x, y, r=520, k=.9, t=.9, c=(255, 214, 120)): l = E(t, True, mitte=(x, y), weg=lambda q: (0, 0, 1, 0, .75 + .25 * math.sin(q * 4))); l.schein(x, y, r, c, k); L.append(l)
def boden(L, y, c, t=.6): b = E(t); kasten(b, -80, y, 1160, 2000, c); kasten(b, -80, y, 1160, y + 12, mal(c, 1.4)); L.append(b)
def handy(e, f, h=430): e.f(f([(-240, -h), (240, -h), (262, -h + 24), (262, h - 24), (240, h), (-240, h), (-262, h - 24), (-262, -h + 24)]), TINTE, False); e.f(f([(-236, -h + 30), (236, -h + 30), (236, h - 30), (-236, h - 30)]), (244, 236, 218), False)
def umschlag(e, f, siegel=ZINN): e.f(f([(-206, -126), (214, -126), (214, 142), (-206, 142)]), (52, 32, 44), False); e.f(f([(-210, -136), (210, -136), (210, 136), (-210, 136)]), PAPIER, False); e.s(f([(-206, -130), (0, 30), (206, -130)]), 9 * f.s, (150, 124, 110), False, False); e.f(f(kreis(0, 24, 36)), siegel); e.f(f(kreis(0, 24, 22)), mal(siegel, .7))
def buch(e, f, c=(92, 60, 52), text=None): e.f(f([(-190, -250), (200, -250), (214, 262), (-176, 262)]), (30, 24, 34), False); e.f(f([(-196, -250), (194, -250), (194, 250), (-196, 250)]), mal(PAPIER, .8), False); e.f(f([(-200, -258), (184, -258), (184, 242), (-200, 242)]), c, False); e.f(f([(-200, -258), (-156, -258), (-156, 242), (-200, 242)]), mal(c, .6), False); text and (e.f(f([(-110, -160), (140, -160), (140, -20), (-110, -20)]), PAPIER, False), ft(e, f, 15, -92, text, 74))
def schild(e, f, t, b=250, h=62, g=88, col=TINTE): e.f(f([(-b, -h), (b, -h), (b, h), (-b, h)]), PAPIER, False); e.s(f([(-b, -h), (b, -h), (b, h), (-b, h), (-b, -h)]), 8 * f.s, TINTE, False, False); ft(e, f, 0, -4, t, g, col)
def pult(e, y=930, c=(116, 72, 54)): kasten(e, -80, y, 1160, 2000, c); kasten(e, -80, y, 1160, y + 22, mal(c, 1.4))
def feder_(e, x, y, C=HE, aermel=KUTTE): e.s([(x, y), (x + 60, y - 100), (x + 140, y - 230)], 15, TINTE, True); e.f([(x + 70, y - 120), (x + 90, y - 230), (x + 190, y - 330), (x + 176, y - 210), (x + 110, y - 120)], FELLW); arm(e, [(x + 680, y + 800), (x + 380, y + 420), (x + 100, y + 60)], 112, aermel); e.f(kreis(x + 80, y + 20, 62, 58), SCHWARZ); [finger(e, [(x + 90 + i * 6, y + 20 + i * 24), (x + 20 + i * 14, y - 30 + i * 28)], 32, C["h"]) for i in range(3)]; e.f(kreis(x + 86, y + 24, 52, 48), C["h"])
def zeitung(e, f, titel, unter="", g=110, bild=None, col=ZINN):
    e.f(f([(-300, -386), (310, -386), (310, 400), (-300, 400)]), (46, 30, 44), False); e.f(f([(-306, -396), (300, -396), (300, 390), (-306, 390)]), (240, 230, 206), False); ft(e, f, 0, -300, titel, g, TINTE); e.s(f([(-270, -226), (264, -226)]), 6 * f.s, TINTE, False, False)
    if unter: ft(e, f, 0, -166, unter, 74, col)
    [e.s(f([(v * 148 - 116, y), (v * 148 + 116, y)]), 8 * f.s, (150, 134, 130), False, False) for v in (-1, 1) for y in range(-90, 380, 42) if not (bild and y < 260)]
    if bild: e.f(f([(-250, -108), (244, -108), (244, 244), (-250, 244)]), (186, 172, 156), False); bild(e, form(*f([(-3, 74)])[0], f.s * .56))
def herz_(e, f, c=ZINN, riss=False): p = e.f(f([(0, 150), (-110, 50), (-150, -40), (-110, -116), (-46, -112), (0, -60), (46, -112), (110, -116), (150, -40), (110, 50)]), c); e.in_(p, f([(50, -200), (60, 200), (300, 200), (300, -200)]), mal(c, .66)); e.s(f([(-108, -40), (-84, -80)]), 14 * f.s, (255, 200, 190)); riss and e.s(f([(0, -70), (24, -20), (-18, 20), (14, 60), (0, 140)]), 14 * f.s, TINTE, False)
def neu(oben, unten, s=3, h=1.0, x=540, y=560, r=820, c=(255, 226, 170), k=.55): return [grund(mal(oben, h), mal(unten, h), s, .34), licht(x, y, r, c, k)]
def P_(L, tiefe=1.0, mitte=(540, 700), weg=None, **k): e = E(tiefe, mitte=mitte, weg=weg, **k); L.append(e); return e
schwimm = lambda t: (6 * math.sin(t * 1.3), 9 * math.sin(t * 2), 1, .03 * math.sin(t * 1.6), 1)
auf_ = lambda t0=0, d=.3: (lambda t: (0, 0, .3 + .7 * weich((t - t0) / d), 0, weich((t - t0) / (d * .5))))


# ── Farben dieser Folge ──
MESS, MESS2, WEIN_ = (236, 184, 82), (140, 92, 44), (150, 36, 52)
KIRSCH, KIRSCH2, SONNE, TAUBE, LINDE = (200, 40, 52), (96, 18, 36), (252, 206, 88), (128, 146, 172), (176, 204, 128)
HIMB, MOEBEL, RASEN, RASEN2 = KIRSCH, (142, 84, 58), (122, 166, 88), (60, 96, 62)
SROCK, UNI, HROCK, GROCK, STROCK = (44, 112, 116), (92, 110, 146), (122, 40, 76), (74, 62, 50), (150, 96, 46)
ROT_H, PUDER, GHAAR, STHAAR = (206, 104, 50), (226, 222, 214), (88, 60, 44), (62, 44, 42)
HS = dict(h=(248, 214, 186), s=(200, 138, 114), t=(84, 46, 54), l=(194, 84, 84), b=(150, 74, 40))      # Schiller
HH = dict(h=(244, 196, 172), s=(196, 122, 112), t=(92, 46, 58), l=(176, 56, 70), b=(120, 104, 100))      # Herzog
HG = dict(h=(238, 194, 160), s=(178, 118, 98), t=(62, 38, 46), l=(174, 78, 76), b=(60, 42, 38))      # Goethe
kirsch = lambda s=3, h=1.0, **a: neu((206, 52, 58), (84, 18, 36), s, h, **dict(dict(c=(255, 190, 120)), **a))
gelb = lambda s=5, h=1.0, **a: neu((250, 204, 92), (184, 104, 56), s, h, **a)
taube = lambda s=7, h=1.0, **a: neu((152, 168, 190), (70, 82, 110), s, h, **dict(dict(c=(230, 238, 255), k=.4), **a))
nachtk = lambda s=9, h=1.0, **a: neu((54, 52, 104), (22, 20, 52), s, h, **dict(dict(c=(255, 190, 110)), **a))
linde = lambda s=11, h=1.0, **a: neu((196, 218, 146), (250, 206, 150), s, h, **a)


# ── Menschen dieser Folge ──
def dreispitz(e, f, c=(44, 40, 56), rand=FELLW, seite=1):
    s = f.s; e.f(f([(-112, -150), (-104, -250), (-40, -292), (40, -292), (104, -250), (112, -150)]), mal(c, 1.3))
    for v in (-1, 1): P = [(0, -98), (v * 120, -116), (v * 232, -178), (v * 262, -214), (v * 176, -250), (v * 84, -240), (0, -206)]; e.f(f(P), c if v != seite else mal(c, .55), False); e.s(f([(v * 262, -214), (v * 176, -250), (v * 84, -240), (0, -206)]), 15 * s, rand if v != seite else mal(rand, .7), False, False)
    e.s(f([(0, -206), (0, -98)]), 9 * s, mal(c, .4), False, False)
def nase_(e, f, C, seite, k=1.0): q = e.f(f([(-10, -44), (12, -44), (26, 6), (34 * k, 50), (26, 74), (0, 84), (-26, 74), (-30 * k, 52), (-16, 10)]), C["h"]); e.in_(q, f([(seite * 6, -60), (seite * 13, 20), (seite * 8, 120), (seite * 90, 120), (seite * 90, -60)]), C["s"]); e.s(f([(-28 * k, 58), (-18, 78), (0, 84), (20, 78), (32 * k, 58)]), 6 * f.s, C["t"])
def rollen(e, f, c, seite, y=(-40, 24)):
    """Gepuderte Seitenrollen, wie in der Militärschule vorgeschrieben"""
    for v in (-1, 1): [(e.f(f([(v * 108, a - 30), (v * 176, a - 26), (v * 190, a), (v * 176, a + 28), (v * 108, a + 30)]), c if v != seite else mal(c, .66)), e.s(f([(v * 160, a - 14), (v * 176, a), (v * 160, a + 15), (v * 146, a)]), 6 * f.s, mal(c, .5))) for a in y]
def schiller(e, f, augen="offen", mund="ernst", blickx=0, seite=1, art="frei", koerper=True, hut_=False, lumpen=False):
    """Friedrich Schiller: rotblond, lange Nase, offener weißer Kragen. art: frei, uniform, kind, alt"""
    s = f.s; D = mal(ROT_H, .58); uni = art in ("uniform", "kind"); hc = PUDER if uni else ROT_H; d = mal(hc, .6)
    if not uni: p = e.f(f([(-100, -150), (-168, -60), (-182, 60), (-196, 190), (-150, 270), (-80, 220), (80, 220), (150, 270), (196, 190), (182, 60), (168, -60), (100, -150)]), hc); e.in_(p, f([(seite * 60, -300), (seite * 60, 400), (seite * 300, 400), (seite * 300, -300)]), D, False); e.rillen(p, 1.5, 24 * s, 7 * s, D, 0, .8, 3)
    if koerper:
        hals(e, f, HS); gewand(e, f, UNI if uni else SROCK, seite, FELLW)
        if uni:
            e.f(f([(-80, 220), (80, 220), (110, 420), (96, 1300), (-96, 1300), (-110, 420)]), FELLW, False); [e.f(f(kreis(0, y, 11)), MESS) for y in range(360, 1200, 86)]
            for v in (-1, 1): e.f(f([(v * 76, 214), (v * 196, 262), (v * 190, 520), (v * 120, 640), (v * 104, 420)]), KIRSCH if v != seite else mal(KIRSCH, .6), False); [e.f(f(kreis(v * 160, y, 12)), MESS) for y in (320, 400, 480)]; e.f(f([(v * 200, 250), (v * 330, 290), (v * 356, 350), (v * 226, 320)]), KIRSCH if v != seite else mal(KIRSCH, .6))
            e.f(f([(-76, 158), (76, 158), (88, 238), (0, 262), (-88, 238)]), (34, 30, 42))
        else:
            e.f(f([(-76, 230), (76, 230), (100, 460), (90, 1300), (-90, 1300), (-100, 460)]), SONNE if art != "alt" else FELLW, False); [e.f(f(kreis(0, y, 11)), MESS2) for y in range(520, 1200, 86)]; e.f(f([(-60, 150), (60, 150), (40, 360), (0, 440), (-40, 360)]), HS["s"], False); e.f(f([(-60, 150), (20, 150), (0, 440), (-40, 360)]), HS["h"], False)
            for v in (-1, 1): e.f(f([(v * 50, 172), (v * 92, 148), (v * 214, 262), (v * 150, 400), (v * 4, 480), (v * 46, 330)]), FELLW if v != seite else mal(FELLW, .76), False); e.s(f([(v * 214, 262), (v * 150, 400), (v * 4, 480)]), 6 * s, (120, 104, 110), False)
        if lumpen: [(e.f(f([(x - 52, y - 46), (x + 50, y - 52), (x + 56, y + 46), (x - 46, y + 52)]), c, False), [e.s(f([(x - 62 + 30 * k, y - 62), (x - 56 + 30 * k, y - 34)]), 7 * s, FELLW, False, False) for k in range(5)], [e.s(f([(x - 62 + 30 * k, y + 36), (x - 56 + 30 * k, y + 62)]), 7 * s, FELLW, False, False) for k in range(5)]) for x, y, c in ((-216, 318, (214, 150, 76)), (222, 330, KIRSCH))]
    kopf(e, f, HS, seite, augen, mund, blickx, .92 if art != "kind" else 1.08); nase_(e, f, HS, seite, 1.0 if art != "kind" else .8)
    [e.f(f(kreis(x, y, 5)), HS["s"]) for x, y in ((-70, 34), (-56, 48), (-84, 50), (64, 38), (78, 52))]
    if uni:
        rollen(e, f, hc, seite); p = e.f(f([(-112, -60), (-132, -130), (-90, -204), (0, -226), (90, -204), (132, -130), (112, -60), (92, -116), (0, -140), (-92, -116)]), hc); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), d, False); [e.s(f([(x, -138), (x * 1.06, -206)]), 6 * s, mal(hc, .62)) for x in (-70, -35, 0, 35, 70)]
    else:
        for v in (-1, 1): e.f(f([(-14, -226), (v * 78, -214), (v * 140, -140), (v * 150, -30), (v * 138, 80), (v * 112, 40), (v * 104, -50), (v * 70, -124), (-14, -160)]), hc if v != seite else D); [e.s(f([(-14 + v * 12, -214 + i * 16), (v * (72 + i * 6), -176 + i * 16), (v * (118 + i * 6), -70), (v * (116 + i * 7), 20)]), 6 * s, mal(hc, 1.32) if v != seite else hc) for i in range(3)]
    if hut_: dreispitz(e, f, seite=seite)
def herzog(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True, hut_=False):
    """Herzog Carl Eugen: schwer, rotwangig, gepuderte Perücke, Ordensstern"""
    s = f.s
    for v in (-1, 1): e.f(f([(v * 90, -170), (v * 176, -110), (v * 196, 20), (v * 176, 120), (v * 110, 110)]), PUDER if v != seite else mal(PUDER, .66))
    if koerper:
        hals(e, f, HH); gewand(e, f, HROCK, seite, FELLW); e.f(f([(-90, 220), (90, 220), (150, 520), (160, 1300), (-160, 1300), (-150, 520)]), SONNE, False); [e.f(f(kreis(0, y, 13)), MESS2) for y in range(430, 1200, 80)]
        for v in (-1, 1): e.s(f([(v * 110, 240), (v * 170, 520), (v * 176, 1200)]), 30 * s, MESS if v != seite else MESS2, True, False); [e.s(f([(v * 200, y), (v * 290, y + 10)]), 16 * s, MESS if v != seite else MESS2) for y in (430, 510, 590)]
        e.s(f([(210, 270), (0, 560), (-190, 820)]), 74 * s, KIRSCH, False, False); e.f(f([(-80, 180), (80, 180), (96, 250), (50, 400), (0, 430), (-50, 400), (-96, 250)]), FELLW); [e.s(f([(-60, y), (0, y + 20), (60, y)]), 5 * s, (170, 160, 170)) for y in (240, 290, 340)]
        x, y = f([(-236, 350)])[0]; stern(e, x, y, 62 * s, MESS); e.f(kreis(x, y, 20 * s), KIRSCH)
    e.f(f([(-122, 60), (-126, 140), (-74, 220), (0, 242), (74, 220), (126, 140), (122, 60)]), HH["s"]); kopf(e, f, HH, seite, augen, mund, blickx, 1.16); nase_(e, f, HH, seite, 1.25); [e.f(f(kreis(v * 88, 62, 26, 20)), (222, 120, 116) if v != seite else (140, 60, 72)) for v in (-1, 1)]; e.s(f([(-66, 190), (0, 216), (66, 190)]), 8 * s, HH["t"])
    rollen(e, f, PUDER, seite, (-70, -6, 58)); p = e.f(f([(-136, -70), (-152, -150), (-100, -236), (0, -268), (100, -236), (152, -150), (136, -70), (80, -128), (0, -146), (-80, -128)]), PUDER); e.in_(p, f([(seite * 50, -400), (seite * 50, 0), (seite * 300, 0), (seite * 300, -400)]), mal(PUDER, .7), False); [e.s(f([(x, -142), (x * 1.15, -240)]), 7 * s, mal(PUDER, .6)) for x in (-80, -40, 0, 40, 80)]
    if hut_: dreispitz(e, form(*f([(0, -20)])[0], s * 1.12), HROCK, MESS, seite)
def goethe(e, f, augen="offen", mund="froh", blickx=0, seite=1, koerper=True):
    """Goethe um fünfzig: hohe Stirn, dunkle Augen, zurückgekämmtes braunes Haar, hohe weiße Halsbinde"""
    s = f.s; D = mal(GHAAR, .6)
    for v in (-1, 1): e.f(f([(v * 90, -150), (v * 150, -90), (v * 164, 10), (v * 150, 90), (v * 110, 90)]), GHAAR if v != seite else D); [e.s(f([(v * 120, y), (v * 146, y + 12), (v * 160, y - 4)]), 7 * s, mal(GHAAR, 1.6)) for y in (-50, 0, 50)]
    if koerper:
        gewand(e, f, GROCK, seite, FELLW); e.f(f([(-90, 220), (90, 220), (80, 1300), (-80, 1300)]), KIRSCH2, False); [e.f(f(kreis(0, y, 11)), MESS) for y in range(430, 1200, 84)]
        for v in (-1, 1): e.f(f([(v * 88, 200), (v * 210, 250), (v * 200, 400), (v * 140, 460), (v * 60, 760), (v * 50, 480)]), mal(GROCK, 1.4 if v != seite else .7), False)
        e.f(f([(-84, 140), (84, 140), (104, 250), (50, 360), (0, 380), (-50, 360), (-104, 250)]), FELLW); [e.s(f([(-84, y), (0, y + 20), (84, y)]), 6 * s, (170, 160, 170)) for y in (190, 230)]
    kopf(e, f, HG, seite, augen, mund, blickx, 1.05); nase_(e, f, HG, seite, 1.1)
    p = e.f(f([(-118, -60), (-140, -130), (-100, -208), (0, -234), (100, -208), (140, -130), (118, -60), (104, -130), (60, -168), (0, -176), (-60, -168), (-104, -130)]), GHAAR); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), D, False); [e.s(f([(x, -168), (x * 1.3, -214)]), 7 * s, mal(GHAAR, 1.6)) for x in (-70, -35, 0, 35, 70)]
def streicher(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Andreas Streicher, Musiker, einundzwanzig"""
    mann(e, f, seite, augen, mund, blickx, STROCK, STHAAR, HR, koerper=koerper, br=1.06); [e.f(f(kreis(v * x, y, r)), STHAAR if v != seite else mal(STHAAR, .6)) for v in (-1, 1) for x, y, r in ((118, -90, 38), (130, -36, 34), (126, 16, 28))]
def leut(e, f, i, augen="gross", mund="auf", blickx=0, seite=1, koerper=True):
    """Theaterbesucher, vier Sorten"""
    i %= 4
    if i == 0: mann(e, f, seite, augen, mund, blickx, (72, 88, 130), (52, 40, 44), HR, koerper=koerper)
    elif i == 1:
        e.f(f([(-120, -120), (-170, 20), (-150, 130), (150, 130), (170, 20), (120, -120)]), PUDER); koerper and gewand(e, f, (198, 120, 72), seite); kopf(e, f, HS, seite, augen, mund, blickx, .98); p = e.f(f([(-122, -60), (-150, -190), (-90, -330), (0, -366), (90, -330), (150, -190), (122, -60), (80, -126), (0, -144), (-80, -126)]), PUDER); e.in_(p, f([(50, -400), (50, 0), (300, 0), (300, -400)]), mal(PUDER, .7), False); [e.s(f([(x, -140), (x * 1.2, -320)]), 7 * f.s, mal(PUDER, .62)) for x in (-70, -25, 25, 70)]; e.f(f(kreis(-70, -270, 30)), KIRSCH)
    elif i == 2: mann(e, f, seite, augen, mund, blickx, (82, 120, 84), (168, 112, 62), HS, koerper=koerper, br=1.1)
    else: mann(e, f, seite, augen, mund, blickx, (116, 62, 92), (190, 184, 180), HH, "alt", koerper=koerper)
def klein(e, x, y, s=1.0, farbe=SROCK, haar=ROT_H, hinten=False, arme="tief", hut_=False, schritt=0, flip=False, C=HS, mund="zu", zopf=False):
    """Ganze Figur, Füße bei y, rund 560 hoch. arme: tief, hoch, offen"""
    f = form(x, y, s, flip)
    for v in (-1, 1): e.f(f([(v * 8 + v * schritt * .5, -250), (v * 56 + v * schritt * .5, -250), (v * 50 + v * schritt, -90), (v * 16 + v * schritt, -90)]), (214, 200, 170) if v < 0 else (150, 136, 120), False); e.f(f([(v * 14 + v * schritt, -110), (v * 52 + v * schritt, -110), (v * 62 + v * schritt, 0), (v * 10 + v * schritt, 0)]), SCHWARZ, False)
    p = e.f(f([(-38, -430), (-86, -406), (-78, -280), (-108, -130), (108, -130), (78, -280), (86, -406), (38, -430)]), farbe); e.in_(p, f([(34, -500), (40, 0), (200, 0), (200, -500)]), mal(farbe, .6), False)
    if hinten: e.s(f([(0, -290), (0, -134)]), 7 * s, mal(farbe, .45))
    else: e.f(f([(-30, -424), (30, -424), (36, -160), (-36, -160)]), FELLW, False)
    if arme == "tief": [e.s(f([(v * 70, -390), (v * 110, -300), (v * 92, -210)]), 42 * s, mal(farbe, .9 if v < 0 else .55), True, False) for v in (-1, 1)]; [e.f(f(kreis(v * 92, -204, 21)), C["h"]) for v in (-1, 1)]
    else:
        E_ = dict(hoch=[(70, -390), (136, -470), (124, -600)], offen=[(70, -390), (150, -350), (236, -400)])[arme]; [e.s(f([(v * a, b) for a, b in E_]), 42 * s, mal(farbe, .9 if v < 0 else .55), True, False) for v in (-1, 1)]; [e.f(f(kreis(v * E_[2][0], E_[2][1], 23)), C["h"]) for v in (-1, 1)]
    e.f(f(kreis(0, -474, 60, 62)), haar); hinten or e.f(f(kreis(0, -466, 46, 54)), C["h"])
    if hinten: [e.s(f([(x, -520), (x * 1.2, -430)]), 6 * s, mal(haar, .6)) for x in (-30, -10, 10, 30)]; zopf and (e.s(f([(0, -440), (4, -320)]), 24 * s, haar, True, False), e.f(f([(-34, -436), (0, -424), (34, -436), (30, -406), (0, -416), (-30, -406)]), SCHWARZ, False))
    else:
        e.f(f([(-52, -460), (-50, -520), (0, -536), (50, -520), (52, -460), (30, -500), (-30, -500)]), haar); [e.f(f(kreis(v * 17, -466, 6)), SCHWARZ) for v in (-1, 1)]; e.f(f(kreis(0, -438, 12, 10)), (70, 16, 22)) if mund == "auf" else e.s(f([(-15, -440), (0, -434), (15, -440)]), 7 * s, SCHWARZ)
    if hut_: dreispitz(e, form(*f([(0, -450)])[0], s * .42))


# ── Dinge und Orte dieser Folge ──
def kreuz(e, x, y, r, c=ZINN, w=44): [e.s([(x - r, y - v * r), (x + r, y + v * r)], w, c, False, False) for v in (-1, 1)]
def netz(e, x, y, r, vx=1, vy=1, c=(226, 226, 236)):
    """Spinnennetz in einer Ecke"""
    A = np.linspace(0, math.pi / 2, 5); [e.s([(x, y), (x + vx * r * math.cos(a), y + vy * r * math.sin(a))], 5, c, False, False) for a in A]
    for q in (.3, .52, .74, .94): e.s([p for a, b in zip(A, np.r_[A[1:], A[-1]]) for p in ([(x + vx * r * q * math.cos(a), y + vy * r * q * math.sin(a))] + ([(x + vx * r * q * .88 * math.cos((a + b) / 2), y + vy * r * q * .88 * math.sin((a + b) / 2))] if b > a else []))], 4, c, True, False)
def traenen(L, x, y, s=1.0, n=2, dx=42, c=(176, 224, 246), v=230):
    """Tränen laufen aus beiden Augen"""
    for i in range(n):
        for q in (-1, 1): e = P_(L, 1.1, (x, y), lambda t, i=i, q=q: (q * 14 * ((t * .9 + i / n) % 1), v * s * ((t * .9 + i / n) % 1), 1, 0, min(1, 4 * (1 - (t * .9 + i / n) % 1)))); X = x + q * dx * s; e.f([(X, y - 22 * s), (X - 15 * s, y + 12 * s), (X, y + 28 * s), (X + 15 * s, y + 12 * s)], c)
def wolk(e, x, y, s=1.0, c=(250, 246, 236)): [e.f(kreis(x + a * s, y + b * s, r * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 84), (70, -4, 66), (120, 20, 44))]
def wiese(L, y=860, t=.5): e = E(t); e.f([(-80, y), (300, y - 24), (700, y + 8), (1160, y - 18), (1160, 2000), (-80, 2000)], RASEN); r = np.random.default_rng(3); [e.s([(x, yy), (x + r.uniform(-8, 8), yy - 28)], 7, mal(RASEN, r.uniform(.6, 1.35)), False) for x, yy in zip(r.uniform(0, W, 110), r.uniform(y + 10, y + 420, 110))]; L.append(e)
def strauch(e, x, y, s=1.0): [e.f(kreis(x + a * s, y + b * s, r * s), mal(RASEN2, k)) for a, b, r, k in ((-80, 0, 80, .9), (0, -50, 100, 1.2), (90, 0, 84, .75))]; [e.f(kreis(x + a * s, y + b * s, 14 * s), HIMB) for a, b in ((-90, -20), (-20, -90), (30, -30), (90, -20), (-40, 10))]
def schrankkoffer(e, f, t=None, c=(150, 92, 58)):
    e.f(f([(-200, -130), (200, -130), (200, 150), (-200, 150)]), c, False); e.f(f([(90, -130), (200, -130), (200, 150), (110, 150)]), mal(c, .6), False); [e.f(f([(x, -130), (x + 34, -130), (x + 34, 150), (x, 150)]), mal(c, .5), False) for x in (-150, 116)]; e.f(f([(-200, -48), (200, -48), (200, -36), (-200, -36)]), mal(c, .4), False); e.s(f([(-54, -130), (-46, -176), (46, -176), (54, -130)]), 20 * f.s, mal(c, .5), True, False); e.f(f([(-26, -62), (26, -62), (26, -10), (-26, -10)]), MESS, False)
    if t: schild(e, form(*f([(0, 60)])[0], f.s, False, -.05), t, 170, 52, 72)
def kutsche(L, x, y, s=1.0, gast=None, v=0, tiefe=1.0):
    """Reisekutsche, Räder bei y"""
    e = P_(L, tiefe, (x, y), lambda t: (v * t, 5 * math.sin(t * 9), 1, .008 * math.sin(t * 7), 1)); f = form(x, y, s); C = (52, 110, 102); p = e.f(f([(-300, -480), (270, -480), (300, -250), (240, -110), (-240, -110), (-310, -250)]), C); e.in_(p, f([(-400, -250), (400, -250), (400, 0), (-400, 0)]), mal(C, .66), False); e.f(f([(-330, -500), (300, -500), (300, -466), (-330, -466)]), mal(C, .5), False); e.f(f([(-130, -440), (130, -440), (130, -230), (-130, -230)]), (250, 220, 140), False)
    if gast: gast(e, form(*f([(0, -318)])[0], s * .6)); p = f([(-130, -230), (130, -230), (130, -110), (-130, -110)]); e.f(p, C, False)
    e.s(f([(-130, -440), (130, -440), (130, -230), (-130, -230), (-130, -440)]), 16 * s, MESS, False, False); e.f(f([(-130, -222), (130, -222), (130, -80), (-130, -80)]), mal(C, .8), False); e.f(f([(300, -330), (400, -330), (420, -200), (300, -180)]), mal(C, .5), False)
    schrankkoffer(e, form(*f([(-90, -590)])[0], s * .55))
    for a in (-220, 230): w = P_(L, tiefe + .01, tuple(f([(a, -70)])[0]), lambda t: (v * t, 0, 1, v / 90 * t, 1)); g = form(*f([(a, -70)])[0], s); w.s(g(kreis(0, 0, 104, n=30) + [(104, 0)]), 24 * s, (92, 52, 44), True, False); [w.s(g([(0, 0), (100 * math.cos(q), 100 * math.sin(q))]), 13 * s, (128, 78, 54), False, False) for q in np.arange(8) * math.pi / 4]; w.f(g(kreis(0, 0, 24)), MESS)
def mitte_(L, wer, x=540, y=560, g=1.15, *a, tiefe=1.0, weg=None, **k): e = P_(L, tiefe, (x, 1000), weg or wipp()); wer(e, form(x, y, g), *a, **k); return e
def schimmel(e, f, reiter=True, lauf=1, c=(226, 224, 226)):
    """Weißes Pferd im Galopp nach rechts mit Reiter; Hufe bei 0"""
    s = f.s; d = mal(c, .62)
    for P, k in (([(-150, -230), (-230, -130), (-330, -60)], d), ([(150, -230), (260, -190), (330, -90)], d), ([(-110, -220), (-190, -90), (-140, 0)], c), ([(120, -220), (220, -120), (190, -10)], c)): e.s(f(P), 46 * s, k, True, False); e.f(f(kreis(P[-1][0], P[-1][1], 25, 20)), SCHWARZ)
    e.f(f([(-190, -330), (-280, -340), (-380, -250), (-350, -230), (-260, -270), (-190, -270)]), mal(c, .8)); p = e.f(f([(-200, -350), (-60, -370), (120, -372), (190, -320), (180, -230), (60, -190), (-120, -190), (-210, -240)]), c); e.in_(p, f([(-300, -250), (300, -250), (300, 0), (-300, 0)]), d, False)
    e.f(f([(90, -340), (190, -500), (260, -550), (290, -470), (210, -270)]), c); e.f(f([(226, -560), (300, -570), (396, -470), (384, -424), (330, -430), (260, -470)]), c); e.f(f([(236, -550), (238, -610), (262, -560)]), c, False); e.f(f(kreis(302, -512, 9)), SCHWARZ); e.f(f([(230, -560), (160, -500), (90, -380), (60, -350), (140, -370), (220, -480)]), mal(c, .74)); e.s(f([(370, -450), (240, -400), (110, -430)]), 8 * s, (96, 50, 44))
    if reiter:
        e.f(f([(-80, -390), (90, -390), (70, -300), (-70, -290)]), TRI_R); g = lambda P: f([(x - 10, y - 330) for x, y in P]); e.s(g([(20, -60), (70, 20), (50, 130)]), 50 * s, SCHWARZ, True, False); q = e.f(g([(-40, -260), (-90, -230), (-130, 20), (-180, 90), (60, 40), (70, -120), (60, -230), (30, -260)]), MANTEL); e.in_(q, g([(-200, -20), (100, -60), (100, 200), (-200, 200)]), mal(MANTEL, .66), False); e.s(g([(20, -210), (70, -140), (130, -110)]), 40 * s, mal(MANTEL, .8), True, False); e.f(g(kreis(0, -300, 44, 50)), HN["h"]); e.f(g(kreis(22, -300, 6)), SCHWARZ); zweispitz(e, form(*g([(0, -290)])[0], s * .42))
def tafelw(e, x, y, t, b=250, v=1, g=84, h=60): e.f(([(x - b, y - h), (x + b, y - h), (x + b + 66, y), (x + b, y + h), (x - b, y + h)] if v > 0 else [(x + b, y - h), (x - b, y - h), (x - b - 66, y), (x - b, y + h), (x + b, y + h)]), (222, 196, 150), False); e.text((x, y - 4), t, FB(g), TINTE)
rot_ = lambda s, d=1.0: (lambda t: (0, 0, 1, s * weich(t / d), 1))
gang = lambda v=60, a=8, w=7: (lambda t: (v * t, -abs(a * math.sin(t * w)), 1, 0, 1))
stempel = lambda t0: (lambda t: (0, 0, 1 + 1.3 * (1 - weich((t - t0) / .16)), 0, weich((t - t0) / .08)))
def gitter(e, y0=-40, y1=2000, c=(62, 62, 82), xs=range(110, 1080, 172)): [(e.s([(x, y0), (x, y1)], 34, mal(c, .5), False, False), e.s([(x - 5, y0), (x - 5, y1)], 16, mal(c, 1.6), False, False)) for x in xs]
def mauer(L, cm=(96, 104, 128), h=1.0, seed=2, **a):
    L += neu(mal(cm, 1.1), mal(cm, .5), seed, h, **a); b = E(.3); r = np.random.default_rng(seed)
    for k, y in enumerate(range(-30, 1400, 92)): [b.f([(x + 5, y + 5), (x + 175, y + 5), (x + 175, y + 87), (x + 5, y + 87)], mal(cm, r.uniform(.74, 1.0) * h), False) for x in range(-180 + 90 * (k % 2), 1100, 180)]
    L.append(b)
def vorhang(L, auf=0.0, t0=0.0, d=1.4, c=KIRSCH):
    """Theatervorhang, öffnet sich um auf Pixel"""
    for v in (-1, 1):
        e = P_(L, 1.25, weg=lambda t, v=v: (v * auf * weich((t - t0) / d), 0, 1, 0, 1)); q = e.f([(540, -60), (540 + v * 640, -60), (540 + v * 640, 1200), (540, 1200)], c, False); [e.in_(q, [(540 + v * x, -60), (540 + v * (x + 34), -60), (540 + v * (x + 34), 1200), (540 + v * x, 1200)], mal(c, .55), False) for x in range(20, 640, 84)]; [e.in_(q, [(540 + v * (x + 46), -60), (540 + v * (x + 56), -60), (540 + v * (x + 56), 1200), (540 + v * (x + 46), 1200)], mal(c, 1.35), False) for x in range(20, 640, 84)]; e.s([(540 + v * 6, 1180), (540 + v * 640, 1180)], 30, MESS, False, False)
    e = P_(L, 1.35); [e.f([(x, -60), (x + 226, -60), (x + 210, 90), (x + 113, 140), (x + 16, 90)], mal(c, 1.1)) for x in range(-30, 1080, 216)]; [e.s([(x + 12, 96), (x + 113, 142), (x + 214, 96)], 16, MESS, True, False) for x in range(-30, 1080, 216)]
def theater(e, y, c=(226, 196, 146), tor=True, licht_=True):
    """Theaterhaus mit Giebel und Säulen, Boden bei y"""
    kasten(e, 130, y - 470, 950, y, c); kasten(e, 740, y - 470, 950, y, mal(c, .7)); e.f([(90, y - 466), (540, y - 680), (990, y - 466)], mal(c, 1.08), False); e.f([(190, y - 490), (540, y - 650), (890, y - 490)], mal(c, .66), False); kasten(e, 90, y - 480, 990, y - 440, mal(c, 1.15))
    for a, v, k in ((500, 1, HS["h"]), (584, -1, PUDER)): x = a; e.f(kreis(x, y - 548, 36, 42), k); [e.f(kreis(x + q * 13, y - 556, 5), SCHWARZ) for q in (-1, 1)]; e.s([(x - 16, y - 532), (x, y - 520 if v > 0 else y - 540), (x + 16, y - 532)], 7, SCHWARZ)
    for x in (230, 390, 690, 850): kasten(e, x - 30, y - 430, x + 30, y, mal(c, 1.2)); kasten(e, x + 6, y - 430, x + 30, y, mal(c, .7)); kasten(e, x - 42, y - 440, x + 42, y - 412, mal(c, 1.2))
    kasten(e, 456, y - 320, 624, y, (255, 224, 140) if licht_ else (70, 42, 48)); e.f(kreis(540, y - 318, 84, 70), (255, 224, 140) if licht_ else (70, 42, 48)); licht_ or [e.s([(540, y - 380), (540, y)], 8, SCHWARZ, False, False), e.f(kreis(516, y - 150, 10), MESS)]
    [kasten(e, 70 - i * 30, y + i * 24, 1010 + i * 30, y + i * 24 + 24, mal(c, .9 - .14 * i)) for i in range(3)]
def kaserne(e, y, c=(138, 146, 168), x0=-60, x1=1140):
    kasten(e, x0, y - 380, x1, y, c); e.f([(x0 - 30, y - 376), (x0 + 40, y - 500), (x1 - 40, y - 500), (x1 + 30, y - 376)], (70, 62, 92), False); [(kasten(e, x - 34, yy, x + 34, yy + 96, (48, 50, 78)), e.s([(x, yy), (x, yy + 96)], 7, c, False, False), e.s([(x - 34, yy + 46), (x + 34, yy + 46)], 7, c, False, False)) for x in range(x0 + 90, x1 - 40, 140) for yy in (y - 330, y - 170) if not (yy > y - 200 and abs(x - 540) < 130)]
    e.f([(430, y), (430, y - 190), (470, y - 240), (540, y - 260), (610, y - 240), (650, y - 190), (650, y)], (40, 34, 52), False)
def schloss(e, y, c=(216, 190, 176), fen=(255, 222, 130)):
    """Lustschloss mit Kuppel, hell erleuchtet"""
    kasten(e, 110, y - 180, 970, y, c); e.f([(100, y - 178), (130, y - 232), (950, y - 232), (980, y - 178)], (92, 74, 116), False); kasten(e, 410, y - 270, 670, y, mal(c, 1.1)); e.f([(400, y - 268), (414, y - 350), (470, y - 410), (540, y - 430), (610, y - 410), (666, y - 350), (680, y - 268)], (92, 74, 116)); kasten(e, 524, y - 480, 556, y - 424, MESS); [e.f([(x - 20, y - 24), (x - 20, y - 110), (x, y - 136), (x + 20, y - 110), (x + 20, y - 24)], fen, False) for x in (160, 230, 300, 370, 460, 540, 620, 710, 780, 850, 920)]; [e.f(kreis(x, y - 210, 20, 26), fen) for x in (470, 540, 610)]
def rakete(L, x, y, r, c, t0=0.0, per=1.6, n=14):
    """Feuerwerk: Strahlen wachsen und verlöschen, wiederholt"""
    w = lambda t: (0, 40 * ((max(0, t - t0) / per) % 1) ** 2, .15 + .95 * (1 - (1 - (max(0, t - t0) / per) % 1) ** 3), 0, 0 if t < t0 else min(1, 2.2 * (1 - ((t - t0) / per) % 1)))
    e = P_(L, .5, (x, y), w); [(e.s([(x + r * .25 * math.cos(a), y + r * .25 * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], 13, c), e.f(kreis(x + r * 1.1 * math.cos(a), y + r * 1.1 * math.sin(a), 11), (255, 244, 210))) for a in np.arange(n) * 2 * math.pi / n]; e.f(kreis(x, y, 20), (255, 250, 225))
def feuerwerk(L, k=1.0): [rakete(L, x, y, r * k, c, t0, p) for x, y, r, c, t0, p in ((260, 300, 170, (255, 196, 80), -.5, 1.7), (800, 250, 190, (255, 96, 96), -1.0, 1.9), (540, 190, 130, (150, 220, 255), -.2, 1.5), (930, 480, 110, (190, 240, 140), -.9, 1.6), (130, 520, 110, (240, 150, 220), -1.3, 1.8))]
def reise(L, y, gast=None, v=26, s=.66, flip=False):
    """Kutsche mit Pferd in Fahrt nach rechts"""
    p = P_(L, 1.0, (820, y), lambda t: (v * t, -14 * abs(math.sin(t * 8)), 1, .025 * math.sin(t * 8), 1)); schimmel(p, form(800, y, s * .98), False, c=(150, 92, 60)); z = P_(L, 1.0, (560, y), lambda t: (v * t, 0, 1, 0, 1)); z.s([(560, y - 160), (720, y - 190)], 12, (60, 40, 44), False, False); kutsche(L, 320, y, s, gast, v)
def strasse(L, y, c, rand, fels=False): b = E(.6); kasten(b, -80, y, 1160, 2000, c); kasten(b, -80, y, 1160, y + 14, mal(c, 1.3)); [b.s([(x, yy), (x + 90, yy)], 9, rand) for x, yy in ((60, y + 60), (420, y + 44), (780, y + 70), (240, y + 110), (900, y + 120))]; L.append(b)
def flieg(L, n, v, fn, seed=1, y0=-100):
    """Dinge fallen/ziehen vorbei"""
    r = np.random.default_rng(seed)
    for i in range(n): x, y, q = r.uniform(120, 960), r.uniform(0, 900), r.uniform(.7, 1.3); e = P_(L, 1.1, (x, y), lambda t, q=q, i=i: (20 * math.sin(t * 2 + i), v * q * t, 1, .4 * math.sin(t * 2.2 * q + i), 1)); fn(e, x, y, i)
def titelbuch(e, f, c=(120, 44, 46)):
    """Nachempfundenes Titelblatt"""
    blatt(e, f, 300, 420); e.s(f([(-262, -382), (262, -382), (262, 382), (-262, 382), (-262, -382)]), 7 * f.s, TINTE, False, False); ft(e, f, 0, -260, "Die Räuber", 108, KIRSCH); ft(e, f, 0, -160, "Ein Schauspiel", 56, fo=FK)
    g = form(*f([(0, 70)])[0], f.s); [e.s(g([(v * -150, 130), (v * 150, -130)]), 22 * f.s, (110, 116, 134), False) for v in (-1, 1)]; [e.s(g([(v * -150, 76), (v * -92, 140)]), 18 * f.s, MESS2, False, False) for v in (-1, 1)]; raeuberhut(e, form(*g([(0, 40)])[0], .62 * f.s)); ft(e, f, 0, 318, "1781", 62)
def raeuberhut(e, f): e.f(f([(-110, -96), (-96, -230), (-30, -268), (60, -256), (110, -96)]), (66, 46, 44)); e.f(f([(-240, -120), (-120, -84), (0, -74), (120, -84), (240, -130), (170, -56), (0, -30), (-170, -52)]), (66, 46, 44)); e.f(f([(-112, -140), (112, -140), (114, -96), (-112, -96)]), KIRSCH, False); e.f(f([(84, -130), (130, -260), (210, -330), (280, -320), (230, -230), (130, -110)]), SONNE); e.s(f([(96, -130), (170, -250), (260, -312)]), 7 * f.s, MESS2)
def arzttasche(e, f): c = (96, 58, 46); e.f(f([(-170, -80), (170, -80), (200, 140), (-200, 140)]), c); e.in_(np.array(f([(-170, -80), (170, -80), (200, 140), (-200, 140)])), f([(60, -100), (80, 200), (300, 200), (300, -100)]), mal(c, .6), False); e.s(f([(-70, -84), (-56, -150), (56, -150), (70, -84)]), 20 * f.s, mal(c, .5), True, False); e.f(f(kreis(0, 30, 62)), FELLW); [e.f(f(q), KIRSCH, False) for q in ([(-14, -14), (14, -14), (14, 74), (-14, 74)], [(-44, 16), (44, 16), (44, 44), (-44, 44)])]; e.f(f([(-26, -90), (26, -90), (26, -56), (-26, -56)]), MESS, False)
def lorbeer(e, f, c=(112, 160, 74)):
    """Lorbeerkranz um die Stirn"""
    for v in (-1, 1):
        for i, a in enumerate(np.linspace(.12, 1.25, 7)): x, y = v * 158 * math.sin(a), -92 - 110 * math.cos(a) * .9; d = v * (a + 1.0); e.f([(x0 * 1.0, y0) for x0, y0 in form(*f([(x, y)])[0], f.s, False, d)([(0, -54), (20, -14), (0, 26), (-20, -14)])], mal(c, 1.15 if i % 2 else .8))
def feder(e, f, c=FELLW): p = e.f(f([(0, 200), (-30, 60), (-64, -60), (-50, -200), (20, -330), (70, -200), (52, -40), (14, 60)]), c); e.rillen(p, .9, 24 * f.s, 7 * f.s, mal(c, .6), 1, .5, 3); e.s(f([(0, 300), (4, 100), (16, -280)]), 12 * f.s, (150, 126, 110), True, False)
def tintenfass(e, f): e.f(f([(-90, 0), (-110, 130), (110, 130), (90, 0)]), (54, 60, 96)); e.f(f([(-60, -50), (60, -50), (70, 10), (-70, 10)]), (78, 86, 130), False); e.f(f(kreis(0, -50, 60, 16)), SCHWARZ)
def faust(e, x, y, s=1.0, c=HR, aermel=STROCK): arm(e, [(x + 10, y + 600 * s), (x + 4, y + 300 * s), (x, y + 70 * s)], 108 * s, aermel); e.f([(x - 78 * s, y - 50 * s), (x + 78 * s, y - 50 * s), (x + 84 * s, y + 50 * s), (x + 50 * s, y + 90 * s), (x - 50 * s, y + 90 * s), (x - 84 * s, y + 40 * s)], SCHWARZ); [finger(e, [(x + (i - 1.5) * 38 * s, y - 44 * s), (x + (i - 1.5) * 37 * s, y + 20 * s)], 36 * s, c["h"]) for i in range(4)]; finger(e, [(x - 66 * s, y + 40 * s), (x + 30 * s, y + 52 * s)], 36 * s, c["h"])
def raum(L, c=(120, 92, 110), yb=960, h=1.0, fenster=True, s=4, **a):
    L += neu(mal(c, 1.1), mal(c, .5), s, h, **a); b = E(.35)
    if fenster: kasten(b, 690, 140, 1010, 560, (70, 48, 52)); kasten(b, 710, 160, 990, 540, (40, 48, 96)); b.f(kreis(900, 260, 44), (244, 236, 206)); b.f(kreis(884, 250, 40), (40, 48, 96)); [b.s(q, 14, (70, 48, 52), False, False) for q in ([(850, 150), (850, 550)], [(700, 350), (1000, 350)])]
    kasten(b, -80, yb, 1160, 2000, mal(c, .45)); L.append(b)
def publikum(L, y, n=7, seed=1, c=(44, 20, 34), tiefe=1.3): e = P_(L, tiefe, (540, y)); menge(e, y, n, 120, c, seed)


# ── Einstellungen ──
def s01():      # Schiller hinter Gittern mit dem Stück
    L = kirsch(1, 1.1, y=480, k=.8); strahlen(L, 540, 520, (226, 84, 76), .06); mitte_(L, schiller, 540, 540, 1.24, "offen", "ernst", 0, weg=lambda t: (0, 0, 1 + .05 * weich(t / 2), 0, 1)); e = P_(L, 1.2); gitter(e, xs=(90, 300, 780, 990)); [griff(e, x + v * 40, 800, v, HS, SROCK, .92) for x, v in ((300, 1), (780, -1))]
    b = P_(L, 1.3, (540, 950), wipp(.03, 2)); buch(b, form(540, 960, .62), KIRSCH); ft(b, form(540, 960, .62), 14, -60, "Die", 96, SONNE); ft(b, form(540, 960, .62), 14, 40, "Räuber", 96, SONNE); return L
def s02():
    L = gelb(2, 1.05, y=500, k=.7); strahlen(L, 540, 520, (255, 226, 140)); mitte_(L, schiller, 540, 600, 1.2, "offen", "froh"); return L
def s03():      # Militärarzt
    L = taube(3); e = E(.4); kaserne(e, 900); L.append(e); boden(L, 896, (116, 112, 104)); mitte_(L, schiller, 440, 560, 1.1, "offen", "ernst", 6, art="uniform", hut_=True); t = P_(L, 1.3, (800, 820), wipp(.05, 2.4)); arzttasche(t, form(810, 900, 1.05)); p = P_(L, 1.3, (850, 520), auf_(.1)); schild(p, form(850, 520, 1, dreh=-.05), "22 Jahre", 180, 66, 84); return L
def s04():      # an Fäden geführt
    L = taube(4, .8, y=420); w = lambda t: (12 * math.sin(t * 2.6), 0, 1, .035 * math.sin(t * 2.6), 1); e = P_(L, 1.0, (540, 100), w); [e.s([(540 + a * .5, 130), (540 + a, b)], 7, FELLW, False, False) for a, b in ((-330, 860), (330, 860), (-120, 400), (120, 400))]; schiller(e, form(540, 620, 1.05), "eng", "schmerz", art="uniform"); [griff(e, 540 + v * 310, 880, v * -1, HS, UNI, .8) for v in (-1, 1)]
    h = P_(L, 1.2, (540, 60), w); h.s([(340, 130), (740, 130)], 34, MOEBEL, False, False); h.s([(540, 60), (540, 200)], 34, mal(MOEBEL, .8), False, False); arm(h, [(900, -220), (760, -80), (610, 60)], 130, HROCK); h.s([(690, -26), (732, 20)], 40, MESS, False, False); h.f(kreis(566, 110, 72, 62), SCHWARZ); h.f(kreis(566, 110, 65, 55), HH["h"]); [finger(h, [(520 + i * 32, 84), (516 + i * 32, 150)], 30, HH["h"]) for i in range(4)]; return L
def s05():      # Kind in viel zu großer Uniform
    L = taube(5, 1.05); e = E(.4); kaserne(e, 860); L.append(e); boden(L, 856, (128, 124, 114)); g = P_(L, .9, (830, 1000)); [klein(g, x, 1010, 1.15, UNI, PUDER, hut_=True) for x in (190, 890)]; k = P_(L, 1.1, (540, 1000), wipp(.02, 3)); klein(k, 540, 1030, .72, UNI, ROT_H); f = form(540, 1030, .72); k.f(f([(-120, -160), (120, -160), (130, -90), (-130, -90)]), UNI); dreispitz(k, form(540, 720, .44)); return L
def s06():
    L = gelb(6, .95, y=480); strahlen(L, 540, 500, (255, 222, 130), .06); mitte_(L, herzog, 540, 560, 1.15, "eng", "ernst", 0, hut_=True); s = P_(L, 1.3, (540, 1010), FH(.1)); schild(s, form(540, 1060, 1), "Herzog Carl Eugen", 390, 66, 84); return L
def s07():      # Befehlsliste
    L = kirsch(7); e = P_(L, 1.0, (540, 540), wipp(.01)); f = form(540, 560, 1.06, dreh=-.02); blatt(e, f, 350, 430); ft(e, f, 0, -330, "Befehl", 130, KIRSCH); [ft(e, f, -40, -170 + i * 130, t, 92, fo=FK) for i, t in enumerate(("aufstehen", "essen", "lernen", "schlafen"))]; x, y = f([(0, 0)])[0]
    for i in range(4): h = P_(L, 1.05, (790, 390 + i * 138), auf_(.2 + .35 * i, .2)); h.f(kreis(790, 388 + i * 137, 46), KIRSCH); h.s([(768, 388 + i * 137), (786, 408 + i * 137), (816, 366 + i * 137)], 13, FELLW, False, False)
    return L
def s08():      # Kleidung: erlaubt und verboten
    L = taube(8, 1.0); e = P_(L, 1.0, (540, 200)); e.s([(90, 210), (990, 210)], 26, MOEBEL, False, False)
    def jacke(x, c, rev): f = form(x, 520, 1.0); e.s([(x, 215), (x, 290)], 14, MESS2, False, False); e.s([(x - 130, 350), (x, 285), (x + 130, 350)], 20, MOEBEL, False, False); p = e.f(f([(-70, -210), (-170, -150), (-250, 130), (-170, 160), (-130, 0), (-150, 340), (150, 340), (130, 0), (170, 160), (250, 130), (170, -150), (70, -210)]), c, False); e.in_(p, f([(50, -300), (50, 400), (400, 400), (400, -300)]), mal(c, .64), False); e.f(f([(-60, -210), (60, -210), (20, 340), (-20, 340)]), FELLW, False); [e.f(f([(v * 60, -212), (v * 130, -150), (v * 90, 60), (v * 22, 60)]), rev, False) for v in (-1, 1)]; [e.f(f(kreis(v * 84, y, 10)), MESS) for v in (-1, 1) for y in (-110, -50, 10)]
    jacke(290, SROCK, mal(SROCK, 1.4)); jacke(790, UNI, KIRSCH); k = P_(L, 1.2, (290, 560), stempel(.5)); kreuz(k, 290, 560, 190, KIRSCH, 52); h = P_(L, 1.2, (790, 960), stempel(1.1)); h.s([(700, 950), (770, 1020), (900, 880)], 44, (120, 176, 84), False, False); return L
def s09():      # heimlich bei Kerzenlicht
    L = []; raum(L, (74, 62, 104), 940, .9, x=250, y=700, r=700, k=.8); mitte_(L, schiller, 560, 560, 1.08, "offen", "froh", -14, art="uniform"); t = E(1.2); pult(t, 900); L.append(t); b = P_(L, 1.25); b.f([(380, 880), (800, 880), (860, 1020), (320, 1020)], PAPIER, False); boegen(b, 400, 912, 330, 26, 4, w=5); h = P_(L, 1.3, (640, 940), lambda t: (34 * math.sin(t * 5), 5 * math.sin(t * 13), 1, 0, 1)); feder_(h, 560, 950, HS, UNI); l = E(1.2, True, flacker=.25); k = P_(L, 1.25); kerze(k, l, 210, 720, 190, 40, .9, 560); L.append(l); return L
def s10():      # der junge Räuber
    L = [*neu((112, 138, 96), (40, 60, 56), 10, y=480)]; e = E(.4)
    for x, h in ((60, 900), (230, 760), (860, 800), (1010, 940)): e.s([(x, 1100), (x + 10, 1100 - h)], 60, (64, 50, 52), False, False); [e.f(kreis(x + a, 1060 - h + b, r), mal(RASEN2, k)) for a, b, r, k in ((-90, 70, 130, .8), (80, 40, 140, 1.0), (0, -40, 130, 1.2))]
    L.append(e); m = mitte_(L, lambda e, f, *a: (mann(e, f, 1, *a, farbe=(150, 62, 46), haar=(60, 42, 40)), raeuberhut(e, form(*f([(0, -30)])[0], f.s * 1.05)), e.s(f([(-240, 300), (0, 600), (160, 860)]), 50 * f.s, (80, 52, 42), False, False)), 500, 590, 1.1, "eng", "froh")
    w = P_(L, 1.3, (880, 900), lambda t: (0, 0, 1, .06 * math.sin(t * 3), 1)); w.s([(880, 800), (930, 300)], 30, (206, 212, 226), False); w.s([(800, 792), (970, 816)], 28, MESS, False, False); faust(w, 874, 880, .9, HR, (150, 62, 46)); return L
def s11():      # Faust gegen Krone
    L = kirsch(11, 1.05, y=420); strahlen(L, 540, 480, (236, 110, 80), .1); k = P_(L, 1.1, (540, 330), lambda t: (150 * weich((t - .35) / .5), -140 * math.sin(math.pi * min(1, max(0, t - .35) / 1.0)), 1, 1.1 * weich((t - .35) / .8), 1)); f = form(540, 420, 1.4); k.f(f([(-124, 0), (-150, -150), (-70, -80), (0, -180), (70, -80), (150, -150), (124, 0)]), MESS, False); k.f(f([(20, 0), (20, -150), (70, -80), (150, -150), (124, 0)]), mal(MESS, .7), False); k.f(f([(-128, -28), (128, -28), (126, 12), (-126, 12)]), mal(MESS, .84), False); [k.f(f(kreis(x, y, 17)), KIRSCH) for x, y in ((-150, -154), (0, -184), (150, -154))]
    h = P_(L, 1.2, (540, 900), lambda t: (0, 230 * (1 - weich(t / .4)), 1, 0, 1)); faust(h, 540, 600, 1.5, HR, (150, 62, 46)); return L
def s12():
    L = gelb(12, .95); strahlen(L, 540, 540, (255, 222, 130)); e = P_(L, 1.0, (540, 540), lambda t: (0, 0, .92 + .08 * weich(t / .3), -.03, 1)); titelbuch(e, form(540, 570, 1.12)); return L
def s13():      # Stuttgart: zu
    L = taube(13, .8); e = E(.7); theater(e, 900, (150, 150, 168), licht_=False); L.append(e); boden(L, 972, (92, 92, 104)); t = P_(L, 1.1, (540, 180)); schild(t, form(540, 150, 1), "Stuttgart", 250, 66, 96); s = P_(L, 1.3, (540, 690), stempel(.9)); f = form(540, 690, 1, dreh=-.1); s.f(f([(-300, -90), (300, -90), (300, 90), (-300, 90)]), KIRSCH, False); ft(s, f, 0, -6, "Niemals!", 130, FELLW); return L
def s14():      # Karte mit Grenze
    L = [*neu((196, 208, 158), (120, 140, 110), 14)]; e = P_(L, 1.0); p = e.f([(90, 180), (420, 130), (700, 160), (1000, 140), (1010, 560), (980, 1020), (560, 1050), (100, 1030), (70, 600)], (236, 220, 176)); e.in_(p, [(-20, 620), (300, 560), (560, 600), (800, 520), (1100, 560), (1100, 1200), (-20, 1200)], (176, 192, 214)); e.s([(70, 612), (300, 560), (560, 600), (800, 520), (1006, 556)], 20, KIRSCH, True, False); e.s([(150, 130), (210, 320), (180, 480), (240, 560)], 26, (112, 160, 196), True, False)
    for x, y, t in ((330, 340, "Mannheim"), (690, 880, "Stuttgart")): e.f([(x - 46, y), (x - 46, y - 60), (x - 16, y - 60), (x - 16, y - 100), (x + 4, y - 130), (x + 24, y - 100), (x + 24, y - 44), (x + 60, y - 44), (x + 60, y)], KIRSCH2, False); e.text((x, y + 48), t, FB(84), TINTE)
    e.text((800, 470), "Ausland", FK(92), KIRSCH); [(lambda q, u: q.f(kreis(690 - 300 * u + 70 * math.sin(u * 3), 720 - 290 * u, 13), TINTE))(P_(L, 1.05, (690 - 300 * u, 720 - 290 * u), auf_(.5 + 1.5 * u, .12)), u) for u in np.linspace(0, 1, 9)]; return L
def s15():
    L = nachtk(15, 1.1, y=700, k=.9); e = E(.8); theater(e, 900); L.append(e); boden(L, 972, (96, 74, 84)); schein_(L, 540, 760, 460, .9, .9); t = P_(L, 1.1, (540, 180)); schild(t, form(540, 150, 1), "Mannheim", 260, 66, 96, KIRSCH); g = P_(L, 1.2); [klein(g, x, 1060, .5, c, h, True) for x, c, h in ((330, UNI, STHAAR), (430, HROCK, PUDER), (690, STROCK, GHAAR), (790, SROCK, STHAAR))]; return L
def s16():      # Eintrittskarte vor Augen
    L = gelb(16, 1.0, y=480); strahlen(L, 540, 520, (255, 226, 140), .1); mitte_(L, schiller, 430, 580, 1.15, "gross", "froh", 14, art="uniform"); k = P_(L, 1.3, (840, 560), lambda t: (0, 8 * math.sin(t * 5), 1, .05 * math.sin(t * 4), 1)); f = form(790, 420, 1, dreh=-.1); k.f(f([(-210, -120), (210, -120), (210, 120), (-210, 120)]), KIRSCH, False); k.s(f([(-186, -96), (186, -96), (186, 96), (-186, 96), (-186, -96)]), 6, SONNE, False, False); ft(k, f, 0, -36, "Die Räuber", 78, SONNE); ft(k, f, 0, 46, "Eintritt", 60, FELLW); griff(k, 860, 560, -1, HS, UNI, .95); return L
def s17():
    L = taube(17, .9); e = P_(L, 1.0, (540, 560)); f = form(540, 560, 1.08, dreh=.02); blatt(e, f, 330, 430); ft(e, f, 0, -310, "Bitte um Urlaub", 92); e.s(f([(-250, -240), (250, -240)]), 6, TINTE, False, False); boegen(e, 300, 400, 480, 62, 6, w=7); s = P_(L, 1.2, (540, 620), stempel(.7)); g = form(540, 640, 1, dreh=-.16); s.s(g([(-270, -120), (270, -120), (270, 120), (-270, 120), (-270, -120)]), 22, KIRSCH, False, False); ft(s, g, 0, -8, "NEIN", 210, KIRSCH); return L
def s18():      # Winterreise
    L = [*neu((176, 196, 220), (232, 224, 226), 18)]; b = E(.3); [b.f([(x - 260, 820), (x, 820 - h), (x + 280, 820)], c, False) for x, h, c in ((150, 260, (150, 168, 196)), (560, 330, (138, 156, 188)), (960, 250, (150, 168, 196)))]; L.append(b); strasse(L, 800, (236, 234, 238), (170, 180, 204)); d = E(.5); [(d.s([(x, 830), (x, 500)], 26, (76, 58, 66), True, False), [d.s([(x, 660 - i * 50), (x + v * 90, 560 - i * 54)], 13, (76, 58, 66)) for i, v in ((0, 1), (1, -1), (2, 1))]) for x in (90, 980)]; L.append(d)
    reise(L, 960, lambda e, f: schiller(e, f, "gross", "froh", 8, koerper=False), 20); s = P_(L, 1.3, (540, 200), FH(.3)); schild(s, form(540, 200, 1), "Januar 1782", 300, 70, 100); return L
def s19():      # Vorhang geht auf
    L = gelb(19, 1.0, y=620, k=.9); boden(L, 900, (150, 92, 60)); e = P_(L, .9, (540, 900)); klein(e, 420, 960, 1.05, (150, 62, 46), (60, 42, 40), arme="hoch", mund="auf"); raeuberhut(e, form(420, 486, .42)); klein(e, 690, 960, 1.05, HROCK, PUDER, arme="offen", mund="auf"); vorhang(L, 360, .3, 1.7); publikum(L, 1040, 8, 3); return L
def toll(i0, n, g=.72, y=430):      # aufgewühlte Zuschauer
    L = kirsch(20 + i0, 1.0, y=420, k=.8)
    for k in range(n): x = 540 + (k - (n - 1) / 2) * 1080 / n; e = P_(L, 1 + .1 * (k % 2), (x, 900), lambda t, k=k: (10 * math.sin(t * 9 + k * 2), 14 * math.sin(t * 7 + k), 1, .05 * math.sin(t * 6 + k * 1.7), 1)); leut(e, form(x, y + 60 * (k % 2), g), i0 + k)
    return L
def s20(): L = toll(0, 4, .74, 420); vorhang(L, 300, -9); return L
def s21():      # rollende Augen
    L = kirsch(21, .9, y=400); e = P_(L, 1.0, (540, 480)); f = form(540, 470, 1.9); leut(e, f, 2, koerper=False); [(e.f(f(kreis(v * 55, -14, 41, 37)), SCHWARZ), e.f(f(kreis(v * 55, -14, 35, 31)), (246, 240, 228))) for v in (-1, 1)]
    for v in (-1, 1): p = P_(L, 1.0, (540 + v * 104, 443), lambda t, v=v: (30 * math.cos(t * 7) , 24 * math.sin(t * 7), 1, 0, 1)); p.f(kreis(540 + v * 104, 443, 25), SCHWARZ); p.f(kreis(532 + v * 104, 435, 8), FELLW)
    t0 = seit("rollende Augen", "geballte Fäuste") - .1
    for i, (x, C, c) in enumerate(((150, HR, UNI), (930, HH, (82, 120, 84)))): e = P_(L, 1.2, (x, 900), lambda t, i=i: (0, 900 * (1 - weich((t - t0) / .22)) + 26 * math.sin(t * 9 + i * 1.6), 1, 0, 1)); faust(e, x, 480, 1.25, C, c)
    return L
def s23():      # Aufschrei
    L = gelb(23, .95, y=420); strahlen(L, 540, 480, (255, 150, 80), .2); e = P_(L, 1.1, (540, 560), lambda t: (7 * math.sin(t * 31), 6 * math.sin(t * 27), 1 + .03 * math.sin(t * 8), 0, 1)); f = form(540, 440, 1.5); leut(e, f, 1, "zu", "ernst"); e.f(f(kreis(0, 130, 62, 62)), HS["l"]); m = e.f(f(kreis(0, 132, 48, 50)), (50, 8, 18)); e.in_(m, f([(-60, 70), (60, 70), (60, 104), (-60, 104)]), FELLW, False); e.in_(m, f(kreis(0, 180, 34, 24)), (214, 80, 84)); return L
def s24():      # Umarmung
    L = gelb(24, 1.05, y=520, k=.7); strahlen(L, 540, 560, (255, 226, 140)); w = lambda v: (lambda t: (v * 60 * (1 - weich(t / .5)), 0, 1, -v * .07, 1)); a = P_(L, 1.0, (400, 1000), w(-1)); leut(a, form(390, 580, 1.0), 3, "zu", "lach"); b = P_(L, 1.1, (680, 1000), w(1)); leut(b, form(690, 560, 1.0), 2, "zu", "lach", seite=-1); arm(b, [(900, 960), (690, 1010), (420, 920)], 110, (82, 120, 84)); b.f(kreis(400, 912, 58, 50), HS["h"]); c = P_(L, 1.15, (400, 1000), w(-1)); arm(c, [(190, 860), (420, 800), (760, 830)], 104, (116, 62, 92)); c.f(kreis(778, 832, 56, 48), HH["h"]); return L
def s25():      # berühmt
    L = kirsch(25, 1.1, y=480, k=.9); strahlen(L, 540, 520, (246, 130, 84), .14); e = mitte_(L, schiller, 540, 600, 1.2, "gross", "lach"); k = P_(L, 1.15, (540, 400), lambda t: (0, -260 * (1 - weich((t - .1) / .5)), 1, 0, 1)); lorbeer(k, form(540, 600, 1.2)); [stern(P_(L, 1.3, (x, y), lambda t, i=i: (0, 0, .6 + .5 * abs(math.sin(t * 3 + i)), .2 * t, 1)), x, y, r, SONNE) for i, (x, y, r) in enumerate(((140, 300, 70), (940, 340, 84), (210, 620, 50), (880, 640, 56), (830, 150, 46)))]; return L
def s26():      # zurück ins graue Tor
    L = taube(26, .75); e = E(.6); kaserne(e, 860, (112, 118, 142)); L.append(e); boden(L, 856, (88, 88, 100)); k = P_(L, 1.0, (540, 980), lambda t: (0, -24 * t, 1 - .07 * t, .03 * math.sin(t * 6), 1)); klein(k, 540, 1060, .9, UNI, PUDER, True, zopf=True, schritt=8); return L
def s27():      # schlafender Posten
    L = taube(27, .9); mitte_(L, lambda e, f, *a: (mann(e, f, 1, *a, farbe=UNI, haar=PUDER), rollen(e, f, PUDER, 1), dreispitz(e, f, seite=1)), 430, 610, 1.15, "zu", "auf", weg=lambda t: (0, 10 * math.sin(t * 2.2), 1, .05 + .03 * math.sin(t * 2.2), 1)); h = P_(L, 1.1); h.s([(840, 1200), (840, 360)], 30, (110, 72, 52), False, False); h.f([(840, 150), (800, 320), (840, 380), (880, 320)], (212, 218, 230), False)
    for i, (x, y, g) in enumerate(((640, 440, 90), (710, 330, 120), (770, 200, 150))): z = P_(L, 1.2, (x, y), lambda t, i=i: (8 * math.sin(t * 2 + i), -14 * t, 1, .1 * math.sin(t * 2 + i), weich((t - .3 * i) / .2))); z.text((x - 30, y), "Z", FB(g), SONNE)
    return L
def s28():      # zweite Fahrt, Frühling
    L = linde(28); b = E(.3); [b.f([(x - 320, 830), (x - 120, 830 - h), (x + 100, 830 - h * .9), (x + 340, 830)], c) for x, h, c in ((160, 210, (150, 186, 112)), (700, 260, (134, 172, 104)), (1000, 200, (150, 186, 112)))]; L.append(b); strasse(L, 800, (196, 168, 116), (150, 120, 84)); d = E(.5); strauch(d, 90, 780, .9); strauch(d, 1000, 790, .8); L.append(d); reise(L, 960, lambda e, f: schiller(e, f, "offen", "froh", 8, koerper=False), 24); s = P_(L, 1.3, (540, 200), FH(.3)); schild(s, form(540, 200, 1), "zweite Fahrt", 300, 70, 100); return L
def s29():      # ertappt
    L = nachtk(29, .8, y=520, r=620, k=1.1, c=(255, 230, 170)); mitte_(L, schiller, 540, 580, 1.2, "gross", "schmerz", -8); z = P_(L, 1.3, (900, 600), lambda t: (60 + 160 * (1 - weich(t / .25)), 30, 1, 0, 1)); arm(z, [(1160, 760), (1040, 700), (930, 640)], 120, HROCK); z.f(kreis(900, 620, 70, 62), SCHWARZ); z.f(kreis(900, 620, 63, 55), HH["h"]); finger(z, [(890, 590), (740, 540)], 42, HH["h"]); return L
def s30():      # Zelle mit Strichen
    L = []; mauer(L, (106, 112, 136), .85, x=800, y=260, k=.6, c=(230, 236, 255)); b = E(.4); kasten(b, 700, 120, 960, 380, (30, 30, 46)); kasten(b, 716, 136, 944, 364, (176, 200, 224)); [b.s([(x, 130), (x, 370)], 22, (56, 56, 74), False, False) for x in (774, 830, 886)]; L.append(b)
    for i in range(14):
        g, k = divmod(i, 5); x = 130 + g * 190 + k * 32; e = P_(L, .6, (x, 280), auf_(.15 + .12 * i, .1)); e.s([(x, 190), (x + 5, 340)] if k < 4 else [(x - 150, 320), (x + 6, 210)], 13, FELLW, False) if k < 4 else e.s([(130 + g * 190 - 20, 320), (130 + g * 190 + 116, 210)], 13, FELLW, False)
    boden(L, 1000, (70, 72, 92)); mitte_(L, schiller, 540, 680, 1.0, "offen", "ernst", -10, art="uniform"); return L
def s31():      # Feder in Ketten
    L = taube(31, .8, y=480); e = P_(L, 1.0, (540, 560), lambda t: (0, 0, 1, .02 * math.sin(t * 4), 1)); tintenfass(e, form(540, 800, 1.7)); feder(e, form(560, 470, 1.2, dreh=.12)); c = (92, 96, 118)
    for v in (-1, 1):
        k = P_(L, 1.15, (540, 560), lambda t, v=v: (v * 500 * (1 - weich(t / .4)), 0, 1, 0, 1))
        for i in range(9): x, y = 540 + v * (i * 66 + 20), 560 - v * i * 46 * (1 if i else 0); e_ = form(x, y, 1, dreh=-.6 if v > 0 else -.6); k.s(e_(kreis(0, 0, 44, 24, 20) + [(44, 0)]), 17, mal(c, 1.3) if i % 2 else mal(c, 1.9), True, False)
    s = P_(L, 1.3, (540, 600), stempel(.5)); s.s([(470, 560), (470, 470), (540, 420), (610, 470), (610, 560)], 30, (150, 156, 176), True, False); s.f([(430, 550), (650, 550), (650, 740), (430, 740)], MESS, False); s.f([(560, 550), (650, 550), (650, 740), (570, 740)], MESS2, False); s.f(kreis(540, 626, 22), TINTE); s.f([(530, 630), (550, 630), (558, 690), (522, 690)], TINTE, False); return L
def s32():      # Wegweiser
    L = gelb(32, .85, y=420); b = E(.5); b.f([(-80, 820), (300, 790), (700, 800), (1160, 780), (1160, 2000), (-80, 2000)], (132, 120, 84)); [b.f([(540 - 70, 1400), (540 + 70, 1400), (540 + v * 420 + 50, 806), (540 + v * 420 - 20, 806)], (222, 192, 138), False) for v in (-1, 1)]; L.append(b); e = P_(L, .8, (540, 800)); e.s([(540, 900), (540, 190)], 40, MOEBEL, False, False); tafelw(e, 340, 280, "Bleiben", 190, -1, 100, 66); tafelw(e, 740, 440, "Gehen", 180, 1, 100, 66); k = P_(L, 1.1, (540, 1000), wipp(.03, 2.4)); klein(k, 540, 1090, .95, UNI, PUDER, True, zopf=True); return L
def s33():      # sicherer Beruf
    L = taube(33, 1.05, y=560); e = P_(L, 1.0, (540, 900), wipp(.01)); pult(e, 850, (120, 92, 84)); arzttasche(e, form(400, 700, 1.25)); [(e.f(kreis(810, 840 - i * 32, 86, 26), MESS2), e.f(kreis(810, 832 - i * 32, 86, 26), MESS)) for i in range(8)]; s = P_(L, 1.2, (540, 250), FH(.2)); schild(s, form(540, 250, 1), "sicherer Beruf", 330, 72, 104); return L
def s34():      # Feder unter der Glasglocke
    L = taube(34, .7, y=480); e = P_(L, 1.0); e.f(kreis(540, 950, 330, 60), MOEBEL); e.f(kreis(540, 930, 330, 60), mal(MOEBEL, 1.3)); tintenfass(e, form(540, 810, .9)); feder(e, form(560, 560, 1.0, dreh=.14)); g = P_(L, 1.1); q = [(-270, 930), (-270, 480), (-220, 330), (-100, 250), (0, 236), (100, 250), (220, 330), (270, 480), (270, 930)]; g.f([(540 + x, y) for x, y in q], (190, 216, 236, 54)); g.s([(540 + x, y) for x, y in q], 14, (206, 226, 240), True, False); g.s([(330, 820), (326, 520), (380, 380)], 22, FELLW); g.f(kreis(540, 206, 32), (206, 226, 240)); h = P_(L, 1.3, (540, 1000), lambda t: (0, 90 * (1 - weich(t / .8)), 1, 0, 1)); [hand_offen(h, x, 960, v, HS, UNI, (v * -120, 500), 1.0) for x, v in ((210, 1), (870, -1))]; return L
def s35():      # Steckbrief
    L = []; mauer(L, (150, 116, 100), .9, 5, y=520); e = P_(L, 1.0, (540, 180), lambda t: (0, 0, 1, .05 * math.exp(-t) * math.sin(t * 8), 1)); f = form(540, 580, 1.12); blatt(e, f, 330, 430); ft(e, f, 0, -340, "DESERTEUR", 104, KIRSCH); ft(e, f, 0, 352, "Gesucht!", 110); e.f(f([(-220, -260), (220, -260), (220, 260), (-220, 260)]), (226, 196, 140), False); schiller(e, form(540, 560, .98), "offen", "ernst", koerper=False); [e.f(f(kreis(v * 300, -400, 14)), TINTE) for v in (-1, 1)]; return L
def s36():      # Eltern im Fenster
    L = nachtk(36, .9, y=560, k=.9); e = P_(L, .9); kasten(e, 60, 140, 1020, 1200, (120, 84, 78)); [e.s(q, 30, (74, 48, 52), False, False) for q in ([(60, 130), (1020, 130)], [(90, 140), (90, 1200)], [(990, 140), (990, 1200)], [(90, 1010), (250, 800)], [(990, 1010), (830, 800)])]; kasten(e, 210, 230, 870, 900, (74, 48, 52)); kasten(e, 236, 256, 844, 880, (255, 216, 132)); m = P_(L, .95, (540, 900), wipp(.008)); mann(m, form(390, 620, .78), 1, "offen", "schmerz", 8, (88, 100, 86), (200, 192, 186), HR, "alt"); f = form(690, 660, .74); mann(m, f, 1, "offen", "schmerz", -8, (122, 92, 120), (176, 120, 80), HS); m.f(f([(-146, -50), (-146, -180), (-70, -250), (70, -250), (146, -180), (146, -50), (96, -150), (0, -176), (-96, -150)]), FELLW)
    w = P_(L, 1.05); [w.s(q, 22, (74, 48, 52), False, False) for q in ([(540, 250), (540, 890)],)]; kasten(w, -80, 880, 1160, 2000, (120, 84, 78)); kasten(w, 180, 876, 900, 920, (74, 48, 52)); traenen(L, 690, 640, .7, 1, 42); return L
def s37():
    L = nachtk(37, 1.1, y=760, k=.9); feuerwerk(L); e = E(.7); schloss(e, 930); L.append(e); boden(L, 926, (54, 62, 64)); schein_(L, 540, 840, 640, .6, .7); return L
def s38():      # alle schauen hin
    L = nachtk(38, 1.1, y=400, k=.6); feuerwerk(L, 1.1); e = P_(L, 1.0, (540, 1000)); [klein(e, x, 1130 + 20 * (i % 2), .78, c, h, True, a, h is not ROT_H and i % 2 == 0) for i, (x, c, h, a) in enumerate(((90, HROCK, PUDER, "tief"), (270, UNI, STHAAR, "hoch"), (450, STROCK, PUDER, "tief"), (640, (82, 120, 84), GHAAR, "tief"), (820, HROCK, STHAAR, "hoch"), (1000, UNI, PUDER, "tief")))]; return L
def s39():      # zwei Freunde im Dunkeln
    L = nachtk(39, .95, y=300, k=.5); rakete(L, 860, 200, 130, (255, 150, 90), -.3, 1.8); m = mitte_(L, streicher, 760, 620, 1.02, "offen", "ernst", -10, -1); f = form(950, 1010, 1); mitte_(L, schiller, 350, 590, 1.06, "gross", "ernst", 10, hut_=True); s = P_(L, 1.3, (760, 1010), FH(1.6)); schild(s, form(770, 1020, .8), "Andreas Streicher", 360, 64, 84); return L
def s40():      # Flucht
    L = nachtk(40, 1.0, y=700, k=.5); rakete(L, 200, 240, 130, (255, 190, 90), -.3, 1.7); rakete(L, 420, 380, 90, (255, 110, 110), -.9, 1.6); e = E(.5); [kasten(e, x, 820 - h, x + b, 830, (36, 34, 66)) for x, h, b in ((-60, 210, 140), (70, 290, 110), (180, 180, 130), (310, 250, 100), (410, 160, 110))]; [e.f([(x - 10, 822 - h), (x + b / 2, 822 - h - 90), (x + b + 10, 822 - h)], (28, 24, 50), False) for x, h, b in ((-60, 210, 140), (70, 290, 110), (180, 180, 130), (310, 250, 100), (410, 160, 110))]; [kasten(e, x, y, x + 26, y + 36, (255, 214, 120)) for x, y in ((0, 680), (110, 600), (230, 700), (350, 640), (110, 700))]; L.append(e)
    strasse(L, 820, (64, 60, 84), (100, 94, 120)); reise(L, 970, lambda e, f: schiller(e, form(*f([(-60, 0)])[0], f.s * .8), "gross", "ernst", -8, hut_=True, koerper=False), 46); return L
def s41():      # leerer Geldbeutel
    L = gelb(41, .8, y=520); mitte_(L, schiller, 540, 520, 1.0, "gross", "schmerz", 0); e = P_(L, 1.2, (540, 800), wipp(.02, 3)); [e.f([(540 + v * 200, 860), (540 + v * 330, 840), (540 + v * 350, 1010), (540 + v * 270, 1060), (540 + v * 190, 1000)], FELLW) for v in (-1, 1)]; [griff(e, 540 + v * 230, 860, -v, HS, SROCK, .8) for v in (-1, 1)]; m = P_(L, 1.3, (760, 760), lambda t: (80 * math.sin(t * 2), -60 * t + 20 * math.sin(t * 7), 1, .3 * math.sin(t * 9), 1)); [m.f([(800, 800), (800 + v * 20, 740), (800 + v * 76, 730), (800 + v * 70, 800), (800 + v * 26, 830)], (176, 150, 116)) for v in (-1, 1)]; m.f(kreis(800, 795, 10, 34), TINTE); return L
def s42():      # Doktor Ritter
    L = [*neu((96, 108, 92), (40, 46, 58), 42, .95, y=480)]; mitte_(L, lambda e, f, *a: (schiller(e, f, *a), dreispitz(e, form(*f([(0, 34)])[0], f.s * 1.12)), e.f(f([(-128, 60), (0, 84), (128, 60), (142, 190), (110, 300), (0, 330), (-110, 300), (-142, 190)]), KIRSCH), [e.s(f([(-134, y), (0, y + 26), (134, y)]), 15 * f.s, mal(KIRSCH, .55)) for y in (120, 180, 240)], e.f(f([(50, 290), (120, 270), (150, 520), (70, 540)]), mal(KIRSCH, .8), False)), 540, 560, 1.12, "eng", "ernst", 0, weg=lambda t: (0, 0, 1, .03 * math.sin(t * 2), 1)); s = P_(L, 1.3, (540, 1000), stempel(seit("Monatelang versteckt", "Doktor Ritter"))); schild(s, form(540, 1010, 1, dreh=-.04), "Doktor Ritter", 300, 76, 104, KIRSCH); return L
def s43():      # Schuldscheine
    L = kirsch(43, .95); flieg(L, 5, 130, lambda e, x, y, i: (e.f([(x - 90, y - 60), (x + 90, y - 60), (x + 90, y + 60), (x - 90, y + 60)], PAPIER, False), e.text((x, y), ("12 fl.", "40 fl.", "75 fl.")[i % 3], FB(56), KIRSCH)), 4); e = P_(L, 1.0, (540, 900)); r = np.random.default_rng(2)
    for i in range(9): f = form(540 + r.uniform(-40, 40), 1010 - i * 40, 1, dreh=r.uniform(-.05, .05)); e.f(f([(-320, -40), (320, -40), (330, 14), (-330, 14)]), mal(PAPIER, .7 if i % 2 else .9), False)
    s = P_(L, 1.15, (540, 560), lambda t: (0, 0, 1, .02 * math.sin(t * 3), 1)); f = form(540, 520, 1); blatt(s, f, 300, 190); ft(s, f, 0, -80, "Rechnung", 110); ft(s, f, 0, 60, "unbezahlt", 116, KIRSCH, 6); return L
def s44():      # krank
    L = []; raum(L, (100, 112, 120), 900, .85, True, 6); e = P_(L, .9); e.f([(140, 1100), (140, 480), (540, 420), (940, 480), (940, 1100)], MOEBEL); e.f([(220, 760), (230, 530), (540, 490), (850, 530), (860, 760)], FELLW); m = P_(L, 1.0, (540, 900), lambda t: (3 * math.sin(t * 24), 0, 1, .02, 1)); schiller(m, form(540, 640, 1.0), "zu", "schmerz", koerper=False); m.f([(408, 500), (540, 474), (672, 500), (676, 572), (540, 548), (404, 572)], (196, 220, 236)); d = P_(L, 1.1); p = d.f([(80, 920), (300, 860), (540, 880), (780, 860), (1000, 920), (1020, 1500), (60, 1500)], (176, 84, 72)); d.in_(p, [(60, 850), (1020, 850), (1020, 930), (540, 940), (60, 930)], FELLW); return L
def s45():      # aber er schreibt
    L = gelb(45, 1.05, y=480, k=.8); strahlen(L, 540, 520, (255, 230, 150), .1); e = P_(L, 1.0, (540, 640)); blatt(e, form(500, 600, 1.1, dreh=-.03), 330, 420)
    for i in range(6): z = P_(L, 1.0, (200, 300), lambda t, i=i: (0, 0, 1, 0, weich((t - .28 * i) / .15))); boegen(z, 230, 300 + i * 84, 500, 60, 1, seed=i, w=10)
    h = P_(L, 1.2, (560, 700), lambda t: (150 * math.sin(t * 7), 84 * (t / .28) * .25 - 60, 1, 0, 1)); feder_(h, 480, 560, HS, SROCK); return L
def s46():      # bei Weimar
    L = linde(46, 1.05); wiese(L, 800); e = E(.6)
    for x, y, b, h, c in ((60, 830, 190, 230, (236, 206, 158)), (270, 820, 170, 290, (226, 160, 120)), (700, 820, 180, 260, (240, 218, 180)), (890, 836, 180, 210, (216, 150, 124))): kasten(e, x, y - h, x + b, y, c); e.f([(x - 16, y - h), (x + b / 2, y - h - 120), (x + b + 16, y - h)], (150, 66, 60), False); [kasten(e, x + a, y - h + q, x + a + 36, y - h + q + 52, (70, 80, 110)) for a in (28, b - 64) for q in (36, 120)]
    kasten(e, 490, 400, 620, 830, (232, 210, 172)); e.f([(474, 404), (555, 190), (636, 404)], (84, 96, 120), False); kasten(e, 530, 470, 580, 560, (70, 80, 110)); L.append(e); d = E(.9); strauch(d, 110, 920); strauch(d, 960, 930); L.append(d); w = P_(L, .3, weg=lambda t: (18 * t, 0, 1, 0, 1)); wolk(w, 220, 230, .9); wolk(w, 850, 180, .8); s = P_(L, 1.3, (540, 1000), FH(.9)); schild(s, form(540, 1000, 1), "bei Weimar", 270, 68, 96); return L
def s47():      # Freunde
    L = linde(47, 1.05, y=500); strahlen(L, 540, 560, (246, 236, 176)); mitte_(L, goethe, 760, 570, 1.04, "offen", "froh", -10, -1); mitte_(L, schiller, 330, 570, 1.02, "offen", "froh", 10, art="alt"); s = P_(L, 1.3, (540, 1000), FH(.2)); schild(s, form(310, 1050, .82), "Schiller", 190, 60, 90); schild(s, form(780, 1050, .82), "Goethe", 180, 60, 90); return L
def s48():      # Sockel
    L = gelb(48, 1.05, y=440); strahlen(L, 540, 420, (255, 232, 156), .12); e = P_(L, 1.0, (540, 900)); kasten(e, 330, 800, 750, 1200, (206, 196, 190)); kasten(e, 620, 800, 750, 1200, (150, 140, 146)); kasten(e, 290, 770, 790, 820, (226, 216, 206)); klein(e, 540, 780, 1.05, SROCK, ROT_H, arme="offen"); lorbeer(e, form(540, 292, .38)); s = P_(L, 1.1); s.text((540, 930), "Schiller", FB(110), TINTE); return L
def s49():      # kommt sich klein vor
    L = [*neu((168, 178, 150), (96, 96, 104), 49, .95)]; mitte_(L, goethe, 600, 560, 1.45, "offen", "froh", -14); k = P_(L, 1.3, (200, 1030), lambda t: (0, 0, 1.25 - .35 * weich(t / 1.4), 0, 1)); klein(k, 200, 1090, .62, SROCK, ROT_H); return L
def s50():      # Brief an den Freund
    L = nachtk(50, 1.0, x=250, y=420, k=.8); e = P_(L, 1.0); f = form(540, 560, 1.06, dreh=-.03); blatt(e, f, 340, 420); ft(e, f, -40, -310, "Lieber Freund,", 100, fo=FK); [(lambda z: boegen(z, 260, 380 + i * 84, 470, 60, 1, seed=i + 3, w=9))(P_(L, 1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .35 * i) / .2)))) for i in range(5)]; h = P_(L, 1.2, (560, 700), lambda t: (110 * math.sin(t * 7), 60 * t, 1, 0, 1)); feder_(h, 500, 480, HS, SROCK); return L
def s51():      # poetischer Lump vor Goethes Bild
    L = []; L += neu((150, 84, 84), (66, 34, 56), 51, y=380); b = P_(L, .7); kasten(b, 590, 70, 1000, 620, MESS2); kasten(b, 606, 86, 984, 604, MESS); kasten(b, 634, 114, 956, 576, (110, 140, 130)); goethe(b, form(795, 350, .74), "offen", "froh", -8, koerper=False); mitte_(L, schiller, 330, 440, .98, "offen", "schmerz", 12, art="alt", lumpen=True); return L
def s52():      # Denkmal: gleich groß
    L = linde(52, 1.05, y=420); strahlen(L, 540, 460, (246, 238, 184)); B = (112, 150, 128); H_ = dict(HS, h=(132, 172, 146)); e = P_(L, 1.0, (540, 900)); kasten(e, 190, 850, 890, 1200, (206, 196, 190)); kasten(e, 700, 850, 890, 1200, (150, 140, 146)); kasten(e, 150, 820, 930, 864, (226, 216, 206))
    for x, c in ((410, .96), (670, 1.05)): klein(e, x, 826, 1.05, mal(B, c), mal(B, .7), C=H_)
    k = P_(L, 1.15, (540, 560), lambda t: (0, 0, 1, .04 * math.sin(t * 2), 1)); [k.f(form(540 + 78 * math.cos(a), 590 + 78 * math.sin(a), 1, dreh=a)([(0, -40), (16, 0), (0, 36), (-16, 0)]), (126, 176, 78) if i % 2 else (92, 140, 62)) for i, a in enumerate(np.arange(14) * 2 * math.pi / 14)]; s = P_(L, 1.1); s.text((540, 950), "Goethe & Schiller", FB(86), TINTE); return L
def s53():      # vergessener Herzog
    L = taube(53, .75); e = P_(L, 1.0, (540, 120), lambda t: (0, 0, 1, .06 - .02 * math.sin(t * 2), 1)); kasten(e, 210, 150, 870, 1010, MESS2); kasten(e, 236, 176, 844, 984, MESS); kasten(e, 276, 216, 804, 944, (92, 100, 96)); herzog(e, form(540, 600, 1.1), "offen", "schmerz", koerper=False); netz(e, 276, 216, 300); netz(e, 804, 944, 260, -1, -1); return L
def s54():      # weggelaufen
    L = gelb(54, 1.0, y=520); strasse(L, 900, (172, 120, 78), (130, 86, 60)); m = P_(L, .9, (870, 1000), lambda t: (0, 6 * math.sin(t * 14), 1, .03 * math.sin(t * 12), 1)); herzog(m, form(850, 560, .84), "gross", "auf", -14, -1, hut_=True); k = P_(L, 1.2, (300, 900), lambda t: (-70 * t, -22 * abs(math.sin(t * 9)), 1, -.12, 1)); klein(k, 330, 1060, .95, SROCK, ROT_H, arme="offen", schritt=34, mund="auf"); [k.s([(520 + i * 20, y), (640 + i * 20, y)], 12, FELLW) for i, y in enumerate((640, 760, 880))]; return L
def s55():      # Schullektüre heute
    L = linde(55, 1.0); b = E(.4); kasten(b, 90, 130, 990, 640, MOEBEL); kasten(b, 116, 156, 964, 614, (48, 92, 78)); b.text((540, 260), "Deutsch", FK(130), FELLW); b.text((540, 400), "Lektüre:", FB(80), (206, 226, 206)); b.text((540, 510), "Die Räuber", FB(104), SONNE); L.append(b); p = P_(L, 1.0, (540, 1000)); f = form(540, 800, .78); mann(p, f, 1, "gross", "ernst", 0, (212, 96, 70), (92, 60, 48), HS); t = E(1.1); pult(t, 1030, (196, 150, 104)); L.append(t); h = P_(L, 1.2, (800, 950), wipp(.03, 3)); buch(h, form(830, 900, .6, dreh=.06), SONNE); ft(h, form(830, 900, .6, dreh=.06), 14, -60, "Die", 84, TINTE); ft(h, form(830, 900, .6, dreh=.06), 14, 30, "Räuber", 84, TINTE); return L
def s56():      # Schiller mit Buch
    L = kirsch(56, 1.1, y=520, k=.9); strahlen(L, 540, 540, (240, 116, 80), .1); mitte_(L, schiller, 460, 640, 1.12, "offen", "lach", 6); b = P_(L, 1.3, (850, 820), lambda t: (0, 8 * math.sin(t * 3), 1, .04 * math.sin(t * 2), 1)); f = form(830, 780, .72, dreh=.08); buch(b, f, SONNE); ft(b, f, 14, -70, "Die", 92, KIRSCH); ft(b, f, 14, 30, "Räuber", 92, KIRSCH); griff(b, 880, 950, -1, HS, SROCK, .9); return L


_P = ["Würdest du", "Friedrich Schiller", "Mit zweiundzwanzig", "aber nicht freiwillig", "Schon als Junge", "des Herzogs Carl", "Der bestimmt", "sogar darüber", "Heimlich schreibt", "über einen jungen", "und die ganze", "Es heißt", "In Stuttgart würde", "Aber in Mannheim", "traut sich ein", "Schiller will", "Um Urlaub", "also fährt er", "Was er dort", "Das Theater glich", "rollende Augen", None, "heisere Aufschreie", "Fremde Menschen", "Über Nacht", "Und kurz darauf", "Beim ersten Mal", "Als er ein", "fliegt er auf", "Der Herzog lässt", "und verbietet", "Jetzt muss", "Bleibt er", "darf aber nicht", "Geht er", "und kann vielleicht", "Im September", "Alle schauen", "In dieser Nacht", "in eine Kutsche", "Berühmt ist er", "Monatelang versteckt", "Er macht", "und er wird", "Aber er schreibt", "Viele Jahre", "und ist mit", "Man sollte", "Doch neben", "Einem Freund", "Gegen Goethe", "Das sehen", "Den Herzog", "weil Schiller", "Speicher dir", "Mit dieser"]
_T = {2: "gold", 9: "staub", 15: "gold", 18: "schnee", 20: "funken", 25: "gold", 37: "funken", 38: "funken", 39: "staub", 40: "staub", 45: "gold", 50: "staub", 52: "gold", 53: "staub", 56: "gold"}
_S = {2: "schlag", 5: "blende", 9: "tinte", 13: "tinte", 16: "tinte", 19: "blende", 20: "schlag", 24: "hart", 25: "schlag", 27: "blende", 29: "schlag", 32: "tinte", 37: "schlag", 41: "tinte", 46: "blende", 51: "tinte", 53: "blende", 55: "tinte"}
PLAN = [(f"s{i + 1:02d}", None if i == 0 else p, _T.get(i + 1, ""), _S.get(i + 1, "" if i == 0 else "hart")) for i, p in enumerate(_P) if p]
ZITATE = [("Das Theater glich", "Zuschauerraum", "Bericht eines Zuschauers", "Mannheim, 13. Januar 1782"), ("Gegen Goethe", "Lump", "Friedrich Schiller", "Brief an Christian Gottfried Körner, 1796")]
TITEL = ("s02", [("SCHILLER", 160, "GARABD.TTF", 104, 10, True), ("AUF DER FLUCHT", 262, "GARABD.TTF", 66, 8, False)]); SCHLUSS = [("Schreiben", 170, "GARAIT.TTF", 92, 0, False), ("verboten.", 266, "GARAIT.TTF", 92, 0, False)]
ZEITEN = {}; STOESSE = [("Um Urlaub", 0, .8)]; ERSETZEN = {"siebzehnhundertzweiundachtzig": "1782"}; STICH = (1.03, 1.0, .97)
