"""Mozart und die geheime Musik: Purpur, Aprikose und Lagunenblau. Eigene Figuren: Wolfgang mit vierzehn, Leopold Mozart, Papst Clemens XIV., Chorsänger, Schweizergardist, Mitsingende von heute; Peterskirche, Sixtinische Kapelle, London, Petrusstatue, Narrenkappe, Notenschrift. Schriftstücke und Räume sind nachempfunden."""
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
MESS, MESS2 = (240, 188, 84), (150, 96, 44)
PURPUR, PURPUR2, APRI, LAGUNE, LAGUNE2, CREME = (112, 62, 138), (46, 24, 72), (250, 176, 116), (52, 138, 150), (20, 62, 84), (250, 232, 200)
MROT, MHAAR, LROCK, LHAAR, OCKER, BRONZE = (206, 52, 44), (246, 206, 136), (58, 84, 92), (222, 218, 212), (222, 168, 104), (104, 82, 62)
MOEBEL, SROCK, ROT_H, KIRSCH, SONNE = (132, 82, 58), (44, 112, 116), (206, 104, 50), (200, 40, 52), (252, 206, 88)
HM = dict(h=(252, 218, 192), s=(214, 150, 126), t=(104, 58, 66), l=(204, 88, 88), b=(140, 98, 64))      # Mozart
HL = dict(h=(238, 192, 164), s=(184, 118, 104), t=(80, 44, 56), l=(170, 74, 76), b=(120, 110, 108))      # Leopold
HP = dict(h=(244, 204, 178), s=(190, 130, 114), t=(88, 50, 58), l=(178, 82, 80), b=(190, 180, 172))      # Papst
HS = HM
purpur = lambda s=3, h=1.0, **a: neu((128, 72, 156), (48, 24, 76), s, h, **dict(dict(c=(255, 200, 140)), **a))
apri = lambda s=5, h=1.0, **a: neu((252, 190, 126), (206, 104, 84), s, h, **a)
lagune = lambda s=7, h=1.0, **a: neu((88, 174, 180), (24, 78, 104), s, h, **dict(dict(c=(220, 255, 240), k=.4), **a))
creme = lambda s=9, h=1.0, **a: neu((250, 228, 188), (226, 160, 116), s, h, **a)
nachtv = lambda s=11, h=1.0, **a: neu((62, 46, 112), (24, 18, 56), s, h, **dict(dict(c=(255, 190, 110)), **a))
STR_P, STR_A, STR_L, STR_C = (150, 88, 176), (255, 208, 148), (112, 196, 198), (255, 240, 208)


# ── Menschen dieser Folge ──
def locke(e, f, c, seite, ys, x0=106):
    for v in (-1, 1): [(e.f(f([(v * x0, a - 28), (v * (x0 + 62), a - 24), (v * (x0 + 76), a), (v * (x0 + 62), a + 26), (v * x0, a + 28)]), c if v != seite else mal(c, .62)), e.s(f([(v * (x0 + 48), a - 12), (v * (x0 + 62), a), (v * (x0 + 48), a + 13), (v * (x0 + 36), a)]), 6 * f.s, mal(c, .5))) for a in ys]
def frisur(e, f, c, seite, hoch=226, br=1.0):
    p = e.f(f([(-114 * br, -56), (-134 * br, -130), (-92 * br, -204), (0, -hoch), (92 * br, -204), (134 * br, -130), (114 * br, -56), (92 * br, -116), (0, -142), (-92 * br, -116)]), c); e.in_(p, f([(seite * 44, -400), (seite * 44, 0), (seite * 300, 0), (seite * 300, -400)]), mal(c, .64), False); [e.s(f([(x, -138), (x * 1.1, -206)]), 6 * f.s, mal(c, .62)) for x in (-72, -36, 0, 36, 72)]
def flach(f, k=.87, um=100):
    """Kindergesicht: gestauchte Form, Kinn bleibt in der Nähe des Kragens"""
    def g(pts): q = np.asarray(pts, float).reshape(-1, 2).copy(); q[:, 1] = um + (q[:, 1] - um) * k; return f(q)
    g.s = f.s; return g
def mozart(e, f, augen="offen", mund="froh", blickx=0, seite=1, koerper=True, zunge=False, orden=False, rock_=MROT):
    """Wolfgang, vierzehn: rundes Gesicht, sandfarbenes Haar mit einer Seitenrolle, roter Rock mit Goldborte"""
    s = f.s
    for v in (-1, 1): e.f(f([(v * 60, 140), (v * 128, 120), (v * 112, 190), (v * 60, 196)]), (30, 26, 40), False)      # Zopfschleife
    if koerper:
        hals(e, f, HM); gewand(e, f, rock_, seite, FELLW); e.f(f([(-80, 220), (80, 220), (112, 460), (104, 1300), (-104, 1300), (-112, 460)]), CREME, False); [e.f(f(kreis(0, y, 11)), MESS) for y in range(470, 1200, 84)]
        for v in (-1, 1): e.s(f([(v * 92, 226), (v * 132, 470), (v * 128, 1200)]), 26 * s, MESS if v != seite else MESS2, True, False); [e.s(f([(v * 156, y), (v * 238, y + 8)]), 14 * s, MESS if v != seite else MESS2) for y in (420, 500, 580)]
        e.f(f([(-74, 166), (74, 166), (92, 236), (60, 410), (0, 450), (-60, 410), (-92, 236)]), FELLW); [e.s(f([(-58, y), (0, y + 20), (58, y)]), 5 * s, (176, 160, 170)) for y in (236, 290, 344, 396)]
    g = flach(f); kopf(e, g, HM, seite, augen, mund, blickx, 1.15); [e.f(g(kreis(v * 88, 54, 26, 22)), (244, 150, 130) if v != seite else (160, 86, 84)) for v in (-1, 1)]; [e.f(g(kreis(x, y, 5)), HM["s"]) for x, y in ((-48, 44), (-62, 30), (46, 44))]
    if zunge: e.f(g([(-26, 120), (26, 120), (28, 176), (0, 200), (-28, 176)]), (226, 96, 104)); e.s(g([(0, 130), (0, 176)]), 5 * s, (160, 50, 66))
    locke(e, g, MHAAR, seite, (-2,), 112); p = e.f(g([(-122, -40), (-150, -120), (-128, -190), (-70, -236), (0, -250), (70, -236), (128, -190), (150, -120), (122, -40), (108, -96), (64, -128), (20, -112), (-24, -134), (-72, -116), (-104, -84)]), MHAAR); e.in_(p, g([(seite * 50, -400), (seite * 50, 0), (seite * 300, 0), (seite * 300, -400)]), mal(MHAAR, .68), False); [e.s(g([(x * .9, -130), (x * 1.25, -180), (x * .9, -232)]), 7 * s, mal(MHAAR, .7)) for x in (-90, -45, 0, 45, 90)]
    if orden:
        e.s(f([(-100, 236), (-64, 350), (0, 400), (64, 350), (100, 236)]), 26 * s, KIRSCHR, True, False); ordenskreuz(e, form(*f([(0, 480)])[0], s * .74))
def leopold(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Leopold Mozart, fünfzig: lange Nase, kräftige Brauen, weiße Perücke mit zwei Rollen"""
    s = f.s
    if koerper:
        hals(e, f, HL); gewand(e, f, LROCK, seite, FELLW); e.f(f([(-80, 220), (80, 220), (110, 460), (100, 1300), (-100, 1300), (-110, 460)]), OCKER, False); [e.f(f(kreis(0, y, 11)), MESS2) for y in range(430, 1200, 84)]
        for v in (-1, 1): e.f(f([(v * 78, 210), (v * 196, 256), (v * 186, 420), (v * 128, 470), (v * 110, 800), (v * 88, 480)]), mal(LROCK, 1.45 if v != seite else .7), False)
        e.f(f([(-76, 160), (76, 160), (92, 240), (40, 380), (0, 400), (-40, 380), (-92, 240)]), FELLW); [e.s(f([(-58, y), (0, y + 18), (58, y)]), 5 * s, (170, 160, 170)) for y in (230, 284, 336)]
    kopf(e, f, HL, seite, augen, mund, blickx, .98); q = e.f(f([(-10, -44), (12, -44), (28, 6), (36, 52), (26, 78), (0, 88), (-26, 78), (-32, 54), (-16, 10)]), HL["h"]); e.in_(q, f([(seite * 6, -60), (seite * 13, 20), (seite * 8, 120), (seite * 90, 120), (seite * 90, -60)]), HL["s"]); e.s(f([(-30, 60), (-18, 80), (0, 87), (20, 80), (34, 60)]), 6 * s, HL["t"])
    for v in (-1, 1): e.s(f([(v * 14, -58), (v * 50, -80), (v * 104, -62)]), 20 * s, HL["b"]); e.s(f([(v * 44, 62), (v * 72, 88), (v * 74, 122)]), 6 * s, HL["s"])
    locke(e, f, LHAAR, seite, (-34, 32)); frisur(e, f, LHAAR, seite, 236)
def papst(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Papst Clemens XIV.: rote Samtmütze mit weißem Pelzrand, roter Schulterkragen, Brustkreuz"""
    s = f.s
    for v in (-1, 1): e.f(f([(v * 92, -90), (v * 140, -60), (v * 152, 20), (v * 128, 74), (v * 100, 40)]), LHAAR if v != seite else mal(LHAAR, .62)); [e.s(f([(v * 112, y), (v * 136, y + 8)]), 6 * s, mal(LHAAR, .55)) for y in (-30, 6, 40)]
    if koerper:
        hals(e, f, HP); gewand(e, f, FELLW, seite, FELLW); p = e.f(f([(-76, 196), (-210, 236), (-340, 330), (-392, 600), (-200, 690), (0, 720), (200, 690), (392, 600), (340, 330), (210, 236), (76, 196)]), MROT); e.in_(p, f([(seite * 90, 100), (seite * 120, 800), (seite * 600, 800), (seite * 600, 100)]), mal(MROT, .55), False); e.s(f([(-388, 604), (-200, 692), (0, 722), (200, 692), (388, 604)]), 34 * s, FELLW, True, False); e.s(f([(0, 250), (0, 700)]), 26 * s, FELLW, False, False)
        e.f(f([(-80, 170), (80, 170), (110, 244), (0, 292), (-110, 244)]), FELLW); e.s(f([(-150, 260), (-70, 430), (0, 480), (70, 430), (150, 260)]), 10 * s, MESS, True, False); [e.f(f(q), MESS, False) for q in ([(-13, 470), (13, 470), (13, 610), (-13, 610)], [(-50, 506), (50, 506), (50, 532), (-50, 532)])]
    kopf(e, f, HP, seite, augen, mund, blickx, 1.04, alt=True); [e.f(f(kreis(v * 84, 58, 24, 18)), (226, 140, 124) if v != seite else (150, 80, 80)) for v in (-1, 1)]
    p = e.f(f([(-126, -92), (-150, -170), (-110, -246), (0, -272), (110, -246), (150, -170), (126, -92), (0, -124)]), MROT); e.in_(p, f([(seite * 40, -400), (seite * 50, 0), (seite * 300, 0), (seite * 300, -400)]), mal(MROT, .58), False); e.s(f([(-130, -84), (-70, -112), (0, -122), (70, -112), (130, -84)]), 40 * s, FELLW, True, False)
def saenger(e, f, i=0, augen="offen", mund="auf", blickx=0, seite=1, koerper=True):
    """Chorsänger der päpstlichen Kapelle: violetter Talar, weißes Chorhemd"""
    i %= 4; H_ = ((60, 42, 40), (196, 190, 184), (150, 96, 56), (52, 44, 60))[i]; C = (HR, HL, HM, HP)[i]
    if koerper:
        hals(e, f, C); gewand(e, f, FELLW, seite, PURPUR); e.f(f([(-72, 166), (72, 166), (92, 240), (0, 280), (-92, 240)]), PURPUR); [e.s(f([(x, 330), (x * 1.15, 760), (x * 1.2, 1100)]), 12 * f.s, (176, 158, 176)) for x in (-150, -70, 20, 110)]
    mann(e, f, seite, augen, mund, blickx, FELLW, H_, C, "alt" if i == 1 else "kurz", koerper=False, br=(1, .96, 1.08, 1.02)[i])
def garde(e, f, augen="eng", mund="ernst", blickx=0, seite=1, koerper=True):
    """Schweizergardist: gestreifte Uniform, Helm mit roter Feder"""
    s = f.s
    if koerper:
        hals(e, f, HR); gewand(e, f, (54, 78, 150), seite, FELLW)
        for x in (-300, -190, -80, 80, 190, 300): e.f(f([(x * .62 - 20, 268), (x * .62 + 20, 268), (x + 30, 620), (x + 32, 1300), (x - 28, 1300), (x - 30, 620)]), (238, 158, 56) if abs(x) != 190 else MROT, False)
        e.f(f([(-120, 180), (120, 180), (150, 236), (90, 280), (0, 262), (-90, 280), (-150, 236)]), FELLW); [e.s(f([(x, 190), (x * 1.2, 262)]), 6 * s, (160, 150, 170)) for x in (-96, -50, 0, 50, 96)]
    kopf(e, f, HR, seite, augen, mund, blickx); e.s(f([(-60, 96), (-24, 84), (0, 92), (24, 84), (60, 96)]), 20 * s, (74, 48, 40)); St = (176, 186, 202)
    e.f(f([(-10, -230), (-40, -330), (30, -420), (150, -400), (210, -300), (110, -330), (40, -240)]), MROT); p = e.f(f([(-122, -96), (-120, -180), (-70, -250), (0, -276), (70, -250), (120, -180), (122, -96)]), St); e.in_(p, f([(seite * 36, -400), (seite * 40, 0), (seite * 300, 0), (seite * 300, -400)]), mal(St, .6), False); e.f(f([(-226, -128), (-120, -98), (0, -84), (120, -98), (226, -128), (150, -62), (0, -44), (-150, -62)]), mal(St, 1.1)); e.s(f([(0, -276), (0, -90)]), 14 * s, mal(St, .7))
def helleb(e, x0, y0, x1, y1):
    """Hellebarde vom Fuß (x0, y0) zur Spitze (x1, y1)"""
    a = math.atan2(x1 - x0, y0 - y1); e.s([(x0, y0), (x1, y1)], 28, (116, 74, 52), False, False); f = form(x1, y1, 1, False, a); e.f(f([(0, -210), (26, -80), (16, 20), (-16, 20), (-26, -80)]), (206, 212, 226), False); e.f(f([(10, -60), (120, -110), (150, -20), (120, 60), (10, 20)]), (184, 192, 210)); e.f(f([(-10, -40), (-90, -10), (-10, 14)]), (160, 168, 190), False)
def heutig(e, f, augen="zu", mund="lach", blickx=0, seite=1, koerper=True):
    """Mitsingende von heute mit Kopfhörern"""
    mann(e, f, seite, augen, mund, blickx, (70, 176, 170), (120, 66, 46), HM, "frau", koerper=koerper); e.s(f([(-142, -40), (-146, -170), (-70, -246), (0, -258), (70, -246), (146, -170), (142, -40)]), 24 * f.s, (40, 36, 58), True, False); [(e.f(f(kreis(v * 142, 0, 34, 58)), (40, 36, 58)), e.f(f(kreis(v * 150, 0, 20, 40)), MESS)) for v in (-1, 1)]


# ── Bewährtes aus früheren Folgen ──
def dreispitz(e, f, c=(44, 40, 56), rand=FELLW, seite=1):
    s = f.s; e.f(f([(-112, -150), (-104, -250), (-40, -292), (40, -292), (104, -250), (112, -150)]), mal(c, 1.3))
    for v in (-1, 1): P = [(0, -98), (v * 120, -116), (v * 232, -178), (v * 262, -214), (v * 176, -250), (v * 84, -240), (0, -206)]; e.f(f(P), c if v != seite else mal(c, .55), False); e.s(f([(v * 262, -214), (v * 176, -250), (v * 84, -240), (0, -206)]), 15 * s, rand if v != seite else mal(rand, .7), False, False)
    e.s(f([(0, -206), (0, -98)]), 9 * s, mal(c, .4), False, False)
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
def kreuz(e, x, y, r, c=ZINN, w=44): [e.s([(x - r, y - v * r), (x + r, y + v * r)], w, c, False, False) for v in (-1, 1)]
def wolk(e, x, y, s=1.0, c=(250, 246, 236)): [e.f(kreis(x + a * s, y + b * s, r * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 84), (70, -4, 66), (120, 20, 44))]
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
gang = lambda v=60, a=8, w=7: (lambda t: (v * t, -abs(a * math.sin(t * w)), 1, 0, 1))
stempel = lambda t0: (lambda t: (0, 0, 1 + 1.3 * (1 - weich((t - t0) / .16)), 0, weich((t - t0) / .08)))
def reise(L, y, gast=None, v=26, s=.66, flip=False):
    """Kutsche mit Pferd in Fahrt nach rechts"""
    p = P_(L, 1.0, (820, y), lambda t: (v * t, -14 * abs(math.sin(t * 8)), 1, .025 * math.sin(t * 8), 1)); schimmel(p, form(800, y, s * .98), False, c=(150, 92, 60)); z = P_(L, 1.0, (560, y), lambda t: (v * t, 0, 1, 0, 1)); z.s([(560, y - 160), (720, y - 190)], 12, (60, 40, 44), False, False); kutsche(L, 320, y, s, gast, v)
def strasse(L, y, c, rand, fels=False): b = E(.6); kasten(b, -80, y, 1160, 2000, c); kasten(b, -80, y, 1160, y + 14, mal(c, 1.3)); [b.s([(x, yy), (x + 90, yy)], 9, rand) for x, yy in ((60, y + 60), (420, y + 44), (780, y + 70), (240, y + 110), (900, y + 120))]; L.append(b)
def lorbeer(e, f, c=(112, 160, 74)):
    """Lorbeerkranz um die Stirn"""
    for v in (-1, 1):
        for i, a in enumerate(np.linspace(.12, 1.25, 7)): x, y = v * 158 * math.sin(a), -92 - 110 * math.cos(a) * .9; d = v * (a + 1.0); e.f([(x0 * 1.0, y0) for x0, y0 in form(*f([(x, y)])[0], f.s, False, d)([(0, -54), (20, -14), (0, 26), (-20, -14)])], mal(c, 1.15 if i % 2 else .8))
def feder(e, f, c=FELLW): p = e.f(f([(0, 200), (-30, 60), (-64, -60), (-50, -200), (20, -330), (70, -200), (52, -40), (14, 60)]), c); e.rillen(p, .9, 24 * f.s, 7 * f.s, mal(c, .6), 1, .5, 3); e.s(f([(0, 300), (4, 100), (16, -280)]), 12 * f.s, (150, 126, 110), True, False)
def tintenfass(e, f): e.f(f([(-90, 0), (-110, 130), (110, 130), (90, 0)]), (54, 60, 96)); e.f(f([(-60, -50), (60, -50), (70, 10), (-70, 10)]), (78, 86, 130), False); e.f(f(kreis(0, -50, 60, 16)), SCHWARZ)
def raum(L, c=(120, 92, 110), yb=960, h=1.0, fenster=True, s=4, **a):
    L += neu(mal(c, 1.1), mal(c, .5), s, h, **a); b = E(.35)
    if fenster: kasten(b, 690, 140, 1010, 560, (70, 48, 52)); kasten(b, 710, 160, 990, 540, (40, 48, 96)); b.f(kreis(900, 260, 44), (244, 236, 206)); b.f(kreis(884, 250, 40), (40, 48, 96)); [b.s(q, 14, (70, 48, 52), False, False) for q in ([(850, 150), (850, 550)], [(700, 350), (1000, 350)])]
    kasten(b, -80, yb, 1160, 2000, mal(c, .45)); L.append(b)


# ── Dinge und Orte dieser Folge ──
def note_(e, x, y, s=1.0, c=TINTE, art=1, dreh=0.0):
    """Notenkopf bei (x, y); art 1 Viertel, 2 Achtel, 3 Achtelpaar"""
    f = form(x, y, s, False, dreh); K = lambda a, b: e.f(f([(a + p * .94 - q * .34, b + p * -.34 + q * .94) for p, q in kreis(0, 0, 30, 21)]), c)
    K(0, 0); e.s(f([(27, -6), (27, -140)]), 10 * s, c, False, False)
    if art == 2: e.f(f([(24, -142), (34, -142), (66, -96), (62, -40), (54, -84), (24, -106)]), c)
    if art == 3: K(104, -14); e.s(f([(131, -20), (131, -154)]), 10 * s, c, False, False); e.f(f([(22, -144), (136, -158), (136, -126), (22, -112)]), c, False)
def system(e, f, x0, x1, y, seed=1, c=TINTE, n=7, h=15):
    """Fünf Notenlinien mit Noten"""
    [e.s(f([(x0, y + k * h), (x1, y + k * h)]), 4 * f.s, mal(c, 1.9), False, False) for k in range(5)]; r = np.random.default_rng(seed)
    for x in np.linspace(x0 + 50, x1 - 40, n): q = f([(x, y + h * 4 - float(r.integers(0, 7)) * h / 2)])[0]; note_(e, q[0], q[1], .42 * f.s, c, int(r.integers(1, 3)))
def notenblatt(e, f, titel="Miserere", b=300, h=400, n=4, g=104, sub=None):
    blatt(e, f, b, h); y = -h + 50
    if titel: ft(e, f, 0, -h + 80, titel, g, PURPUR2); y = -h + 170
    if sub: ft(e, f, 0, -h + 168, sub, 62, TINTE, fo=FK); y += 70
    d = (h - 30 - y) / n; [system(e, f, -b + 36, b - 36, y + i * d + 20, i + 3, n=max(4, int(b / 46))) for i in range(n)]
def noten_flug(L, n, c=(255, 226, 160), seed=1, vx=0, vy=-60, x=(100, 980), y=(200, 900), s=.9, tiefe=1.15):
    r = np.random.default_rng(seed)
    for i in range(n): X, Y = r.uniform(*x), y[0] + (y[1] - y[0]) * (i + .5) / n; q = r.uniform(.7, 1.3); e = P_(L, tiefe, (X, Y), lambda t, q=q, i=i: (vx * q * t + 16 * math.sin(t * 2 + i), vy * q * t, 1, .14 * math.sin(t * 2.4 + i), 1)); note_(e, X, Y, s * r.uniform(.8, 1.2), c, 1 + i % 3)
def ordenskreuz(e, f):
    for a in range(4): g = form(*f([(0, 0)])[0], f.s, False, a * math.pi / 2); e.f(g([(-16, -14), (-74, -130), (0, -104), (74, -130), (16, -14)]), MESS, False); e.f(g([(-8, -30), (-48, -108), (0, -88), (48, -108), (8, -30)]), FELLW, False)
    e.f(f(kreis(0, 0, 32)), MESS); e.f(f(kreis(0, 0, 20)), MROT); e.f(f([(-18, 112), (18, 112), (12, 176), (-12, 176)]), MESS, False); stern(e, *f([(0, 196)])[0], 46 * f.s, MESS)
def lupe(e, x, y, r, gr=(1, 1), glas=True):
    if glas: e.f(kreis(x, y, r, n=40), (206, 236, 236, 70))
    d = r * .707; e.s([(x + d, y + d), (x + d + r * .95, y + d + r * .95)], r * .30, SCHWARZ, False, False); e.s([(x + d, y + d), (x + d + r * .9, y + d + r * .9)], r * .22, MOEBEL, False, False); e.s(kreis(x, y, r, n=40) + [(x + r, y)], r * .16, MESS, True, False); e.s([(x - r * .6, y - r * .2), (x - r * .3, y - r * .6)], r * .1, FELLW)
def petersdom(e, x, y, s=1.0, c=(240, 206, 160), k=(104, 150, 168)):
    """Peterskirche: Säulenfront und Kuppel, Boden bei y"""
    f = form(x, y, s); K = lambda a, b, cc, d, col: e.f(f([(a, b), (cc, b), (cc, d), (a, d)]), col, False)
    K(-130, -420, 130, -300, mal(c, .9)); [K(a, -400, a + 18, -310, mal(c, .55)) for a in range(-114, 110, 42)]; p = e.f(f([(-136, -416), (-126, -500), (-80, -570), (0, -604), (80, -570), (126, -500), (136, -416)]), k); e.in_(p, f([(30, -700), (40, -300), (200, -300), (200, -700)]), mal(k, .62), False); [e.s(f([(a * 1.25, -418), (a, -520), (a * .25, -598)]), 6 * s, mal(k, .6)) for a in (-88, -44, 0, 44, 88)]
    K(-26, -650, 26, -596, c); e.f(f([(-32, -648), (0, -696), (32, -648)]), k); [e.f(f(q), MESS, False) for q in ([(-5, -760), (5, -760), (5, -690), (-5, -690)], [(-22, -742), (22, -742), (22, -730), (-22, -730)])]
    K(-330, -310, 330, 0, c); K(200, -310, 330, 0, mal(c, .78)); K(-346, -330, 346, -300, mal(c, 1.1)); e.f(f([(-130, -326), (0, -390), (130, -326)]), mal(c, 1.1), False); [(K(a - 15, -290, a + 15, 0, mal(c, 1.14)), K(a + 4, -290, a + 15, 0, mal(c, .68))) for a in (-290, -200, -110, 110, 200, 290)]; [K(a - 22, -130, a + 22, 0, mal(c, .36)) for a in (-245, -155, 155, 245)]; K(-46, -190, 46, 0, mal(c, .3)); [K(a - 20, -250, a + 20, -180, mal(c, .42)) for a in (-245, -155, 155, 245)]
def pinie(e, x, y, h=420, s=1.0): e.s([(x, y), (x + 8, y - h * .5), (x - 4, y - h)], 24 * s, (96, 62, 56), True, False); [e.f(kreis(x + a * s, y - h + b * s, r * s, r * .52 * s), c) for a, b, r, c in ((-70, 10, 90, (46, 98, 84)), (74, 14, 86, (36, 80, 74)), (0, -24, 110, (66, 124, 98)))]
def kapelle(L, h=1.0, y=900, rueck=True):
    """Sixtinische Kapelle, frei gezeichnet: bemaltes Tonnengewölbe, Fenster, blaue Altarwand"""
    L += neu((124, 86, 120), (54, 32, 66), 21, h, y=420, k=.7); b = E(.35); W_ = lambda q, c: b.f(q, mal(c, h), False)
    W_([(-80, -60), (300, 330), (300, 800), (-80, 1150)], (176, 128, 112)); W_([(1160, -60), (780, 330), (780, 800), (1160, 1150)], (132, 90, 92)); W_([(-80, -80), (1160, -80), (780, 330), (300, 330)], (214, 160, 116)); F = ((94, 150, 166), (220, 112, 84), (112, 156, 112), (236, 190, 104), (150, 100, 156))
    ze = (-80, 60, 165, 245, 300, 330)
    for i, (a, c) in enumerate(zip(ze, ze[1:])):
        xa = lambda u, yy: 540 + (u - .5) * (1240 - 760 * (yy + 80) / 410)
        for j in range(5): u, v = j / 5 + .015, (j + 1) / 5 - .015; W_([(xa(u, a + 5), a + 5), (xa(v, a + 5), a + 5), (xa(v, c - 4), c - 4), (xa(u, c - 4), c - 4)], F[(i * 2 + j) % 5]); m, n_ = (xa(u, a) + xa(v, a)) / 2, (a + c) / 2; g = (c - a) * .34; b.f(kreis(m, n_, g * 1.3, g * .8), mal((246, 206, 166), h)); b.f(kreis(m + g * .9, n_ - g * .4, g * .4), mal((246, 206, 166), h))
    for v in (-1, 1):
        for k, (x, yy, w, hh) in enumerate(((430, 230, 86, 260), (320, 350, 50, 180))): X = 540 + v * x; b.f([(X - w / 2, yy + hh), (X - w / 2, yy + 40), (X, yy), (X + w / 2, yy + 40), (X + w / 2, yy + hh)], mal((255, 236, 180), h), False)
    W_([(300, 330), (780, 330), (780, 800), (300, 800)], (66, 116, 168)); r = np.random.default_rng(4); [(b.f(kreis(x, yy, 15, 24), mal((236, 180, 140), h)), b.f(kreis(x, yy - 28, 9), mal((246, 206, 170), h))) for x, yy in zip(r.uniform(325, 755, 34), r.uniform(370, 690, 34))]; b.f(kreis(540, 480, 60, 76), mal((255, 226, 140), h)); b.f(kreis(540, 490, 20, 44), mal((240, 184, 144), h)); b.f(kreis(540, 436, 14), mal((246, 206, 170), h)); L.append(b)
    d = E(.5); kasten(d, -80, y, 1160, 2000, mal((96, 64, 88), h)); [d.s([(540 + a * .5, y), (540 + a * 2.4, 1500)], 8, mal((140, 100, 116), h), False, False) for a in range(-560, 600, 160)]; L.append(d)
def truhe(e, f, offen=False):
    c = (140, 84, 54); e.f(f([(-280, -60), (280, -60), (280, 220), (-280, 220)]), c, False); e.f(f([(130, -60), (280, -60), (280, 220), (150, 220)]), mal(c, .62), False)
    if offen: e.f(f([(-280, -60), (-300, -290), (0, -330), (300, -290), (280, -60)]), mal(c, .5), False); e.f(f([(-246, -66), (-262, -262), (0, -296), (262, -262), (246, -66)]), (52, 30, 44), False)
    else: e.f(f([(-280, -60), (-280, -170), (-200, -246), (0, -262), (200, -246), (280, -170), (280, -60)]), mal(c, 1.15))
    [e.f(f([(x, -60), (x + 40, -60), (x + 40, 220), (x, 220)]), MESS2, False) for x in (-226, 186)]; e.f(f([(-284, -74), (284, -74), (284, -42), (-284, -42)]), MESS, False)
    if not offen: [e.s(f([(x + 20, -60), (x + 24, -226)]), 38 * f.s, MESS2, False, False) for x in (-226, 180)]
    e.f(f([(-54, -76), (54, -76), (54, 50), (0, 76), (-54, 50)]), MESS, False); e.f(f(kreis(0, -24, 17)), TINTE); e.f(f([(-8, -20), (8, -20), (14, 30), (-14, 30)]), TINTE, False)
def petrus(e, x, y, s=1.0):
    """Sitzende Bronzestatue des Petrus, der rechte Fuß ragt über den Sockel. (x, y): Boden des Sockels"""
    f = form(x, y, s); B, D, M = BRONZE, mal(BRONZE, .55), (206, 196, 190); e.f(f([(-230, -330), (190, -330), (190, 0), (-230, 0)]), M, False); e.f(f([(60, -330), (190, -330), (190, 0), (80, 0)]), mal(M, .74), False); e.f(f([(-250, -352), (214, -352), (214, -318), (-250, -318)]), mal(M, 1.1), False)
    e.f(f([(-210, -350), (-210, -960), (-150, -1010), (-90, -960), (-90, -350)]), mal(M, .8), False); e.f(f([(-210, -350), (110, -350), (110, -590), (-210, -590)]), mal(M, .9), False); e.f(f(kreis(-10, -1010, 118)), MESS); e.f(f(kreis(-10, -1010, 96)), mal(MESS, .8))
    p = e.f(f([(-80, -900), (-130, -820), (-136, -560), (-60, -520), (60, -500), (120, -400), (110, -350), (220, -350), (224, -480), (196, -610), (70, -650), (76, -800), (40, -900)]), B); e.in_(p, f([(-200, -560), (60, -600), (190, -560), (130, -340), (-200, -340)]), D, False); [e.s(f(q), 11 * s, D) for q in ([(-90, -840), (-40, -700), (-70, -560)], [(-20, -860), (10, -720), (60, -660)], [(120, -600), (160, -480), (160, -370)], [(160, -610), (196, -500), (200, -370)])]
    e.f(f([(130, -376), (230, -384), (300, -352), (318, -326), (296, -314), (130, -316)]), mal(B, 1.3)); [e.s(f([(292 - i * 2, -346 + i * 9), (312, -338 + i * 8)]), 4 * s, D) for i in range(3)]; e.s(f([(40, -800), (120, -760), (130, -900)]), 50 * s, B, True, False); [e.s(f([(130 + i * 16, -910), (134 + i * 16, -980)]), 15 * s, mal(B, 1.2), False, False) for i in (-1, 0)]; e.s(f([(-60, -780), (10, -720), (50, -740)]), 46 * s, mal(B, .85), True, False); e.s(f([(50, -740), (60, -640)]), 13 * s, MESS, False, False); e.f(f([(60, -650), (96, -650), (96, -620), (60, -620)]), MESS, False); e.s(f(kreis(48, -762, 22) + [(70, -762)]), 11 * s, MESS, True, False)
    g = form(*f([(-10, -1000)])[0], s); e.f(g(kreis(0, 0, 66, 78)), mal(B, 1.25)); e.f(g([(-64, 6), (-50, 70), (0, 112), (50, 70), (64, 6), (20, 36), (-20, 36)]), D); [e.f(g(kreis(a, b, 21)), D) for a, b in ((-58, -30), (-44, -62), (-14, -78), (20, -76), (48, -56), (60, -26))]; [e.f(g(kreis(v * 24, -8, 8)), TINTE) for v in (-1, 1)]; e.s(g([(0, -6), (4, 20)]), 8 * s, D)
def narrenkappe(e, f):
    """Kappe mit drei Zipfeln und Schellen"""
    for q, c, b in (([(-120, -96), (-130, -230), (-60, -250), (-170, -330), (-270, -290), (-300, -170), (-220, -230), (-170, -190)], LAGUNE, (-300, -160)), ([(120, -96), (130, -230), (60, -250), (170, -330), (270, -290), (300, -170), (220, -230), (170, -190)], MESS, (300, -160)), ([(-84, -130), (-110, -260), (-30, -400), (10, -440), (40, -390), (110, -260), (84, -130)], PURPUR, (10, -450))): e.f(f(q), c); e.f(f(kreis(b[0], b[1], 26)), (255, 222, 120)); e.s(f([(b[0] - 14, b[1] + 6), (b[0] + 14, b[1] + 6)]), 6 * f.s, TINTE)
    [e.f(f([(x, -104), (x + 50, -104), (x + 25, -40)]), c, False) for x, c in zip(range(-130, 110, 52), (MESS, LAGUNE, MESS, PURPUR, MESS))]; e.s(f([(-134, -100), (0, -126), (134, -100)]), 30 * f.s, FELLW, True, False)
def frage(e, x, y, g, c=MROT): e.text((x, y), "?", FB(g), c)
def brief(e, f, kopf_="Rom, 14. April 1770", n=8, b=320, h=420): blatt(e, f, b, h); ft(e, f, 0, -h + 74, kopf_, 62, fo=FK); q = f([(-b + 50, -h + 150)])[0]; boegen(e, q[0], q[1], (b * 2 - 110) * f.s, (h * 2 - 210) / n * f.s, n, seed=6, w=8 * f.s)
def mozklein(e, x, y, s=1.0, **k): klein(e, x, y, s, MROT, MHAAR, **dict(dict(C=HM, zopf=True), **k))
def denkblase(e, x, y, rx, ry, zx, zy, c=FELLW): e.f(kreis(x, y, rx, ry, 30), c); [e.f(kreis(x + rx * .8 * math.cos(a), y + ry * .76 * math.sin(a), rx * .36), c) for a in np.arange(0, 6.28, .7)]; [e.f(kreis(x + (zx - x) * u, y + (zy - y) * u, r), c) for u, r in ((.72, 30), (.87, 20), (1.0, 12))]
KIRSCHR = (190, 36, 52)


# ── Einstellungen ──
def s01():      # Mozart mit dem Notenblatt
    L = purpur(1, 1.15, y=480, k=.9); strahlen(L, 540, 520, STR_P, .07); mitte_(L, mozart, 470, 540, 1.26, "offen", "lach", 14, weg=lambda t: (0, 0, 1 + .04 * weich(t / 1.5), .012 * math.sin(t * 3), 1)); b = P_(L, 1.3, (830, 760), lambda t: (0, 8 * math.sin(t * 4), 1, .05 * math.sin(t * 3), 1)); notenblatt(b, form(800, 680, .74, dreh=.1), "Miserere", 250, 320, 3, 110); griff(b, 850, 930, -1, HM, MROT, .95); return L
def s02():      # der bestohlene Papst
    L = purpur(2, 1.0, y=460, k=.8); mitte_(L, papst, 540, 540, 1.16, "gross", "auf", -6); e = P_(L, 1.3, (860, 1000), wipp(.03, 3)); e.s([(880, 1300), (880, 830)], 22, MESS, False, False); e.f([(720, 620), (1040, 590), (1040, 830), (720, 860)], MOEBEL, False); e.f([(740, 640), (1020, 614), (1020, 800), (740, 828)], mal(MOEBEL, .55), False); e.s([(716, 860), (1044, 830)], 24, MESS, False, False); q = P_(L, 1.35, (880, 720), auf_(.5)); frage(q, 880, 712, 200, SONNE_); return L
SONNE_ = (255, 218, 110)
def s03():      # Märchenbuch mit Titel
    L = apri(3, 1.0, y=600, k=.8); strahlen(L, 540, 640, STR_A, .08); e = P_(L, 1.0, (540, 700), wipp(.01)); f = form(540, 690, 1.0)
    e.f(f([(-460, -270), (460, -270), (480, 310), (-480, 310)]), (110, 44, 62), False)
    for v in (-1, 1): p = e.f(f([(0, -250), (v * 120, -286), (v * 430, -270), (v * 440, 270), (v * 130, 256), (0, 290)]), PAPIER); e.in_(p, f([(0, -300), (v * 50, -300), (v * 30, 300), (0, 300)]), mal(PAPIER, .72), False)
    ft(e, f, -230, -190, "Es war einmal", 62, MROT, fo=FK); q = f([(-390, -120)])[0]; boegen(e, q[0], q[1], 330, 54, 7, w=8); mozklein(e, 740, 900, .6, mund="froh"); note_(e, 870, 640, .8, PURPUR, 3); note_(e, 620, 620, .7, MROT, 2); return L
def s04():      # Lupe
    L = lagune(4, 1.0, y=520); e = P_(L, 1.0, (540, 560)); notenblatt(e, form(500, 560, 1.06, dreh=-.03), "Mozart & Papst", 330, 420, 4, 88); l = P_(L, 1.25, (560, 560), lambda t: (-150 + 190 * weich(t / 2.6), 60 * math.sin(t * 1.9), 1, 0, 1)); l.f(kreis(580, 560, 170, n=40), (236, 250, 240)); l.text((580, 556), "wahr?", FB(120), MROT); lupe(l, 580, 560, 178, glas=False); return L
def s05():      # Kutsche im April
    L = lagune(5, 1.2); b = E(.3); [b.f([(x - 320, 830), (x - 120, 830 - h), (x + 100, 830 - h * .9), (x + 340, 830)], c) for x, h, c in ((160, 230, (120, 158, 118)), (700, 280, (104, 144, 112)), (1000, 200, (120, 158, 118)))]; L.append(b); strasse(L, 800, (222, 176, 120), (168, 120, 86)); d = E(.5); pinie(d, 110, 830, 380, .9); pinie(d, 1000, 820, 440, .9); L.append(d); reise(L, 960, lambda e, f: mozart(e, f, "gross", "lach", 8, koerper=False), 10, .6); s = P_(L, 1.3, (540, 200), FH(.05)); schild(s, form(540, 190, 1), "April 1770", 280, 72, 104); return L
def s06():      # Vater und Sohn
    L = apri(6, 1.0, y=500); strahlen(L, 540, 540, STR_A); mitte_(L, leopold, 770, 510, 1.08, "offen", "ernst", -8, -1); mitte_(L, mozart, 320, 600, 1.0, "offen", "lach", 8); s = P_(L, 1.3, (540, 1000), FH(.1)); schild(s, form(290, 1060, .82), "Wolfgang", 220, 62, 92, MROT); t = P_(L, 1.3, (780, 1000), FH(1.9)); schild(t, form(790, 1060, .82), "Leopold", 200, 62, 92); return L
def s07():      # Rom
    L = creme(7, 1.0, y=420, k=.7); e = E(.3); sonne(e, 800, 280, 90, (255, 214, 130)); L.append(e); d = E(.6); petersdom(d, 540, 850, 1.0); L.append(d); h = E(.8); [(kasten(h, x, 870 - hh, x + b, 880, c), h.f([(x - 14, 872 - hh), (x + b / 2, 872 - hh - 54), (x + b + 14, 872 - hh)], (176, 84, 62), False), [kasten(h, x + b * .2 + k * b * .4, 900 - hh, x + b * .2 + k * b * .4 + 26, 944 - hh, (90, 56, 70)) for k in (0, 1)]) for x, hh, b, c in ((-30, 200, 170, (226, 150, 104)), (130, 130, 120, (240, 190, 130)), (850, 150, 120, (236, 178, 120)), (960, 230, 160, (214, 136, 100)))]; kasten(h, -80, 860, 1160, 2000, (196, 132, 92)); L.append(h); p = E(.95); pinie(p, 210, 960, 330, .8); pinie(p, 900, 960, 360, .8); L.append(p)
    g = P_(L, 1.1, (540, 1000), gang(16, 6)); klein(g, 480, 1080, .5, LROCK, LHAAR, True, zopf=True); mozklein(g, 580, 1080, .4, hinten=True, arme="hoch"); s = P_(L, 1.3, (230, 300), FH(1.5)); schild(s, form(230, 240, 1), "Rom", 150, 76, 130, MROT); return L
def s08():      # Sixtinische Kapelle mit Chor
    L = []; kapelle(L, 1.05); c = P_(L, 1.0, (540, 1000), wipp(.006, 3)); [klein(c, 170 + i * 148, 1040 - 20 * (i % 2), .62, FELLW, ((60, 42, 40), (196, 190, 184), (150, 96, 56))[i % 3], mund="auf") for i in range(6)]; [c.f([(170 + i * 148 - 64, 1046 - 20 * (i % 2)), (170 + i * 148 - 54, 980 - 20 * (i % 2)), (170 + i * 148 + 54, 980 - 20 * (i % 2)), (170 + i * 148 + 64, 1046 - 20 * (i % 2))], PURPUR, False) for i in range(6)]; return L
def s09():      # drei Sänger nah
    L = purpur(9, 1.1, y=420, k=.9)
    for k, (x, i) in enumerate(((210, 1), (870, 3), (540, 0))): e = P_(L, 1 + .1 * (k == 2), (x, 900), lambda t, k=k: (0, 8 * math.sin(t * 3 + k), 1, .025 * math.sin(t * 2.4 + k), 1)); saenger(e, form(x, 560 + 50 * (k == 2), .9), i, "zu" if k == 1 else "offen")
    noten_flug(L, 5, SONNE_, 3, 0, -50, y=(120, 420)); return L
def s10():      # Notenblatt Miserere
    L = apri(10, 1.05, y=520); strahlen(L, 540, 540, STR_A, .1); e = P_(L, 1.0, (540, 540), lambda t: (0, 0, .9 + .1 * weich(t / .35), -.02, 1)); notenblatt(e, form(540, 590, 1.14), "Miserere", 330, 420, 4, 138, "Gregorio Allegri"); return L
def s11():      # nur dort: Kapelle von außen mit Nadel
    L = lagune(11, 1.05); d = E(.6); c = (232, 190, 140); d.f([(250, 940), (250, 470), (540, 330), (830, 470), (830, 940)], c, False); d.f([(640, 940), (640, 380), (830, 470), (830, 940)], mal(c, .7), False); d.f([(220, 480), (540, 322), (860, 480), (860, 440), (540, 280), (220, 440)], (170, 82, 64), False); [d.f([(x - 30, 660), (x - 30, 560), (x, 520), (x + 30, 560), (x + 30, 660)], (74, 50, 76), False) for x in (380, 540, 700)]; d.f([(480, 940), (480, 780), (540, 730), (600, 780), (600, 940)], (74, 42, 52)); L.append(d); boden(L, 936, (176, 126, 92))
    n = P_(L, 1.2, (540, 300), lambda t: (0, -360 * (1 - weich(t / .35)) - 16 * abs(math.sin(t * 4)), 1, 0, 1)); n.f([(540, 300), (446, 130), (460, 40), (540, 0), (620, 40), (634, 130)], MROT); n.f(kreis(540, 112, 42), FELLW); s = P_(L, 1.3, (540, 1000), FH(.4)); schild(s, form(540, 1040, 1), "nur hier", 220, 70, 106, MROT); return L
def s12():      # nur die Karwoche
    L = purpur(12, 1.0); e = P_(L, 1.0, (540, 560), wipp(.008)); f = form(540, 560, 1.0); blatt(e, f, 400, 420); e.f(f([(-400, -420), (400, -420), (400, -270), (-400, -270)]), MROT, False); ft(e, f, 0, -350, "April", 130, FELLW); [e.s(f([(x, -450), (x, -390)]), 22, MESS2, False, False) for x in (-250, 250)]
    for r in range(4):
        for c in range(7): n = r * 7 + c + 1; ft(e, f, -336 + c * 112, -200 + r * 150, str(n), 66, TINTE if r == 1 else (150, 130, 130))
    k = P_(L, 1.1, (540, 510), stempel(.4)); k.s(form(540, 512, 1)([(-380, -66), (380, -66), (400, 0), (380, 66), (-380, 66), (-400, 0), (-380, -66)]), 18, MROT, True, False); return L
def s13():      # Truhe und Gardist
    L = lagune(13, .75, x=340, y=720, k=.8); boden(L, 960, (64, 70, 92)); t = P_(L, 1.0, (340, 800)); truhe(t, form(330, 800, 1.0)); mitte_(L, garde, 800, 500, .92, "eng", "ernst", -12, -1); h = P_(L, 1.2, (980, 900)); helleb(h, 990, 1300, 990, 300); griff(h, 1000, 880, -1, HR, (54, 78, 150), .8); return L
def s14():      # Leopold schreibt
    L = []; raum(L, (150, 104, 110), 940, 1.0, x=250, y=640, r=700, k=.8); mitte_(L, leopold, 560, 540, 1.1, "offen", "ernst", -12); t = E(1.2); pult(t, 900, MOEBEL); L.append(t); b = P_(L, 1.25); b.f([(360, 880), (800, 880), (860, 1030), (300, 1030)], PAPIER, False); boegen(b, 380, 912, 340, 28, 4, w=5); h = P_(L, 1.3, (640, 940), lambda t: (34 * math.sin(t * 5), 5 * math.sin(t * 13), 1, 0, 1)); feder_(h, 560, 950, HL, LROCK); l = E(1.2, True, flacker=.25); k = P_(L, 1.25); kerze(k, l, 200, 720, 190, 40, .9, 560); L.append(l); return L
def s15():      # Sänger zwischen Hellebarden
    L = purpur(15, .8, y=430, k=.8); mitte_(L, saenger, 540, 380, .96, 2, "gross", "schmerz"); [(lambda e, v=v: helleb(e, 540 - v * 480, 1150, 540 + v * 390, 300))(P_(L, 1.25, (540, 700), lambda t, v=v: (-v * 500 * (1 - weich((t - .15) / .3)), 0, 1, 0, 1))) for v in (-1, 1)]; return L
def s16():      # eine Stimme mitnehmen: verboten
    L = apri(16, .85, y=420); e = P_(L, 1.0, (540, 420), lambda t: (0, -24 * weich(t / .8), 1, .02 * math.sin(t * 4), 1)); notenblatt(e, form(540, 400, .84, dreh=.05), "Stimme 1", 270, 330, 3, 104); griff(e, 690, 690, -1, HR, FELLW, .95); k = P_(L, 1.3, (540, 420), stempel(.9)); kreuz(k, 540, 410, 260, MROT, 62); return L
def s17():      # ausgeschlossen
    L = nachtv(17, 1.0, y=420, k=.5); e = E(.6); c = (120, 104, 150); kasten(e, 150, -60, 930, 950, c); [kasten(e, 150, y, 930, y + 6, mal(c, .7)) for y in range(20, 940, 92)]; e.f([(290, 950), (290, 420), (380, 230), (540, 130), (700, 230), (790, 420), (790, 950)], mal(c, 1.4)); p = e.f([(330, 950), (330, 440), (410, 270), (540, 186), (670, 270), (750, 440), (750, 950)], (118, 68, 54)); e.s([(540, 190), (540, 950)], 12, TINTE, False, False); [e.s([(x, 300), (x, 940)], 6, (78, 42, 42), False, False) for x in (400, 470, 610, 680)]; [e.s([(a, y), (b, y)], 22, MESS2, False, False) for a, b in ((336, 500), (580, 744)) for y in (480, 800)]; [e.s(kreis(x, 650, 24) + [(x + 24, 650)], 10, MESS, True, False) for x in (500, 580)]; L.append(e); boden(L, 946, (58, 48, 88))
    k = P_(L, 1.1, (540, 1000), lambda t: (0, 20 * t, 1, .02 * math.sin(t * 3), 1)); klein(k, 540, 1090, .74, (150, 110, 70), (60, 42, 40), True); s = P_(L, 1.3, (540, 560), stempel(1.2)); f = form(540, 560, 1, dreh=-.08); s.f(f([(-350, -80), (350, -80), (350, 80), (-350, 80)]), MROT, False); ft(s, f, 0, -4, "Ausgeschlossen", 108, FELLW); return L
def s18():      # nackte Angst
    L = [*neu((132, 40, 62), (40, 14, 44), 18, 1.0, y=900, c=(255, 130, 60), k=.9)]; mitte_(L, lambda e, f, *a: mann(e, f, 1, *a, farbe=(120, 92, 64), haar=(60, 42, 40)), 540, 520, 1.16, "gross", "schmerz", weg=lambda t: (4 * math.sin(t * 26), 0, 1, 0, 1)); [hand_offen(P_(L, 1.15), 540 + v * 270, 660, -v, HR, (120, 92, 64), (v * 90, 500), .95) for v in (-1, 1)]
    for i in range(9): x = -20 + i * 135; e = P_(L, 1.35, (x, 1180), lambda t, i=i: (8 * math.sin(t * 5 + i), 0, 1 + .09 * math.sin(t * 8 + i * 2), .05 * math.sin(t * 4 + i), 1)); h = 230 + 70 * (i % 3); [e.f([(x - b, 1240), (x - b * .9, 1180 - hh * .3), (x - b * .2, 1180 - hh * .6), (x, 1180 - hh), (x + b * .5, 1180 - hh * .5), (x + b, 1180 - hh * .2), (x + b, 1240)], c) for b, hh, c in ((100, h, (236, 88, 40)), (62, h * .62, (255, 190, 84)))]
    return L
def s19():      # Mozart in der Bank
    L = []; kapelle(L, .8); mitte_(L, lambda e, f, *a: saenger(e, f, 1, "zu", "ernst"), 150, 480, .84); e = P_(L, .95); mann(e, form(900, 480, .86), -1, "zu", "ernst", 0, (90, 62, 80), (60, 42, 40), HR, koerper=True); mitte_(L, mozart, 530, 640, .98, "offen", "froh", 0); b = P_(L, 1.3); kasten(b, -80, 950, 1160, 2000, mal(MOEBEL, .8)); kasten(b, -80, 940, 1160, 984, mal(MOEBEL, 1.35)); return L
def s20():      # lauschendes Ohr
    L = purpur(20, 1.1, x=300, y=520, k=.9); strahlen(L, 690, 560, STR_P, .05); e = P_(L, 1.0, (700, 560)); H_ = HM; p = e.f([(520, 1300), (470, 900), (430, 560), (520, 240), (800, 60), (1180, 20), (1180, 1300)], H_["h"]); e.in_(p, [(940, 0), (900, 1300), (1200, 1300), (1200, 0)], H_["s"], False); e.f([(430, 330), (480, 130), (700, -40), (1180, -60), (1180, 250), (960, 240), (820, 300), (740, 250), (600, 330), (520, 420)], MHAAR); [e.s([(560 + i * 110, 300 - i * 20), (620 + i * 110, 120), (740 + i * 110, 10)], 14, mal(MHAAR, .65)) for i in range(4)]
    e.f([(700, 380), (790, 330), (890, 370), (920, 500), (870, 630), (820, 760), (740, 790), (690, 720), (700, 600)], H_["t"]); e.f([(712, 390), (790, 346), (874, 384), (900, 500), (852, 620), (804, 742), (744, 770), (706, 712), (716, 600)], mal(H_["h"], 1.02)); e.s([(740, 440), (800, 400), (850, 450), (850, 540), (800, 620), (780, 700)], 24, H_["s"]); e.f([(736, 540), (780, 500), (806, 550), (780, 620), (740, 630)], H_["t"])
    for i in range(6): n = P_(L, 1.2, (100, 540), lambda t, i=i: (660 * (((t * .42 + i / 6) % 1)), 90 * math.sin(6.28 * ((t * .42 + i / 6) % 1) + i), 1 - .55 * ((t * .42 + i / 6) % 1), 0, min(1, 5 * (1 - (t * .42 + i / 6) % 1)))); note_(n, 70, 560, 1.15, SONNE_, 1 + i % 3)
    return L
def s21():      # Uhr
    L = lagune(21, 1.0, y=500); strahlen(L, 540, 500, STR_L, .1); e = P_(L, 1.0, (540, 520)); e.f(kreis(540, 520, 330, n=40), MESS2); e.f(kreis(540, 520, 310, n=40), MESS); e.f(kreis(540, 520, 274, n=40), PAPIER); p = [(540, 520)] + [(540 + 250 * math.sin(a), 520 - 250 * math.cos(a)) for a in np.linspace(0, math.pi / 3, 9)]; e.f(p, (240, 150, 110), False); [e.s([(540 + 232 * math.sin(a), 520 - 232 * math.cos(a)), (540 + 262 * math.sin(a), 520 - 262 * math.cos(a))], 14, TINTE, False, False) for a in np.arange(12) * math.pi / 6]
    z = P_(L, 1.02, (540, 520), lambda t: (0, 0, 1, math.pi / 3 * weich(t / 1.6), 1)); z.s([(540, 560), (540, 290)], 20, TINTE, False, False); e2 = P_(L, 1.04); e2.s([(540, 520), (420, 440)], 26, TINTE, False, False); e2.f(kreis(540, 520, 26), MROT); s = P_(L, 1.3, (540, 960), FH(.3)); schild(s, form(540, 980, 1), "über 10 Minuten", 360, 70, 100, MROT); return L
def s22():      # neun Stimmen
    L = purpur(22, 1.05, y=480, k=.7)
    for i in range(9): x, y = 210 + 330 * (i % 3), 230 + 320 * (i // 3); e = P_(L, 1.0, (x, y), lambda t, i=i: (0, 5 * math.sin(t * 4 + i), .2 + .8 * weich((t - .16 * i) / .2), .02 * math.sin(t * 3 + i), weich((t - .16 * i) / .1))); kasten(e, x - 152, y - 146, x + 152, y + 146, MESS); kasten(e, x - 142, y - 136, x + 142, y + 136, (APRI, LAGUNE, (150, 96, 170))[(i + i // 3) % 3]); f = form(x, y + 4, .5); saenger(e, f, i, koerper=False); e.f(kreis(x + 118, y + 112, 36), MROT); e.text((x + 118, y + 108), str(i + 1), FB(54), FELLW)
    return L
def s23():      # Heimweg mit Ohrwurm
    L = nachtv(23, 1.1, x=800, y=250, k=.6); e = E(.5); e.f(kreis(830, 210, 74), (255, 236, 190)); [(kasten(e, x, 900 - h, x + b, 910, c), e.f([(x - 12, 902 - h), (x + b / 2, 902 - h - 60), (x + b + 12, 902 - h)], (92, 46, 70), False), [kasten(e, x + b * .2 + k * b * .42, 940 - h + r * 130, x + b * .2 + k * b * .42 + 40, 1000 - h + r * 130, (255, 206, 120) if (k + r + int(x)) % 2 else (40, 30, 64)) for k in (0, 1) for r in (0, 1)]) for x, h, b, c in ((-40, 480, 200, (120, 84, 130)), (160, 380, 180, (140, 92, 120)), (720, 360, 180, (130, 86, 126)), (900, 460, 220, (112, 76, 122)))]; petersdom(e, 530, 880, .5, (150, 120, 160), (84, 84, 140)); L.append(e); boden(L, 890, (78, 58, 100)); k = P_(L, 1.1, (480, 1000), gang(40, 14, 8)); mozklein(k, 430, 1080, .88, schritt=18, mund="froh")
    for i, (x, y, a) in enumerate(((330, 470, 3), (480, 390, 2), (620, 480, 1), (250, 600, 1), (640, 620, 2))): n = P_(L, 1.15, (430, 700), lambda t, i=i: (40 * t + 10 * math.sin(t * 3 + i), 14 * math.sin(t * 4 + i * 1.7), 1, 0, 1)); note_(n, x, y, .8, SONNE_, a)
    return L
def s24():      # aus dem Kopf aufschreiben
    L = []; raum(L, (84, 66, 120), 940, .95, x=250, y=640, r=700, k=.9); mitte_(L, mozart, 560, 560, 1.1, "offen", "froh", -14); t = E(1.2); pult(t, 900, MOEBEL); L.append(t); b = P_(L, 1.25); b.f([(330, 860), (830, 860), (900, 1060), (260, 1060)], PAPIER, False); g = form(570, 960, 1); [system(b, g, -230, 190, y, 80 + y, n=6, h=11) for y in (-70, 20)]; h = P_(L, 1.3, (640, 940), lambda t: (60 * math.sin(t * 6), 6 * math.sin(t * 15), 1, 0, 1)); feder_(h, 570, 960, HM, MROT); l = E(1.2, True, flacker=.25); k = P_(L, 1.25); kerze(k, l, 170, 700, 200, 42, 1.0, 600); L.append(l); noten_flug(L, 3, SONNE_, 5, -20, 40, x=(300, 420), y=(200, 520), s=.7); return L
def s25():      # stolzer Vater
    L = apri(25, 1.1, y=480, k=.8); strahlen(L, 540, 520, STR_A, .14); mitte_(L, leopold, 540, 560, 1.24, "zu", "lach", 0, weg=lambda t: (0, -10 * abs(math.sin(t * 3)), 1 + .05 * weich(t / 1.2), 0, 1)); return L
def s26():      # Wir haben es schon
    L = lagune(26, 1.0, y=420); strahlen(L, 540, 480, STR_L, .1); mitte_(L, leopold, 340, 470, 1.02, "offen", "lach", 12); b = P_(L, 1.3, (800, 500), lambda t: (0, 300 * (1 - weich(t / .35)) + 6 * math.sin(t * 5), 1, .04 * math.sin(t * 3), 1)); notenblatt(b, form(790, 410, .74, dreh=.06), "Miserere", 250, 330, 3, 110); griff(b, 850, 660, -1, HL, LROCK, .9); return L
def s27():      # Mozart zeigt den Stapel
    L = apri(27, 1.0, y=420); strahlen(L, 540, 430, STR_A, .1); e = P_(L, 1.0, (540, 800)); r = np.random.default_rng(3); [e.f(form(540 + r.uniform(-30, 30), 790 - i * 26, 1, dreh=r.uniform(-.03, .03))([(-250, -16), (250, -16), (258, 14), (-258, 14)]), mal(PAPIER, .72 if i % 2 else .96), False) for i in range(10)]; k = P_(L, 1.1, (540, 540), lambda t: (0, -18 * abs(math.sin(t * 5)), 1, 0, 1)); mozklein(k, 540, 556, .7, arme="hoch", mund="auf"); noten_flug(L, 4, PURPUR, 7, 0, -50, x=(90, 250), y=(200, 700), s=.8); noten_flug(L, 4, PURPUR, 8, 0, -50, x=(800, 940), y=(200, 700), s=.8); return L
def s28():      # der Brief
    L = creme(28, .95); e = P_(L, 1.0, (540, 560), lambda t: (0, 0, .94 + .06 * weich(t / .4), 0, 1)); brief(e, form(540, 560, 1.12, dreh=-.03)); m = P_(L, 1.1, (540, 560), lambda t: (0, 0, 1, 0, weich((t - .5) / .3))); m.f(form(540, 560, 1.12, dreh=-.03)([(-280, -28), (270, -28), (270, 36), (-280, 36)]), (255, 190, 70, 110), False); return L
def s29():      # einzige Quelle
    L = purpur(29, .6, y=300, k=.3); s = E(.5, True); s.strahl([(470, -40), (610, -40), (860, 940), (220, 940)], (255, 226, 150), .9); e = P_(L, .9); e.f(kreis(540, 930, 360, 70), (70, 40, 96)); e.f(kreis(540, 905, 360, 70), (136, 84, 158)); L.append(s); b = P_(L, 1.0, (540, 600), schwimm); umschlag(b, form(540, 640, 1.35), MROT); t = P_(L, 1.3, (540, 250), FH(.3)); schild(t, form(540, 250, 1), "nur 1 Quelle", 290, 74, 108, MROT); return L
def s30():      # Zweifel
    L = lagune(30, .95, y=500); e = P_(L, .9, (540, 560)); brief(e, form(540, 580, 1.0, dreh=.03)); [(lambda q: frage(q, x, y, g, c))(P_(L, 1.2, (x, y), lambda t, i=i: (0, 10 * math.sin(t * 3 + i), .3 + .7 * weich((t - .25 * i) / .2), .14 * math.sin(t * 2.5 + i), weich((t - .25 * i) / .1)))) for i, (x, y, g, c) in enumerate(((300, 420, 380, MROT), (780, 560, 440, PURPUR), (440, 850, 320, (210, 110, 50))))]; return L
def s31():      # offenes Geheimnis
    L = purpur(31, 1.0, y=640, k=.9); boden(L, 960, (70, 40, 92)); t = P_(L, 1.0, (540, 800)); truhe(t, form(540, 800, 1.15), True); schein_(L, 540, 660, 420, .7, 1.0); [(lambda n: note_(n, 540 + (i - 3) * 30, 680, 1.0, SONNE_, 1 + i % 3))(P_(L, 1.15, (540, 680), lambda t, i=i: ((i - 3) * 130 * weich(t / 1.6), -(330 + 120 * (i % 2)) * weich(t / 1.3) + 10 * math.sin(t * 3 + i), .4 + .6 * weich(t / .6), .2 * math.sin(t * 2 + i), 1))) for i in range(7)]; s = P_(L, 1.3, (540, 860), lambda t: (0, 0, 1, .06 * math.sin(t * 2), 1)); f = form(540, 960, 1, dreh=-.05); schild(s, f, "streng geheim", 300, 70, 100); k = P_(L, 1.35, (540, 960), stempel(.7)); k.s(f([(-320, 30), (320, -30)]), 26, MROT, False, False); return L
def s32():      # London
    L = [*neu((150, 176, 190), (84, 104, 134), 32, 1.0, y=420, c=(240, 244, 255), k=.4)]; e = E(.5); c = (196, 190, 184); kasten(e, 330, 330, 750, 780, c); kasten(e, 620, 330, 750, 780, mal(c, .7)); [(kasten(e, x, 250, x + 84, 790, mal(c, 1.1)), kasten(e, x + 54, 250, x + 84, 790, mal(c, .66)), e.f([(x - 8, 256), (x + 10, 190), (x + 42, 140), (x + 74, 190), (x + 92, 256)], (84, 96, 128)), e.s([(x + 42, 150), (x + 42, 80)], 8, TINTE, False, False), e.f([(x + 42, 84), (x + 92, 98), (x + 42, 116)], MROT, False)) for x in (290, 706)]; [e.f([(x - 18, y + 70), (x - 18, y + 16), (x, y), (x + 18, y + 16), (x + 18, y + 70)], (60, 56, 88), False) for x in (430, 510, 590, 670) for y in (400, 560)]; [kasten(e, x, 306, x + 34, 336, c) for x in range(376, 700, 58)]; L.append(e)
    d = E(.7); [(kasten(d, x, 790 - h, x + b, 800, k), d.f([(x - 10, 792 - h), (x + b / 2, 792 - h - 60), (x + b + 10, 792 - h)], (104, 64, 72), False)) for x, h, b, k in ((-40, 150, 130, (176, 140, 120)), (100, 200, 130, (196, 160, 130)), (840, 190, 120, (190, 150, 124)), (970, 140, 150, (170, 130, 118)))]; kasten(d, -80, 790, 1160, 2000, (70, 112, 136)); [d.s([(x, y), (x + 60, y - 8), (x + 120, y)], 9, (150, 188, 200)) for x, y in ((60, 850), (420, 880), (820, 850), (240, 960), (700, 970))]; L.append(d); s = P_(L, 1.3, (540, 960), FH(.1)); schild(s, form(540, 150, .95), "London", 200, 70, 112, MROT); p = P_(L, 1.25, (540, 900), lambda t: (0, 300 * (1 - weich((t - 1.2) / .35)), 1, -.03, weich((t - 1.2) / .2))); notenblatt(p, form(540, 870, .62, dreh=.02), "Miserere", 330, 300, 2, 130, "öffentliches Konzert"); return L
def s33():      # Mozart als Kind in London
    L = apri(33, 1.0, x=300, y=300, k=.6); b = E(.4); kasten(b, 660, 120, 1000, 540, MOEBEL); kasten(b, 684, 144, 976, 516, (160, 186, 200)); [(kasten(b, x, 350, x + 46, 516, (130, 140, 160)), b.f([(x - 4, 352), (x + 23, 290), (x + 50, 352)], (84, 96, 128), False)) for x in (720, 880)]; kasten(b, 760, 390, 886, 516, (146, 154, 170)); [b.s(q, 14, MOEBEL, False, False) for q in ([(830, 130), (830, 530)], [(670, 320), (990, 320)])]; kasten(b, -80, 960, 1160, 2000, (150, 82, 72)); L.append(b)
    m = P_(L, 1.0, (400, 900), lambda t: (0, 0, 1, .03 * math.sin(t * 5), 1)); mozart(m, form(400, 560, .88), "offen", "lach", 12); c = P_(L, 1.15, (700, 850)); col = (64, 132, 128); c.f([(230, 830), (1160, 830), (1160, 1000), (230, 1000)], col, False); c.f([(230, 1000), (1160, 1000), (1160, 2000), (230, 2000)], mal(col, .5), False); c.f([(230, 800), (1160, 800), (1160, 836), (230, 836)], FELLW, False); [kasten(c, x, 800, x + 24, 824, TINTE) for i, x in enumerate(range(270, 1160, 46)) if i % 7 not in (2, 6)]; c.s([(230, 910), (1160, 910)], 10, MESS, False, False); [(lambda h: griff(h, x, 800, v, HM, MROT, .62))(P_(L, 1.25, (x, 800), lambda t, v=v: (16 * math.sin(t * 5), -12 * abs(math.sin(t * 9 + v)), 1, 0, 1))) for x, v in ((350, 1), (620, -1))]; s = P_(L, 1.3, (540, 200), FH(.3)); schild(s, form(330, 190, .9), "8 Jahre alt", 260, 66, 94); return L
def s34():      # schon mal gehört?
    L = lagune(34, 1.0, x=700, y=340); mitte_(L, mozart, 400, 650, 1.1, "offen", "ernst", 12); d = P_(L, 1.1, (700, 300), lambda t: (0, 6 * math.sin(t * 2), .05 + .95 * weich(t / .4), 0, 1)); denkblase(d, 740, 270, 220, 130, 520, 430); system(d, form(740, 250, 1), -180, 180, -20, 12, PURPUR2, 5, 20); return L
def s35():      # dick aufgetragen
    L = creme(35, 1.0, y=480); w = P_(L, .8); w.f([(110, 190), (700, 190), (700, 800), (110, 800)], MOEBEL, False); w.f([(136, 216), (674, 216), (674, 774), (136, 774)], (130, 184, 184), False); [w.s([(x, 800), (x + v * 50, 1200)], 26, MOEBEL, False, False) for x, v in ((180, -1), (630, 1))]; mozart(w, form(400, 500, .84), "offen", "froh", koerper=False); mitte_(L, leopold, 870, 470, .9, "eng", "lach", -14, -1)
    for i in range(3): q = P_(L, .9, (400, 300), lambda t, i=i: (0, 0, 1, 0, weich((t - .4 - .5 * i) / .2))); q.s([(160, 300 + i * 60), (400, 262 + i * 56), (650, 296 + i * 60)] if i < 1 else [(150 + (i - 1) * 420, 360), (170 + (i - 1) * 420, 560), (150 + (i - 1) * 440, 750)], 74, MESS, True, False)
    h = P_(L, 1.25, (600, 420), lambda t: (-70 + 90 * math.sin(t * 4), 40 * math.sin(t * 2), 1, .1 * math.sin(t * 4), 1)); arm(h, [(1010, 1120), (900, 880), (752, 610)], 104, LROCK); h.s([(780, 640), (600, 400)], 30, MOEBEL, False, False); h.f([(618, 440), (560, 400), (500, 260), (590, 300), (650, 384)], MESS); h.f(kreis(740, 590, 62, 56), HL["h"]); [finger(h, [(764, 556 + i * 28), (700, 560 + i * 30)], 30, HL["h"]) for i in range(3)]; return L
def s36():      # vergoldeter Sohn
    L = purpur(36, 1.1, y=480, k=.9); strahlen(L, 540, 500, STR_P, .2); e = P_(L, 1.0, (540, 540), wipp(.012, 2)); kasten(e, 170, 100, 910, 1010, MESS2); kasten(e, 190, 120, 890, 990, MESS); kasten(e, 236, 166, 844, 944, (120, 60, 92)); [e.f([(540, 500), (540 + 300 * math.cos(a), 500 + 300 * math.sin(a)), (540 + 300 * math.cos(a + .16), 500 + 300 * math.sin(a + .16))], SONNE_, False) for a in np.arange(0, 6.28, .3927)]; mozart(e, form(540, 600, .98), "zu", "froh", koerper=False); k = form(540, 432, 1.0); e.f(k([(-124, 0), (-150, -140), (-70, -74), (0, -170), (70, -74), (150, -140), (124, 0)]), MESS, False); [e.f(k(kreis(x, y, 17)), MROT) for x, y in ((-150, -144), (0, -174), (150, -144))]; [stern(P_(L, 1.3, (x, y), lambda t, i=i: (0, 0, .6 + .5 * abs(math.sin(t * 4 + i)), 0, 1)), x, y, r) for i, (x, y, r) in enumerate(((200, 180, 70), (880, 300, 80), (240, 840, 60), (850, 900, 70)))]; return L
def s37():      # trotzdem stark
    L = apri(37, 1.1, y=480, k=.8); strahlen(L, 540, 520, STR_A, .16); mitte_(L, mozart, 540, 600, 1.14, "offen", "lach"); [(lambda n: note_(n, 540 + 400 * math.sin(a), 520 - 380 * math.cos(a), 1.0, PURPUR, 1 + i % 3))(P_(L, 1.2, (540, 520), lambda t, i=i: (0, 0, .7 + .3 * weich(t / .4), .25 * t, 1))) for i, a in enumerate(np.linspace(-1.5, 1.5, 7))]; return L
def s38():      # Strafe: keine
    L = lagune(38, .95, y=480); e = P_(L, 1.0, (540, 540)); f = form(540, 540, 1.0); e.f(f([(-320, -330), (320, -330), (320, 350), (-320, 350)]), PAPIER, False); [e.f(f([(-360, y - 44), (360, y - 44), (360, y + 44), (-360, y + 44)]), mal(PAPIER, .84), False) for y in (-350, 370)]; [e.f(f(kreis(v * 360, y, 30, 48)), MROT) for v in (-1, 1) for y in (-350, 370)]; ft(e, f, 0, -190, "Strafe", 170, TINTE); e.s(f([(-230, -80), (230, -80)]), 7, TINTE, False, False); k = P_(L, 1.15, (540, 660), stempel(1.2)); g = form(540, 670, 1, dreh=-.09); k.s(g([(-250, -110), (250, -110), (250, 110), (-250, 110), (-250, -110)]), 20, (60, 140, 84), False, False); ft(k, g, 0, -6, "keine!", 190, (60, 140, 84)); return L
def s39():      # Einladung
    L = purpur(39, 1.15, y=460, k=.9); e = E(.4); [e.f([(540 + v * 560, -60), (540 + v * 300, -60), (540 + v * 360, 420), (540 + v * 560, 700)], MROT) for v in (-1, 1)]; [e.s([(540 + v * 366, 410), (540 + v * 560, 500)], 26, MESS) for v in (-1, 1)]; L.append(e); mitte_(L, papst, 660, 500, 1.1, "offen", "froh", -14); k = P_(L, 1.3, (240, 1000), lambda t: (70 * weich(t / 1.4), -12 * abs(math.sin(t * 7)) * (t < 1.4), 1, 0, 1)); mozklein(k, 210, 1100, 1.0, arme="offen", mund="froh"); return L
def s40():      # Orden
    L = apri(40, 1.1, y=560, k=.9); strahlen(L, 540, 560, STR_A, .12); mitte_(L, mozart, 540, 340, 1.14, "gross", "lach", 0, orden=True); g = P_(L, 1.3, (640, 860), lambda t: (0, 0, .7 + .5 * abs(math.sin(t * 3)), .3 * t, .9)); stern(g, 640, 860, 60, (255, 250, 220)); return L
def s41():      # unter dem Brief
    L = creme(41, 1.0); e = P_(L, 1.0, (540, 560), lambda t: (0, 120 - 200 * weich(t / 1.8), 1.0, 0, 1)); f = form(540, 560, 1.14); brief(e, f, n=6, h=480); e.f(f([(-318, 230), (318, 230), (318, 478), (-318, 478)]), PAPIER, False); ft(e, f, -190, 290, "P. S.", 100, MROT, fo=FK); q = f([(-90, 300)])[0]; boegen(e, q[0], q[1], 400, 60, 3, MROT, 4, 9); z = P_(L, 1.2, (900, 800), lambda t: (24 * math.sin(t * 5), 0, 1, 0, weich((t - 1.5) / .2))); z.f([(900, 710), (900, 760), (1010, 760), (1010, 820), (900, 820), (900, 870), (800, 790)], LAGUNE, False); return L
def s42():      # er schreibt selbst
    L = []; raum(L, (160, 110, 104), 940, 1.0, x=540, y=480, k=.6, fenster=False); mitte_(L, leopold, 800, 470, .94, "offen", "froh", -14, -1); mitte_(L, mozart, 360, 590, 1.04, "offen", "lach", 10); t = E(1.2); pult(t, 920, MOEBEL); L.append(t); b = P_(L, 1.25); b.f([(300, 890), (760, 890), (820, 1060), (240, 1060)], PAPIER, False); boegen(b, 330, 920, 340, 24, 3, w=5); boegen(b, 320, 1004, 300, 26, 2, MROT, 3, 6); h = P_(L, 1.3, (640, 980), lambda t: (40 * math.sin(t * 7), 5 * math.sin(t * 15), 1, 0, 1)); feder_(h, 540, 990, HM, MROT); return L
def s43():      # Petrusstatue
    L = lagune(43, 1.1, y=420, k=.7); e = P_(L, 1.0); petrus(e, 460, 1180, 1.0); z = P_(L, 1.2, (800, 800), lambda t: (18 * math.sin(t * 6), 0, 1, 0, weich((t - 1.0) / .2))); z.f([(790, 850), (870, 796), (870, 830), (980, 830), (980, 870), (870, 870), (870, 904)], MROT, False); return L
def s44():      # Pilgerschlange
    L = creme(44, 1.0); boden(L, 1000, (190, 128, 96)); e = P_(L, .9); petrus(e, 200, 1120, .82); g = P_(L, 1.1, (700, 1000), lambda t: (-20 * t, -5 * abs(math.sin(t * 6)), 1, 0, 1)); [klein(g, x, 1090, s, c, h, flip=True) for x, s, c, h in ((590, .76, (122, 92, 70), (70, 50, 44)), (730, .84, (92, 110, 84), (190, 184, 180)), (870, .78, (116, 70, 110), (140, 92, 58)), (1010, .86, (80, 96, 130), (54, 42, 48)))]; return L
def fuss(L, h=1.0, x0=0):
    """Nah am Sockel: der bronzene Fuß ragt von links ins Bild"""
    e = P_(L, .9); M = (206, 196, 190); kasten(e, -80, 560, 430, 2000, M); kasten(e, 300, 560, 430, 2000, mal(M, .74)); kasten(e, -80, 530, 460, 580, mal(M, 1.12)); p = e.f([(-80, 60), (150, 90), (230, 250), (250, 400), (-80, 430)], BRONZE); [e.s([(x, 100), (x + 30, 250), (x + 20, 420)], 18, mal(BRONZE, .55)) for x in (0, 90, 170)]; e.f([(60, 400), (240, 390), (400, 430), (540, 470), (570, 510), (530, 534), (60, 534)], mal(BRONZE, 1.35)); [e.s([(500 - i * 4, 474 + i * 18), (560 - i * 2, 494 + i * 13)], 7, mal(BRONZE, .6)) for i in range(3)]
def s45():      # zu klein
    L = lagune(45, 1.05); fuss(L); boden(L, 1120, (70, 96, 112), .8); m = P_(L, 1.1, (760, 1100), lambda t: (0, -46 * abs(math.sin(t * 6)), 1, 0, 1)); mozklein(m, 720, 1110, .86, arme="hoch", mund="auf", flip=True); return L
def s46():      # hochgehoben
    L = apri(46, 1.05); fuss(L); boden(L, 1120, (176, 108, 88), .8); m = P_(L, 1.1, (760, 900), lambda t: (-30 * weich(t / .7), 170 * (1 - weich(t / .7)), 1, .02 * math.sin(t * 5), 1)); mozklein(m, 720, 800, .84, flip=True, arme="offen", mund="froh"); l = P_(L, 1.15, (800, 1000)); klein(l, 800, 1130, .92, LROCK, LHAAR, flip=True, arme="hoch", C=HL); return L
def s47():      # er schreibt über sich
    L = apri(47, 1.0, y=480); e = P_(L, 1.0, (540, 560)); f = form(500, 560, 1.1, dreh=-.03); blatt(e, f, 330, 420); ft(e, f, -20, -290, "Ich bin ...", 130, MROT, fo=FK); [(lambda z: boegen(z, 220, 440 + i * 84, 520, 60, 1, seed=i + 5, w=10))(P_(L, 1.0, weg=lambda t, i=i: (0, 0, 1, 0, weich((t - .4 * i) / .2)))) for i in range(4)]; h = P_(L, 1.2, (560, 700), lambda t: (130 * math.sin(t * 7), 60 * t, 1, 0, 1)); feder_(h, 480, 500, HM, MROT); return L
def s48():      # Narr
    L = purpur(48, 1.2, y=400, k=.9); strahlen(L, 540, 460, STR_P, .2); w = lambda t: (0, -12 * abs(math.sin(t * 5)), 1, .05 * math.sin(t * 5), 1); e = P_(L, 1.0, (540, 900), w); f = form(540, 520, 1.16); mozart(e, f, "gross", "froh", 0, zunge=True); narrenkappe(e, flach(f)); return L
def s49():      # Genie
    L = lagune(49, 1.05, y=480); strahlen(L, 540, 500, STR_L, .12); mitte_(L, mozart, 540, 560, 1.2, "offen", "ernst", 0); k = P_(L, 1.15, (540, 400), lambda t: (0, -260 * (1 - weich((t - .5) / .4)), 1, 0, 1)); lorbeer(k, form(540, 592, 1.2)); s = P_(L, 1.3, (540, 1000), FH(1.7)); schild(s, form(540, 1020, 1), "Genie", 200, 74, 120); return L
def s50():      # albern: Löffel auf der Nase, schielend
    L = apri(50, 1.1, y=480); strahlen(L, 540, 500, STR_A, .2); e = P_(L, 1.0, (540, 900), lambda t: (14 * math.sin(t * 3), 0, 1, .05 * math.sin(t * 3), 1)); f = form(540, 600, 1.2); mozart(e, f, "gross", "lach", 0)
    for v in (-1, 1): a = v * 50 * 1.15; f = flach(form(540, 600, 1.2)); e.f(f(kreis(a, -14, 33, 27)), (246, 240, 228)); e.f(f(kreis(a - v * 17, -4, 13)), SCHWARZ); e.f(f(kreis(a - v * 17 - 4, -9, 4)), FELLW)
    b = P_(L, 1.15, (540, 660), lambda t: (14 * math.sin(t * 3), 0, 1, .16 * math.sin(t * 3 + .6), 1)); feder(b, form(540, 684 - 270, .9, dreh=.06), (255, 236, 190)); return L
def s51():      # weiterschicken
    L = lagune(51, 1.0, y=520); e = P_(L, 1.0, (540, 560), wipp(.012, 2)); f = form(540, 540, 1.08); handy(e, f); q = P_(L, 1.05, (620, 420), auf_(.1)); sprech(q, 400, 250, 760, 420, 750, 480, (150, 220, 206)); note_(q, 500, 366, .8, PURPUR2, 3); note_(q, 660, 366, .8, PURPUR2, 2); w = P_(L, 1.05, (420, 640), auf_(.7)); sprech(w, 320, 540, 640, 680, 330, 740, (255, 226, 180)); w.text((480, 606), "Das bist du!", FB(56), TINTE); p = P_(L, 1.2, (690, 850), lambda t: (160 * weich((t - 1.1) / .6), -260 * weich((t - 1.1) / .6), 1, 0, 1)); p.f([(620, 860), (800, 770), (740, 940), (700, 880)], MROT, False); p.f([(700, 880), (800, 770), (716, 930)], mal(MROT, .6), False); return L
def s52():      # singt mit Kopfhörern
    L = purpur(52, 1.15, y=480, k=.9); strahlen(L, 540, 520, STR_P, .15); mitte_(L, heutig, 540, 560, 1.16, "zu", "lach", weg=lambda t: (10 * math.sin(t * 4), -10 * abs(math.sin(t * 4)), 1, .05 * math.sin(t * 4), 1)); noten_flug(L, 4, SONNE_, 11, -10, -60, x=(70, 240), y=(200, 900)); noten_flug(L, 4, SONNE_, 12, 10, -60, x=(800, 930), y=(200, 900)); return L
def s53():      # der kleine Mozart darin
    L = apri(53, 1.1, y=560, k=.9); strahlen(L, 540, 620, STR_A, .1); mitte_(L, heutig, 540, 560, 1.0, "offen", "lach", 0, weg=lambda t: (0, 0, 1, .015 * math.sin(t * 3), 1)); schein_(L, 540, 900, 300, .7, 1.05); k = P_(L, 1.1, (540, 900), lambda t: (0, 0, .2 + .8 * weich((t - .7) / .5), .03 * math.sin(t * 5), weich((t - .7) / .2))); k.f([(540, 1090), (400, 980), (350, 860), (390, 760), (480, 750), (540, 810), (600, 750), (690, 760), (730, 860), (680, 980)], SONNE_); mozklein(k, 540, 1060, .5, arme="hoch", mund="auf"); noten_flug(L, 3, PURPUR, 14, 0, -40, x=(90, 200), y=(420, 900), s=.8); noten_flug(L, 3, PURPUR, 15, 0, -40, x=(860, 950), y=(420, 900), s=.8); return L


_P = ["Mit vierzehn", "dem Papst ein", "So wird die", "Schauen wir", "Im April", "Wolfgang Amadeus", "und kommen in", "In der Sixtinischen", "ein ganz besonderes", "das Miserere", "Man bekommt es", "und nur in", "Die Noten hütet", "Mozarts Vater schreibt", "Den Musikern ist", "auch nur eine", "Die Strafe wäre", "und das ist damals", "Der junge Mozart", "und hört gut", "Das Stück dauert", "und es singen", "Danach geht er", "und schreibt es", "Der Vater ist", "Aber wir haben", "Wolfgang hat es", "So weit steht", "und das ist auch", "Einiges daran", "Ganz so geheim", "In London war", "und dort hatte", "Vielleicht kannte", "sein Vater hat gern", "wenn es um", "Beeindruckend bleibt", "Und die Strafe", "Der Papst lud", "und verlieh ihm", "Am schönsten", "Da durfte", "Er erzählt", "wie es alle", "Weil er dafür", "musste man ihn", "Und über sich", "Ich bin ein Narr", "Er war also", "und ein alberner", "Schick das", "der jedes Lied", "Vielleicht steckt"]
_T = {1: "gold", 7: "gold", 8: "staub", 10: "gold", 14: "staub", 18: "glut", 19: "staub", 20: "gold", 24: "staub", 25: "gold", 29: "staub", 31: "gold", 36: "gold", 40: "gold", 48: "gold", 52: "gold", 53: "gold"}
_S = {3: "blende", 4: "tinte", 5: "hart", 8: "blende", 11: "tinte", 15: "schlag", 17: "tinte", 18: "schlag", 19: "blende", 23: "tinte", 25: "schlag", 28: "tinte", 30: "schlag", 32: "blende", 36: "schlag", 39: "blende", 40: "schlag", 41: "tinte", 43: "blende", 46: "schlag", 48: "schlag", 51: "tinte"}
PLAN = [(f"s{i + 1:02d}", None if i == 0 else p, _T.get(i + 1, ""), _S.get(i + 1, "" if i == 0 else "hart")) for i, p in enumerate(_P)]
ZITATE = [("Den Musikern", "mitzunehmen", "Leopold Mozart, sinngemäß", "nach dem Brief aus Rom, 14. April 1770"), ("Aber wir haben", "aufgeschrieben", "Leopold Mozart an seine Frau", "Rom, 14. April 1770"), ("Ich bin ein Narr", "bekannt", "Wolfgang Amadeus Mozart, 14", "Nachschrift im selben Brief")]
TITEL = ("s03", [("MOZART", 160, "GARABD.TTF", 120, 12, True), ("UND DIE GEHEIME MUSIK", 276, "GARABD.TTF", 62, 4, False)]); SCHLUSS = [("Einmal gehört,", 130, "GARAIT.TTF", 80, 0, False), ("schon aufgeschrieben.", 218, "GARAIT.TTF", 80, 0, False)]
ZEITEN = {}; STOESSE = []; ERSETZEN = {"siebzehnhundertsiebzig": "1770"}; STICH = (1.02, 1.0, 1.0)
