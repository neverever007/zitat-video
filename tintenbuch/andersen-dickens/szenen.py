"""Der schlimmste Gast der Welt: Buttergelb, Minzgrün und Himbeer. Eigene Figuren: Hans Christian Andersen, Charles Dickens, Catherine, Kate, ein Sohn, Tischdame, heutige Flurgäste; Landhaus Gad's Hill, Gästezimmer, Rasen, Kutsche, Friseur. Schriftstücke sind nachempfunden."""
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
def feder_(e, x, y, C=HE, aermel=KUTTE): e.s([(x, y), (x + 60, y - 100), (x + 140, y - 230)], 15, TINTE, True); e.f([(x + 70, y - 120), (x + 90, y - 230), (x + 190, y - 330), (x + 176, y - 210), (x + 110, y - 120)], FELLW); arm(e, [(x + 420, y + 460), (x + 260, y + 250), (x + 100, y + 60)], 112, aermel); e.f(kreis(x + 80, y + 20, 62, 58), SCHWARZ); [finger(e, [(x + 90 + i * 6, y + 20 + i * 24), (x + 20 + i * 14, y - 30 + i * 28)], 32, C["h"]) for i in range(3)]; e.f(kreis(x + 86, y + 24, 52, 48), C["h"])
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
MESS, MESS2, WEIN_ = (232, 182, 84), (138, 92, 44), (150, 40, 66)
BUTTER, MINZE, HIMB, HIMB2 = (248, 214, 124), (136, 206, 176), (214, 60, 100), (120, 28, 62)
AROCK, DROCK, AHAAR, DHAAR = (168, 92, 54), (66, 62, 116), (74, 50, 42), (108, 68, 46)
RASEN, RASEN2, MOEBEL = (104, 168, 92), (48, 92, 62), (142, 84, 58)
HA = dict(h=(244, 204, 176), s=(190, 130, 112), t=(74, 42, 52), l=(184, 84, 86), b=(64, 44, 40))      # Andersen
HD = dict(h=(234, 184, 150), s=(172, 110, 92), t=(60, 34, 44), l=(176, 78, 76), b=(82, 50, 38))      # Dickens
HF = dict(h=(248, 212, 188), s=(204, 142, 128), t=(98, 56, 66), l=(198, 74, 88), b=(112, 72, 52))      # Familie
butter = lambda s=3, h=1.0, **a: neu((250, 212, 122), (176, 112, 72), s, h, **a)
minze = lambda s=5, h=1.0, **a: neu((128, 204, 176), (40, 94, 96), s, h, **a)
himb = lambda s=7, h=1.0, **a: neu((222, 84, 118), (98, 26, 62), s, h, **a)
lavend = lambda s=9, h=1.0, **a: neu((158, 146, 206), (66, 56, 110), s, h, **a)
nachtb = lambda s=11, h=1.0, **a: neu((58, 74, 134), (26, 28, 62), s, h, **a)
garten = lambda s=13, h=1.0, **a: neu((142, 204, 216), (250, 226, 170), s, h, **a)


# ── Menschen dieser Folge ──
def andersen(e, f, augen="offen", mund="froh", blickx=0, seite=1, koerper=True, hut_=False, farbe=AROCK, hemd=False):
    """Hans Christian Andersen: schmal, sehr große Nase, Locken an den Seiten, hoher Kragen mit schwarzer Halsbinde"""
    s = f.s; D = mal(AHAAR, .55)
    for v in (-1, 1): [e.f(f(kreis(v * x, y, r)), AHAAR if v != seite else D) for x, y, r in ((112, -120, 46), (128, -62, 46), (130, 0, 42), (122, 54, 36))]
    if koerper:
        gewand(e, f, FELLW if hemd else farbe, seite, FELLW if hemd else farbe); e.f(f([(-54, 110), (54, 110), (60, 260), (-60, 260)]), HA["s"], False)
        if not hemd:
            e.f(f([(-70, 262), (70, 262), (44, 560), (0, 640), (-44, 560)]), FELLW, False)
            for v in (-1, 1): e.f(f([(v * 60, 210), (v * 150, 226), (v * 230, 320), (v * 160, 430), (v * 190, 460), (v * 36, 720), (v * 22, 560)]), mal(farbe, 1.3 if v != seite else .7), False)
    kopf(e, f, HA, seite, augen, mund, blickx, .84)
    if koerper and not hemd:
        for v in (-1, 1): e.f(f([(v * 4, 226), (v * 86, 150), (v * 98, 168), (v * 92, 262), (v * 6, 280)]), FELLW if v != seite else mal(FELLW, .74), False)
        e.f(f([(-88, 226), (0, 246), (88, 226), (86, 276), (0, 296), (-86, 276)]), (40, 34, 46)); [e.f(f([(0, 262), (v * 84, 236), (v * 92, 318)]), (54, 46, 60) if v != seite else (30, 26, 36), False) for v in (-1, 1)]
    q = e.f(f([(-13, -40), (13, -40), (24, 10), (48, 58), (38, 84), (12, 92), (-12, 92), (-38, 82), (-44, 58), (-22, 10)]), HA["h"]); e.in_(q, f([(seite * 6, -60), (seite * 16, 20), (seite * 10, 120), (seite * 90, 120), (seite * 90, -60)]), HA["s"]); e.s(f([(-44, 62), (-34, 86), (0, 92), (34, 88), (46, 62)]), 7 * s, HA["t"]); [e.f(f(kreis(v * 17, 82, 8, 5)), HA["t"]) for v in (-1, 1)]
    p = e.f(f([(-104, -40), (-128, -110), (-96, -188), (-30, -214), (50, -208), (112, -168), (126, -100), (104, -40), (92, -110), (50, -148), (10, -134), (-40, -152), (-88, -110)]), AHAAR); e.in_(p, f([(seite * 40, -300), (seite * 40, 0), (seite * 200, 0), (seite * 200, -300)]), D, False)
    for v in (-1, 1): [e.s(f([(v * (x - 26), y + 10), (v * x, y - 18), (v * (x + 24), y + 8)]), 7 * s, mal(AHAAR, 1.7 if v != seite else 1.0)) for x, y in ((106, -128), (124, -66), (128, -4), (122, 50))]
    [e.s(f([(x - 34, -150 - 6 * (x % 3)), (x, -186), (x + 34, -164)]), 7 * s, mal(AHAAR, 1.6 if x < 30 else 1.0)) for x in (-70, -20, 30, 70)]
    if hut_: zyl(e, f)
def zyl(e, f, c=(62, 50, 70), h=230): p = e.f(f([(-112, -112), (-126, -112 - h), (126, -112 - h), (112, -112)]), c, False); e.in_(p, f([(40, -500), (40, 0), (200, 0), (200, -500)]), mal(c, .55), False); e.f(f([(-113, -160), (113, -160), (112, -114), (-112, -114)]), HIMB, False); e.f(f([(-186, -130), (0, -106), (186, -130), (150, -92), (0, -74), (-150, -92)]), c)
def dickens(e, f, augen="offen", mund="ernst", blickx=0, seite=1, koerper=True):
    """Charles Dickens mit 45: gewelltes Haar, Kinnbart, bunte Weste"""
    s = f.s; D = mal(DHAAR, .55); c = lambda v: DHAAR if v != seite else D
    for v in (-1, 1): e.f(f([(v * 90, -150), (v * 150, -110), (v * 172, -40), (v * 158, 24), (v * 168, 66), (v * 126, 74), (v * 104, 10)]), c(v))
    if koerper:
        gewand(e, f, DROCK, seite, FELLW); e.f(f([(-56, 110), (56, 110), (70, 250), (-70, 250)]), HD["s"], False); w = e.f(f([(-104, 250), (104, 250), (92, 1000), (-92, 1000)]), HIMB, False); e.in_(w, f([(26, 200), (20, 1100), (200, 1100), (200, 200)]), mal(HIMB, .66), False); [e.f(f(kreis(x, y, 9)), BUTTER) for y in range(420, 1000, 74) for x in (-58, 58)]; [e.f(f(kreis(0, y, 12)), MESS) for y in range(400, 1000, 90)]
        e.f(f([(-86, 196), (0, 262), (86, 196), (100, 250), (0, 350), (-100, 250)]), FELLW); [e.f(f([(0, 296), (v * 96, 250), (v * 104, 352)]), (52, 122, 118) if v != seite else (28, 74, 78), False) for v in (-1, 1)]; e.f(f(kreis(0, 298, 20)), (40, 98, 98))
        for v in (-1, 1): e.f(f([(v * 110, 222), (v * 216, 280), (v * 180, 420), (v * 210, 450), (v * 90, 760), (v * 78, 560), (v * 120, 380)]), mal(DROCK, 1.35 if v != seite else .7), False)
        e.s(f([(-90, 560), (-30, 610), (0, 584)]), 8 * s, MESS, True, False)
    kopf(e, f, HD, seite, augen, mund, blickx, 1.0)
    p = e.f(f([(-60, 150), (-26, 162), (0, 158), (26, 162), (60, 150), (66, 200), (40, 262), (0, 290), (-40, 262), (-66, 200)]), DHAAR); e.in_(p, f([(seite * 14, 100), (seite * 14, 320), (seite * 120, 320), (seite * 120, 100)]), D, False); e.rillen(p, 1.5, 16 * s, 5 * s, D, 0, .8, 4)
    for v in (-1, 1): e.f(f([(0, 80), (v * 40, 78), (v * 76, 98), (v * 84, 160), (v * 62, 158), (v * 56, 116), (v * 24, 104), (0, 102)]), c(v))
    p = e.f(f([(-118, 6), (-140, -70), (-132, -166), (-70, -220), (30, -232), (110, -190), (144, -100), (118, 6), (106, -74), (76, -132), (-10, -150), (-64, -126), (-98, -84)]), DHAAR); e.in_(p, f([(seite * 44, -300), (seite * 44, 40), (seite * 200, 40), (seite * 200, -300)]), D, False)
    [e.s(f([(-60 + i * 4, -138 - i * 13), (10 + i * 14, -176 - i * 8), (76 + i * 10, -136 - i * 8), (116 + i * 5, -70 - i * 8)]), 6 * s, mal(DHAAR, 1.6 if i < 2 else 1.1)) for i in range(4)]; [e.s(f([(-66 - i * 14, -140 - i * 6), (-108 - i * 8, -90), (-122 - i * 6, -20)]), 6 * s, mal(DHAAR, 1.6)) for i in range(3)]
def dame(e, f, haar, kleid, augen="offen", mund="ernst", blickx=0, br=1.0, haube=False, seite=1, koerper=True, C=HF):
    """Viktorianische Frisur: Mittelscheitel, Haar über den Ohren, Knoten; Kleid mit Spitzenkragen"""
    s = f.s; D = mal(haar, .6); e.f(f(kreis(0, -214, 70, 50)), haar)
    if koerper: hals(e, f, C); gewand(e, f, kleid, seite, FELLW); [e.f(f(kreis(x, 246 + 84 * math.cos(x / 88), 21)), FELLW if x < 30 else mal(FELLW, .74)) for x in range(-130, 140, 32)]; e.f(f(kreis(0, 322, 22, 26)), MESS); e.f(f(kreis(0, 322, 12, 15)), HIMB2)
    kopf(e, f, C, seite, augen, mund, blickx, br)
    for v in (-1, 1):
        q = e.f(f([(0, -206), (v * 70, -200), (v * 140 * br, -130), (v * 160 * br, -20), (v * 146 * br, 70), (v * 112 * br, 84), (v * 104 * br, 0), (v * 76, -90), (0, -150)]), haar if v != seite else D); [e.s(f([(v * 10, -196 + i * 14), (v * (76 + i * 8) * br, -140 + i * 12), (v * (122 + i * 9) * br, -30), (v * (118 + i * 9) * br, 60)]), 5 * s, mal(haar, 1.45) if v != seite else haar) for i in range(3)]
    if haube: e.f(f([(-150, -80), (-140, -190), (-60, -262), (60, -262), (140, -190), (150, -80), (96, -168), (0, -194), (-96, -168)]), FELLW); [e.f(f(kreis(146 * math.sin(a) * 1.02, -76 - 122 * math.cos(a), 20)), FELLW if a < .5 else mal(FELLW, .76)) for a in np.linspace(-1.6, 1.6, 15)]
KA, CA = (186, 88, 52), (96, 62, 50)
kate = lambda e, f, *a, **k: dame(e, f, KA, (78, 150, 134), *a, **k)
cath = lambda e, f, *a, **k: dame(e, f, CA, (126, 96, 158), *a, **dict(dict(br=1.12, haube=True), **k))
def sohn(e, f, augen="offen", mund="ernst", blickx=0, koerper=True): mann(e, f, 1, augen, mund, blickx, (58, 104, 122), (164, 108, 62), HF, br=.94, koerper=koerper)
def geher(e, x, y, s, farbe, wer="a", flip=False, schritt=1.0, hut_=False, armv=True, trauer=False):
    """Ganze Figur von der Seite, Füße (x, y), Höhe rund 900"""
    f = form(x, y, s, flip); d = mal(farbe, .5); hc = AHAAR if wer == "a" else DHAAR; C = HA if wer == "a" else HD
    for a, c in (([(-10, -420), (60 * schritt, -210), (90 * schritt, -10)], .7), ([(-20, -420), (-20, -210), (-90 * schritt, -14)], 1.0)): e.s(f(a), 78 * s, mal((200, 180, 146), c), True, False); q = f(a[-1:])[0]; e.f(form(q[0], q[1], s, flip)([(-40, -70), (30, -70), (44, -20), (100, 0), (100, 18), (-44, 18)]), mal((60, 42, 44), c + .1))
    p = e.f(f([(-70, -720), (-110, -560), (-90, -420), (-170, -160), (-90, -140), (0, -380), (90, -390), (100, -560), (70, -700), (0, -760)]), farbe); e.in_(p, f([(-10, -800), (10, -560), (20, -100), (200, -100), (200, -800)]), d)
    if armv: e.s(f([(0, -690), (60, -560), (170, -500)]), 58 * s, mal(farbe, 1.25), True, False); e.f(f(kreis(182, -498, 32)), C["h"])
    e.f(f([(-32, -740), (44, -740), (40, -810), (-30, -810)]), FELLW, False); n = 44 if wer == "a" else 18
    e.f(f([(-60, -870), (0, -930), (62, -910), (74, -868), (74 + n, -830), (70 + n * .7, -812), (70, -806), (68, -770), (10, -756), (-50, -786)]), C["h"]); e.f(f(kreis(44, -864, 9)), SCHWARZ); e.s(f([(26, -886), (60, -888)]), 8 * s, hc); e.s(f([(42, -790), (70, -792)]) if not trauer else f([(42, -780), (58, -790), (70, -778)]), 7 * s, C["l"])
    if wer == "a": [e.f(f(kreis(a, b, r)), hc) for a, b, r in ((-56, -810, 32), (-68, -852, 36), (-44, -902, 38), (4, -928, 34), (40, -924, 22))]
    else: e.f(f([(-40, -770), (-86, -810), (-84, -890), (-30, -950), (40, -948), (70, -910), (10, -900), (-20, -860), (-14, -800)]), hc); e.f(f([(30, -776), (74, -776), (80, -730), (50, -700)]), hc); e.s(f([(46, -806), (84, -800)]), 14 * s, hc)
    if hut_: e.f(f([(-64, -920), (70, -930), (76, -1080), (-66, -1070)]), (62, 50, 70), False); e.f(f([(-65, -950), (72, -960), (70, -928), (-64, -918)]), HIMB, False); e.f(f([(-106, -912), (112, -930), (112, -910), (-106, -892)]), (62, 50, 70), False)
def damevonhinten(e, x, y, s, farbe, haar):
    f = form(x, y, s); p = e.f(f([(-46, -640), (-70, -470), (-250, -40), (-240, 10), (240, 10), (250, -40), (70, -470), (46, -640)]), farbe); e.in_(p, f([(20, -700), (60, 40), (300, 40), (300, -700)]), mal(farbe, .6)); [e.s(f([(k * 16, -460), (k * 62, 0)]), 8 * s, mal(farbe, .5)) for k in (-3, -2, -1, 0, 1, 2)]; e.f(f([(-24, -720), (24, -720), (32, -630), (-32, -630)]), HF["s"], False); e.f(f(kreis(0, -770, 62, 70)), haar); e.f(f(kreis(0, -826, 34, 28)), haar)


# ── Dinge dieser Folge ──
def kreuz(e, x, y, r, c=ZINN, w=44): [e.s([(x - r, y - v * r), (x + r, y + v * r)], w, c, False, False) for v in (-1, 1)]
def schimmel(e, f, reiter=True, lauf=1, c=(226, 224, 226)):
    """Weißes Pferd im Galopp nach rechts mit Reiter; Hufe bei 0"""
    s = f.s; d = mal(c, .62)
    for P, k in (([(-150, -230), (-230, -130), (-330, -60)], d), ([(150, -230), (260, -190), (330, -90)], d), ([(-110, -220), (-190, -90), (-140, 0)], c), ([(120, -220), (220, -120), (190, -10)], c)): e.s(f(P), 46 * s, k, True, False); e.f(f(kreis(P[-1][0], P[-1][1], 25, 20)), SCHWARZ)
    e.f(f([(-190, -330), (-280, -340), (-380, -250), (-350, -230), (-260, -270), (-190, -270)]), mal(c, .8)); p = e.f(f([(-200, -350), (-60, -370), (120, -372), (190, -320), (180, -230), (60, -190), (-120, -190), (-210, -240)]), c); e.in_(p, f([(-300, -250), (300, -250), (300, 0), (-300, 0)]), d, False)
    e.f(f([(90, -340), (190, -500), (260, -550), (290, -470), (210, -270)]), c); e.f(f([(226, -560), (300, -570), (396, -470), (384, -424), (330, -430), (260, -470)]), c); e.f(f([(236, -550), (238, -610), (262, -560)]), c, False); e.f(f(kreis(302, -512, 9)), SCHWARZ); e.f(f([(230, -560), (160, -500), (90, -380), (60, -350), (140, -370), (220, -480)]), mal(c, .74)); e.s(f([(370, -450), (240, -400), (110, -430)]), 8 * s, (96, 50, 44))
    if reiter:
        e.f(f([(-80, -390), (90, -390), (70, -300), (-70, -290)]), TRI_R); g = lambda P: f([(x - 10, y - 330) for x, y in P]); e.s(g([(20, -60), (70, 20), (50, 130)]), 50 * s, SCHWARZ, True, False); q = e.f(g([(-40, -260), (-90, -230), (-130, 20), (-180, 90), (60, 40), (70, -120), (60, -230), (30, -260)]), MANTEL); e.in_(q, g([(-200, -20), (100, -60), (100, 200), (-200, 200)]), mal(MANTEL, .66), False); e.s(g([(20, -210), (70, -140), (130, -110)]), 40 * s, mal(MANTEL, .8), True, False); e.f(g(kreis(0, -300, 44, 50)), HN["h"]); e.f(g(kreis(22, -300, 6)), SCHWARZ); zweispitz(e, form(*g([(0, -290)])[0], s * .42))
def flagge(e, f, w=210, h=150): e.f(f([(-w, -h), (w, -h), (w, h), (-w, h)]), (206, 44, 56), False); e.f(f([(-w * .4, -h), (-w * .12, -h), (-w * .12, h), (-w * .4, h)]), FELLW, False); e.f(f([(-w, -h * .19), (w, -h * .19), (w, h * .19), (-w, h * .19)]), FELLW, False)
def plakette(L, x, y, n, s=1.0, t0=0.0):
    p = P_(L, 1.3, (x, y), lambda t: (0, 0, 1 + 1.2 * (1 - weich((t - t0) / .2)), -.08, weich((t - t0) / .1))); p.f(kreis(x + 8, y + 10, 150 * s, n=36), (46, 20, 40)); p.f(kreis(x, y, 148 * s, n=36), FELLW); p.f(kreis(x, y, 130 * s, n=36), HIMB); p.text((x, y - 72 * s), "FEHLER", FB(int(48 * s)), FELLW); p.text((x, y + 26 * s), str(n), FB(int(170 * s)), BUTTER)
def zettel(e, f, zeilen=(), b=250, h=190, g=62, nagel=True):
    e.f(f([(-b + 12, -h + 14), (b + 12, -h + 10), (b + 14, h + 16), (-b + 12, h + 12)]), (60, 34, 46), False); e.f(f([(-b, -h), (b, -h + 6), (b - 4, h), (-b + 4, h - 4)]), PAPIER, False); k = len(zeilen); [ft(e, f, 0, (i - (k - 1) / 2) * g * 1.12 + 8, z, g, fo=FK) for i, z in enumerate(zeilen)]
    if nagel: e.f(f(kreis(4, -h + 30, 17)), (60, 50, 60)); e.f(f(kreis(0, -h + 26, 15)), HIMB); e.f(f(kreis(-4, -h + 21, 5)), FELLW)
def tapete(L, c=(118, 190, 164), s=5, h=1.0, boden_=1010, muster=True, **a):
    """Zimmerwand mit Streifen und Blümchen"""
    L += neu(mal(c, 1.05), mal(c, .5), s, h, **a); b = E(.35)
    for i, x in enumerate(range(-20, 1140, 150)): kasten(b, x, -40, x + 12, boden_, mal(c, .78 * h)); [(b.f(kreis(x + 81, y + (i % 2) * 90, 13), mal(HIMB, .85 * h)), b.s([(x + 81, y + 14 + (i % 2) * 90), (x + 74, y + 48 + (i % 2) * 90)], 7, mal(c, .5 * h))) for y in range(40, boden_ - 120, 180) if muster]
    if boden_: kasten(b, -80, boden_ - 50, 1160, boden_, FELLW); kasten(b, -80, boden_, 1160, 2000, (112, 66, 54)); kasten(b, -80, boden_, 1160, boden_ + 10, (60, 36, 40))
    L.append(b)
def landhaus(e, f):
    """Gad's Hill Place: roter Backstein, weißer Vorbau, Glockentürmchen"""
    k = lambda x0, y0, x1, y1, q: e.f(f([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), q, False); C = (190, 92, 74); k(-380, -330, 380, 330, C); k(220, -330, 380, 330, mal(C, .66)); e.f(f([(-420, -320), (-300, -480), (300, -480), (420, -320)]), (92, 84, 112), False); e.f(f([(200, -480), (300, -480), (420, -320), (240, -320)]), (58, 54, 82), False); k(-46, -580, 46, -480, FELLW); e.f(f([(-60, -576), (0, -660), (60, -576)]), (92, 84, 112), False); k(-20, -556, 20, -500, (60, 54, 80)); [k(v * 330 - 36, -600, v * 330 + 36, -420, mal(C, .8)) for v in (-1, 1)]
    for x in (-270, -90, 90, 270):
        for y in (-240, 0):
            if y == 0 and abs(x) < 100: continue
            k(x - 62, y - 12, x + 62, y + 150, FELLW); k(x - 50, y, x + 50, y + 138, (70, 82, 116)); k(x - 4, y, x + 4, y + 138, FELLW); k(x - 50, y + 64, x + 50, y + 72, FELLW)
    k(-120, 30, 120, 330, FELLW); e.f(f([(-150, 34), (0, -50), (150, 34)]), FELLW, False); k(-70, 80, 70, 330, (50, 110, 100)); e.f(f(kreis(48, 210, 9)), MESS)
def schrankkoffer(e, f, t=None, c=(150, 92, 58)):
    e.f(f([(-200, -130), (200, -130), (200, 150), (-200, 150)]), c, False); e.f(f([(90, -130), (200, -130), (200, 150), (110, 150)]), mal(c, .6), False); [e.f(f([(x, -130), (x + 34, -130), (x + 34, 150), (x, 150)]), mal(c, .5), False) for x in (-150, 116)]; e.f(f([(-200, -48), (200, -48), (200, -36), (-200, -36)]), mal(c, .4), False); e.s(f([(-54, -130), (-46, -176), (46, -176), (54, -130)]), 20 * f.s, mal(c, .5), True, False); e.f(f([(-26, -62), (26, -62), (26, -10), (-26, -10)]), MESS, False)
    if t: schild(e, form(*f([(0, 60)])[0], f.s, False, -.05), t, 170, 52, 72)
def sessel(e, f, c=HIMB):
    p = e.f(f([(-250, 330), (-270, -60), (-220, -300), (0, -370), (220, -300), (270, -60), (250, 330)]), c); e.in_(p, f([(90, -400), (110, 400), (400, 400), (400, -400)]), mal(c, .62)); [e.f(f(kreis(x, y, 11)), mal(c, .45)) for x, y in ((-110, -210), (0, -240), (110, -210), (-60, -120), (60, -120))]
def lehnen(e, f, c=HIMB):
    e.f(f([(-190, 200), (190, 200), (190, 360), (-190, 360)]), mal(c, .8), False)
    for v in (-1, 1): e.f(f([(v * 190, 70), (v * 250, 40), (v * 310, 80), (v * 310, 360), (v * 190, 360)]), mal(c, 1.08 if v < 0 else .66)); e.f(f(kreis(v * 250, 92, 56)), mal(c, 1.2 if v < 0 else .8)); e.s(f(kreis(v * 250, 92, 32) + [(v * 250 + 32, 92)]), 8 * f.s, mal(c, .45), True, False)
def netz(e, x, y, r, vx=1, vy=1, c=(226, 226, 236)):
    """Spinnennetz in einer Ecke"""
    A = np.linspace(0, math.pi / 2, 5); [e.s([(x, y), (x + vx * r * math.cos(a), y + vy * r * math.sin(a))], 5, c, False, False) for a in A]
    for q in (.3, .52, .74, .94): e.s([p for a, b in zip(A, np.r_[A[1:], A[-1]]) for p in ([(x + vx * r * q * math.cos(a), y + vy * r * q * math.sin(a))] + ([(x + vx * r * q * .88 * math.cos((a + b) / 2), y + vy * r * q * .88 * math.sin((a + b) / 2))] if b > a else []))], 4, c, True, False)
def uhr(e, f, h=5, m=0):
    """Wanduhr"""
    e.f(f(kreis(0, 0, 150, n=36)), MOEBEL); e.f(f(kreis(0, 0, 126, n=36)), FELLW); [e.s(f([(100 * math.sin(a), -100 * math.cos(a)), (116 * math.sin(a), -116 * math.cos(a))]), 9 * f.s, TINTE, False, False) for a in np.arange(12) * math.pi / 6]
    for a, l, w in ((h * math.pi / 6 + m * math.pi / 360, 62, 15), (m * math.pi / 30, 94, 10)): e.s(f([(0, 0), (l * math.sin(a), -l * math.cos(a))]), w * f.s, TINTE, False, False)
    e.f(f(kreis(0, 0, 11)), HIMB)
def kutsche(L, x, y, s=1.0, gast=None, v=0, tiefe=1.0):
    """Reisekutsche, Räder bei y"""
    e = P_(L, tiefe, (x, y), lambda t: (v * t, 5 * math.sin(t * 9), 1, .008 * math.sin(t * 7), 1)); f = form(x, y, s); C = (52, 110, 102); p = e.f(f([(-300, -480), (270, -480), (300, -250), (240, -110), (-240, -110), (-310, -250)]), C); e.in_(p, f([(-400, -250), (400, -250), (400, 0), (-400, 0)]), mal(C, .66), False); e.f(f([(-330, -500), (300, -500), (300, -466), (-330, -466)]), mal(C, .5), False); e.f(f([(-130, -440), (130, -440), (130, -230), (-130, -230)]), (250, 220, 140), False)
    if gast: gast(e, form(*f([(0, -318)])[0], s * .6)); p = f([(-130, -230), (130, -230), (130, -110), (-130, -110)]); e.f(p, C, False)
    e.s(f([(-130, -440), (130, -440), (130, -230), (-130, -230), (-130, -440)]), 16 * s, MESS, False, False); e.f(f([(-130, -222), (130, -222), (130, -80), (-130, -80)]), mal(C, .8), False); e.f(f([(300, -330), (400, -330), (420, -200), (300, -180)]), mal(C, .5), False)
    schrankkoffer(e, form(*f([(-90, -590)])[0], s * .55))
    for a in (-220, 230): w = P_(L, tiefe + .01, tuple(f([(a, -70)])[0]), lambda t: (v * t, 0, 1, v / 90 * t, 1)); g = form(*f([(a, -70)])[0], s); w.s(g(kreis(0, 0, 104, n=30) + [(104, 0)]), 24 * s, (92, 52, 44), True, False); [w.s(g([(0, 0), (100 * math.cos(q), 100 * math.sin(q))]), 13 * s, (128, 78, 54), False, False) for q in np.arange(8) * math.pi / 4]; w.f(g(kreis(0, 0, 24)), MESS)
def traenen(L, x, y, s=1.0, n=2, dx=42, c=(176, 224, 246), v=230):
    """Tränen laufen aus beiden Augen"""
    for i in range(n):
        for q in (-1, 1): e = P_(L, 1.1, (x, y), lambda t, i=i, q=q: (q * 14 * ((t * .9 + i / n) % 1), v * s * ((t * .9 + i / n) % 1), 1, 0, min(1, 4 * (1 - (t * .9 + i / n) % 1)))); X = x + q * dx * s; e.f([(X, y - 22 * s), (X - 15 * s, y + 12 * s), (X, y + 28 * s), (X + 15 * s, y + 12 * s)], c)
def bett(e, y=760):
    kasten(e, 170, y - 230, 910, y + 170, MOEBEL); e.f([(170, y - 230), (330, y - 300), (540, y - 330), (750, y - 300), (910, y - 230)], MOEBEL); e.rillen(np.array([(170, y - 230), (910, y - 230), (910, y), (170, y)]), 0, 40, 8, mal(MOEBEL, .6), 0, 1, 2); [e.f(kreis(x, y - 250, 32), MESS) for x in (170, 910)]
    [(e.f([(x - 140, y - 70), (x, y - 96), (x + 140, y - 70), (x + 150, y + 40), (x, y + 60), (x - 150, y + 40)], FELLW), e.s([(x + 40, y - 60), (x + 60, y + 30)], 9, mal(FELLW, .7))) for x in (370, 710)]
    p = e.f([(130, y + 60), (540, y + 30), (950, y + 60), (980, y + 560), (100, y + 560)], (82, 150, 142), False); [e.in_(p, [(x, y), (x + 60, y), (x + 60, y + 600), (x, y + 600)], (214, 90, 120), False) for x in range(140, 1000, 160)]; e.in_(p, [(60, y + 20), (1000, y + 20), (1000, y + 110), (60, y + 110)], FELLW, False)
def wolk(e, x, y, s=1.0, c=(250, 246, 236)): [e.f(kreis(x + a * s, y + b * s, r * s), c) for a, b, r in ((-90, 10, 60), (-20, -20, 84), (70, -4, 66), (120, 20, 44))]
def wiese(L, y=860, t=.5): e = E(t); e.f([(-80, y), (300, y - 24), (700, y + 8), (1160, y - 18), (1160, 2000), (-80, 2000)], RASEN); r = np.random.default_rng(3); [e.s([(x, yy), (x + r.uniform(-8, 8), yy - 28)], 7, mal(RASEN, r.uniform(.6, 1.35)), False) for x, yy in zip(r.uniform(0, W, 110), r.uniform(y + 10, y + 420, 110))]; L.append(e)
def strauch(e, x, y, s=1.0): [e.f(kreis(x + a * s, y + b * s, r * s), mal(RASEN2, k)) for a, b, r, k in ((-80, 0, 80, .9), (0, -50, 100, 1.2), (90, 0, 84, .75))]; [e.f(kreis(x + a * s, y + b * s, 14 * s), HIMB) for a, b in ((-90, -20), (-20, -90), (30, -30), (90, -20), (-40, 10))]
def mitte_(L, wer, x=540, y=560, g=1.15, *a, tiefe=1.0, weg=None, **k): e = P_(L, tiefe, (x, 1000), weg or wipp()); wer(e, form(x, y, g), *a, **k); return e


# ── Einstellungen ──
def s01():      # Dickens genervt, Hammer und Zettel
    L = himb(1, 1.1, y=460, k=.7); strahlen(L, 540, 520, (236, 112, 140), .08); mitte_(L, dickens, 440, 540, 1.22, "eng", "schmerz", 10, weg=lambda t: (3 * math.sin(t * 21), 0, 1, .01 * math.sin(t * 3), 1))
    e = P_(L, 1.2, (860, 640), lambda t: (0, 0, 1, .05 * math.sin(t * 3), 1)); zettel(e, form(840, 520, .8, dreh=.07), ("", ""), 190, 230, nagel=False); [e.s([(710 + i * 2, y), (960, y + 14)], 8, TINTE, False) for i, y in enumerate((420, 480, 540, 600))]; griff(e, 850, 790, -1, HD, DROCK, 1.0); return L
def s02():      # der Zettel an der Wand
    L = []; tapete(L, boden_=0, k=.7, y=480); z = P_(L, 1.0, (540, 330), lambda t: (0, 0, 1, .10 * math.exp(-t * 1.4) * math.sin(t * 9), 1)); f = form(540, 540, 1.35); zettel(z, f, (), 260, 270); ft(z, f, 0, 30, "?", 330, HIMB); return L
def s03():      # Andersen stellt sich vor
    L = minze(3, 1.1); strahlen(L, 540, 640, (150, 220, 192), .1); e = P_(L, 1.0, (540, 1000), lambda t: (0, 14 * weich(t / .5) - 14, 1, .02 * math.sin(t * 2), 1)); andersen(e, form(540, 720, 1.2), "offen", "froh", 0); return L
def s04():      # die kleine Meerjungfrau
    L = neu((74, 160, 190), (22, 60, 104), 15, 1.1, c=(180, 240, 255)); b = E(.4); [b.s([(x, 1300), (x + 30, 1100), (x - 20, 950), (x + 16, 860 - x % 90)], 34, (44, 120, 100)) for x in (60, 170, 940, 1040)]; [b.f(kreis(x, y, r), (150, 214, 230)) for x, y, r in ((180, 300, 18), (220, 220, 12), (880, 420, 20), (850, 330, 12), (930, 250, 16))]; L.append(b)
    r = P_(L, .8); r.f([(260, 1130), (330, 960), (560, 900), (760, 960), (850, 1140), (800, 1300), (280, 1300)], (92, 92, 122)); e = P_(L, 1.0, (520, 900), schwimm)
    q = e.f([(410, 780), (640, 780), (690, 900), (800, 980), (900, 950), (960, 860), (985, 890), (950, 1000), (840, 1080), (660, 1060), (460, 980), (400, 880)], (60, 176, 142)); [e.s([(x - 24, y), (x, y + 18), (x + 24, y)], 7, (30, 110, 104)) for x, y in ((470, 860), (540, 880), (610, 880), (520, 940), (590, 950), (670, 960), (740, 1010), (810, 1020))]; e.f([(940, 880), (900, 770), (960, 800), (990, 760), (1010, 820), (1070, 830), (1000, 910)], (90, 206, 160))
    f = form(520, 460, .92); c = (222, 106, 62); e.f(f([(-120, -60), (-190, 80), (-210, 300), (-160, 440), (-100, 340), (100, 340), (170, 440), (210, 290), (180, 80), (120, -60)]), mal(c, .8)); e.f(f([(-60, 110), (60, 110), (70, 210), (150, 240), (150, 380), (-150, 380), (-150, 240), (-70, 210)]), HF["h"]); [e.f(f([(v * 14, 300), (v * 70, 262), (v * 128, 300), (v * 100, 356), (v * 40, 356)]), HIMB) for v in (-1, 1)]; [arm(e, f([(v * 140, 260), (v * 176, 380), (v * 120, 470)]), 52, HF["h"]) for v in (-1, 1)]; e.f(f([(-112, 340), (112, 340), (130, 420), (-130, 420)]), (60, 176, 142))
    kopf(e, f, HF, 1, "offen", "froh", 0, .92); p = e.f(f([(-108, 10), (-140, -90), (-90, -200), (0, -222), (90, -200), (140, -90), (108, 10), (94, -90), (20, -146), (-60, -100)]), c); e.in_(p, f([(44, -300), (44, 40), (200, 40), (200, -300)]), mal(c, .6), False); stern(e, *f([(-84, -150)])[0], 40, BUTTER); return L
def kueken(e, f, c, gross=False):
    e.s(f([(-20, 100), (-20, 160)]), 13 * f.s, (222, 130, 50), False, False); e.s(f([(30, 100), (30, 160)]), 13 * f.s, (222, 130, 50), False, False); p = e.f(f([(-130, -10), (-150, -50), (-90, -30), (0, -40), (90, -20), (104, 50), (50, 112), (-60, 112), (-120, 60)]), c); e.in_(p, f([(-200, 60), (200, 40), (200, 200), (-200, 200)]), mal(c, .72)); e.f(f(kreis(66, -80, 72)), c); e.f(f([(126, -94), (196, -76), (128, -50)]), (232, 130, 46)); e.f(f(kreis(86, -96, 17)), FELLW); e.f(f(kreis(90, -94, 10)), SCHWARZ); e.f(f([(-70, 10), (-10, -6), (20, 30), (-30, 66), (-80, 50)]), mal(c, .82))
    if gross: e.s(f([(60, -126), (96, -122), (116, -134)]), 9 * f.s, mal(c, .4)); [e.s(f([(40 + i * 14, -146), (30 + i * 18, -184)]), 8 * f.s, c) for i in range(3)]
def s05():      # das hässliche Entlein
    L = garten(17, 1.0); wiese(L, 700); w = P_(L, .6); w.f([(-80, 1010), (300, 980), (800, 990), (1160, 1020), (1160, 2000), (-80, 2000)], (74, 150, 176)); [w.s([(x, y), (x + 90, y - 6), (x + 180, y)], 8, (150, 206, 216)) for x, y in ((80, 1060), (600, 1080), (330, 1120), (820, 1050))]
    for i, (x, y) in enumerate(((180, 860), (380, 800), (930, 850))): e = P_(L, .9 + .05 * i, (x, y + 120), lambda t, i=i: (0, -14 * abs(math.sin(t * 6 + i)), 1, 0, 1)); kueken(e, form(x, y, .72, i == 2), (250, 208, 84))
    e = P_(L, 1.1, (620, 900), lambda t: (0, 6 * math.sin(t * 2), 1, .02 * math.sin(t * 2), 1)); kueken(e, form(600, 640, 1.75), (142, 138, 152), True); traenen(L, 760, 500, .9, 1, 0); return L
def bildrahmen(e, f, w=210, h=270, c=MESS): e.f(f([(-w - 30, -h - 24), (w + 46, -h - 24), (w + 46, h + 48), (-w - 30, h + 48)]), (60, 34, 40), False); e.f(f([(-w - 38, -h - 38), (w + 38, -h - 38), (w + 38, h + 38), (-w - 38, h + 38)]), c, False); e.s(f([(-w - 18, -h - 18), (w + 18, -h - 18), (w + 18, h + 18), (-w - 18, h + 18), (-w - 18, -h - 18)]), 7 * f.s, mal(c, .55), False, False); e.f(f([(-w, -h), (w, -h), (w, h), (-w, h)]), (190, 222, 214), False)
def s06():      # Schwärmen vor dem Porträt
    L = lavend(19, 1.05); e = P_(L, .9, (760, 400)); f = form(770, 450, .92); bildrahmen(e, f); dickens(e, form(770, 420, .62), "offen", "ernst", koerper=False); e.f(f([(-150, 270), (-120, 190), (-40, 160), (40, 160), (120, 190), (150, 270)]), DROCK, False); mitte_(L, andersen, 330, 640, 1.08, "zu", "froh")
    for i, (x, y, q) in enumerate(((500, 260, .5), (420, 170, .34), (560, 150, .28))): h = P_(L, 1.2, (x, y), lambda t, i=i: (0, -18 * t, 1 + .1 * math.sin(t * 5 + i), .1 * math.sin(t * 2 + i), 1)); herz_(h, form(x, y, q), HIMB)
    return L
def s07():      # Briefregen
    L = butter(21, 1.0); r = np.random.default_rng(2); b = P_(L, .8)
    for i in range(18): x, y = r.uniform(60, 1020), 1120 - 26 * (i % 6) - 220 * math.exp(-((r.uniform(-1, 1)) ** 2) * 2) * (i % 3 == 0); umschlag(b, form(x, y, .8, False, r.uniform(-.5, .5)), HIMB)
    for i in range(5): x = (200, 820, 480, 690, 320)[i]; e = P_(L, 1.0 + .06 * i, (x, 400), lambda t, i=i: (14 * math.sin(t * 2 + i), -200 + (300 * t + i * 210) % 1200, 1, .2 * math.sin(t * 2.3 + i), 1)); umschlag(e, form(x, 120, .95, False, (i - 2) * .12), HIMB)
    return L
def s08():      # eine höfliche Antwort
    L = minze(23, .95); mitte_(L, dickens, 440, 560, 1.15, "offen", "froh", 8); e = P_(L, 1.2, (800, 780), lambda t: (0, 60 * (1 - weich(t / .4)), 1, .03 * math.sin(t * 2), 1)); umschlag(e, form(800, 740, .85, dreh=.06)); griff(e, 830, 850, -1, HD, DROCK, .9); return L
def s09():      # die Einladung
    L = himb(25, .95); e = P_(L, 1.0, (540, 620)); f = form(520, 560, 1.0, dreh=-.04); blatt(e, f, 370, 420); ft(e, f, 0, -290, "Lieber Andersen,", 82, fo=FK); ft(e, f, 0, -120, "besuchen Sie", 104, fo=FK); ft(e, f, 0, 0, "uns doch", 104, fo=FK); ft(e, f, 0, 120, "einmal!", 104, HIMB, fo=FK); ft(e, f, 130, 290, "C. Dickens", 78, fo=FK); q = P_(L, 1.2, (800, 900), lambda t: (8 * math.sin(t * 5), 5 * math.sin(t * 8), 1, 0, 1)); feder_(q, 800, 880, HD, DROCK); return L
def s10():      # der sagt sofort zu
    L = lavend(27, 1.0); strahlen(L, 540, 560, (180, 168, 224), .1); mitte_(L, dickens, 380, 560, 1.15, "gross", "auf", 14); e = P_(L, 1.2, (800, 600), lambda t: (0, 0, .4 + .6 * weich((t - .9) / .2), .04 * math.sin(t * 4), weich((t - .9) / .1))); f = form(800, 560, .9, dreh=.08); blatt(e, f, 230, 280); ft(e, f, 0, -90, "JA!", 210, HIMB); ft(e, f, 0, 70, "Ich komme", 82, fo=FK); ft(e, f, 0, 160, "sofort.", 82, fo=FK); return L
def s11():      # vor der Tür
    L = garten(29, 1.05); b = P_(L, .4); wolk(b, 180, 230, 1.1); wolk(b, 920, 170, .8); h = P_(L, .55, (640, 860)); landhaus(h, form(610, 660, 1.0)); wiese(L, 960, .7); s = P_(L, .9); strauch(s, 1000, 980, .9); e = P_(L, 1.1, (300, 1100), lambda t: (-70 * (1 - weich(t / 1.3)), -6 * abs(math.sin(t * 6)) * (t < 1.3), 1, 0, 1)); geher(e, 270, 1150, .74, AROCK, "a", hut_=True); schrankkoffer(e, form(105, 1090, .55)); sch = P_(L, 1.2, (770, 1060), auf_(.8)); schild(sch, form(780, 1060, 1.0, dreh=-.03), "Juni 1857", 230); return L
def s12():      # zwei Wochen
    L = butter(31, 1.0); e = P_(L, 1.0, (540, 800), lambda t: (0, -120 * (1 - weich(t / .25)), 1, 0, 1)); schrankkoffer(e, form(540, 640, 1.9), "2 Wochen"); s = P_(L, .6); s.f(kreis(540, 945, 430, 40), (130, 82, 56)); return L
def s13():      # der Gast strahlt neben dem Scherbenhaufen
    L = []; tapete(L, (236, 192, 108), 33, .95); mitte_(L, andersen, 330, 560, 1.08, "offen", "froh", 10); e = P_(L, 1.15, (780, 560)); f = form(780, 540, .95, dreh=.04); blatt(e, f, 250, 360); ft(e, f, 0, -270, "Guter Gast", 88)
    for i, w in enumerate(("leise", "hilfsbereit", "geht bald")): y = -130 + i * 150; ft(e, f, 40, y, w, 76, fo=FK); k = P_(L, 1.16, tuple(f([(-170, y)])[0]), auf_(.5 + i * .4, .2)); kreuz(k, *f([(-180, y)])[0], 30, HIMB, 16)
    return L
def s14():      # zerbrochene Vase
    L = []; tapete(L, (236, 192, 108), 33, .95); mitte_(L, andersen, 290, 560, 1.08, "gross", "auf", 14); t = P_(L, 1.05); kasten(t, 610, 850, 940, 884, MOEBEL); [kasten(t, x, 884, x + 30, 1300, mal(MOEBEL, .7)) for x in (640, 880)]
    v = P_(L, 1.15, (780, 850), lambda q: (40 * weich((q - .2) / 1.6), 900 * max(0, q - 1.7) ** 2, 1, .10 * math.sin(q * 11) + .5 * weich((q - .3) / 1.7), 1)); f = form(780, 850, 1.1); p = v.f(f([(-50, 0), (-94, -110), (-50, -210), (-60, -260), (60, -260), (50, -210), (94, -110), (50, 0)]), (74, 130, 176)); v.in_(p, f([(20, -300), (30, 20), (200, 20), (200, -300)]), (40, 76, 124)); v.s(f([(-84, -120), (0, -96), (84, -120)]), 18, FELLW); [(v.s(f([(0, -250), (a, -380)]), 10, RASEN2), v.f(f(kreis(a, -390, 36)), HIMB), v.f(f(kreis(a, -390, 14)), BUTTER)) for a in (-70, 0, 70)]; return L
def s15():      # Fehler 1: am ersten Morgen
    L = garten(35, 1.0); b = P_(L, .4); kasten(b, -60, -60, 1140, 2000, (196, 128, 142)); kasten(b, 90, 130, 520, 800, FELLW); kasten(b, 116, 156, 494, 774, (150, 206, 220)); sonne(b, 300, 560, 100); b.f([(116, 640), (300, 610), (494, 650), (494, 774), (116, 774)], RASEN); kasten(b, 298, 156, 314, 774, FELLW); kasten(b, 116, 440, 494, 456, FELLW); L.append(licht(300, 520, 720, k=.6))
    e = P_(L, 1.0, (660, 1000), wipp(.02, 2)); f = form(640, 620, 1.12); andersen(e, f, "offen", "lach", 0, hemd=True); p = e.f(f([(-164, -110), (-140, -210), (0, -300), (150, -340), (250, -230), (270, -110), (210, -180), (130, -190), (130, -110), (0, -140)]), FELLW); e.in_(p, f([(60, -400), (60, 0), (300, 0), (300, -400)]), mal(FELLW, .76)); e.f(f(kreis(268, -96, 32)), HIMB); e.f(f([(-172, -136), (0, -170), (172, -136), (176, -76), (0, -112), (-176, -76)]), HIMB); plakette(L, 850, 230, 1, 1.0, .5); return L
def s16():      # in Dänemark üblich
    L = minze(37, .95); mitte_(L, andersen, 360, 640, 1.12, "offen", "auf", 8); e = P_(L, 1.1, (560, 520), auf_(.1)); sprech(e, 510, 150, 990, 500, 510, 610); g = P_(L, 1.15, (750, 320), lambda t: (0, 0, 1, .03 * math.sin(t * 4), weich((t - .5) / .2))); flagge(g, form(750, 322, .86)); z = P_(L, 1.2, (860, 1000)); zeige(z, 860, 860, 1, HA, AROCK); return L
def s17():      # rasiert vom Sohn
    L = []; tapete(L, (140, 170, 210), 39, .95); e = P_(L, 1.0, (420, 1000)); f = form(400, 640, 1.15); andersen(e, f, "zu", "froh", 0, hemd=True); [e.f(f(kreis(x, y, r)), (252, 250, 246)) for x, y, r in ((-84, 70, 30), (84, 70, 30), (-78, 116, 36), (78, 116, 36), (-46, 160, 38), (46, 160, 38), (0, 184, 38), (-20, 206, 28), (30, 206, 28))]; e.f(f([(-170, 236), (170, 236), (240, 560), (-240, 560)]), HIMB, False)
    s = P_(L, .95, (820, 1000), wipp(.012, 2.6)); sohn(s, form(830, 460, .95), "gross", "schmerz", -12); m = P_(L, 1.25, (700, 760), lambda t: (-26 * math.sin(t * 4), 14 * math.sin(t * 4), 1, 0, 1)); m.f([(520, 700), (700, 760), (690, 800), (510, 744)], (214, 222, 232), False); m.s([(516, 742), (694, 800)], 7, (120, 130, 150), False, False); griff(m, 740, 800, -1, HF, (58, 104, 122), .85); return L
def familie(L, augen="gross", mund="auf", y=560, by=0, zusatz=None):
    for i, (w, x, dy, g) in enumerate(((kate, 200, -10, .86), (cath, 880, 0, .88), (dickens, 540, 60, .98))): e = P_(L, .9 + .06 * i, (x, 1000), wipp(.012, 2.4, i)); f = form(x, y + dy, g); w(e, f, augen, mund, (12, -12, 0)[i]); zusatz and zusatz(e, f, i)
def s18():      # entsetzt
    L = himb(41, 1.05); strahlen(L, 540, 560, (236, 116, 140), .14); familie(L); return L
def s19():      # zum Friseur
    L = garten(43, 1.0); b = P_(L, .5); kasten(b, 380, 170, 1160, 1080, (226, 178, 118)); kasten(b, 380, 170, 1160, 300, HIMB2); b.text((760, 234), "FRISEUR", FB(108), BUTTER); kasten(b, 690, 380, 1010, 780, (90, 130, 150)); kasten(b, 704, 394, 996, 766, (156, 206, 214)); [b.s([(800 + v * 34, 640), (860 - v * 34, 500)], 16, (90, 90, 110), False, False) for v in (-1, 1)]; [b.s(kreis(830 + v * 40, 668, 26) + [(856 + v * 40, 668)], 12, (90, 90, 110), True, False) for v in (-1, 1)]; kasten(b, -80, 1080, 1160, 2000, (150, 132, 128))
    p = P_(L, .8); kasten(p, 470, 400, 550, 860, FELLW); [p.f([(470, y + 40), (550, y), (550, y + 46), (470, y + 86)], c, False) for y, c in zip(range(410, 800, 92), (HIMB, (60, 90, 160)) * 3)]; p.f(kreis(510, 392, 50, 34), MESS); p.f(kreis(510, 868, 50, 34), MESS); e = P_(L, 1.1, (200, 1100), lambda t: (70 * t, -7 * abs(math.sin(t * 6)), 1, 0, 1)); geher(e, 170, 1130, .8, AROCK, "a", hut_=True); return L
def braten(e, x, y, s=1.0): f = form(x, y, s); e.f(f(kreis(0, 10, 230, 30)), (214, 216, 226)); p = e.f(f([(-170, 0), (-150, -90), (-50, -140), (80, -130), (160, -70), (170, 0)]), (188, 104, 54)); e.in_(p, f([(50, -200), (50, 30), (300, 30), (300, -200)]), (120, 58, 40)); [(e.s(f([(v * 130, -40), (v * 220, -90)]), 24 * s, FELLW, False, False), e.f(f(kreis(v * 224, -94, 20)), FELLW)) for v in (-1, 1)]
def s20():      # Fehler 2: beim Abendessen
    L = nachtb(45, 1.0, y=700, c=(255, 200, 120), k=.8); b = P_(L, .8); b.f([(-60, 860), (1140, 860), (1140, 940), (-60, 940)], FELLW, False); kasten(b, -60, 940, 1140, 2000, mal(FELLW, .8)); [b.s([(x, 950), (x + 10, 1300)], 16, mal(FELLW, .55), False) for x in range(40, 1100, 150)]; braten(b, 540, 850, 1.15)
    li = E(.9, True, flacker=.3); k = P_(L, .9); [kerze(k, li, x, 640, 220, 34, .5, 340) for x in (170, 910)]; [k.f(kreis(x, 868, 60, 14), MESS) for x in (170, 910)]; L.append(li); plakette(L, 540, 400, 2, 1.25, .5); return L
BLAUD = (112, 152, 206)
def s21():      # der angebotene Arm
    L = lavend(47, 1.0); mitte_(L, dickens, 310, 560, 1.05, "offen", "froh", 14); e = P_(L, 1.0, (800, 1000), wipp(.014, 2, 2)); dame(e, form(800, 580, .98), (222, 180, 96), BLAUD, "offen", "froh", -14); a = P_(L, 1.2, (400, 900), FH(.4, .4, 80)); arm(a, [(110, 900), (260, 1080), (480, 1010), (570, 930)], 120, DROCK); a.f(kreis(590, 912, 54), HD["h"]); [finger(a, [(590, 890 + i * 28), (650, 880 + i * 30)], 28, HD["h"]) for i in range(4)]; return L
def s22():      # Andersen drängt sich dazwischen
    L = lavend(47, 1.0); mitte_(L, dickens, 210, 560, .98, "gross", "auf", 14); e = P_(L, .95, (890, 1000), lambda t: (70 * weich((t - .2) / .35), 0, 1, .10 * weich((t - .2) / .35), 1)); dame(e, form(860, 580, .92), (222, 180, 96), BLAUD, "gross", "auf", -14)
    m = P_(L, 1.1, (540, 1000), lambda t: (0, 420 * (1 - weich(t / .5)), 1, .015 * math.sin(t * 3), 1)); andersen(m, form(545, 600, 1.12), "offen", "lach", -10); a = P_(L, 1.2, (300, 1000), lambda t: (0, 0, 1, 0, weich((t - 1.4) / .25))); arm(a, [(760, 1080), (560, 1120), (330, 1000)], 112, AROCK); a.f(kreis(300, 984, 54), HA["h"]); [finger(a, [(306, 960 + i * 28), (246, 950 + i * 30)], 28, HA["h"]) for i in range(4)]; return L
def s23():      # Abmarsch ins Esszimmer
    L = []; tapete(L, (214, 112, 130), 49, .95, 1020); b = P_(L, .6); kasten(b, 720, 250, 1160, 1020, FELLW); kasten(b, 756, 290, 1160, 1020, (252, 214, 124)); L.append(licht(940, 640, 520, k=.6)); d = P_(L, .9); damevonhinten(d, 180, 1080, .74, BLAUD, (222, 180, 96))
    e = P_(L, 1.0, (560, 1100), lambda t: (30 * t, -10 * abs(math.sin(t * 5)), 1, 0, 1)); geher(e, 640, 1100, .86, DROCK, "d", armv=False, trauer=True); geher(e, 440, 1110, .95, AROCK, "a"); return L
def regenwolke(e, x, y, s=1.0): wolk(e, x, y, s, (92, 96, 124)); wolk(e, x - 10 * s, y - 16 * s, s * .8, (126, 130, 158))
def s24():      # Fehler 3: eher traurig
    L = nachtb(51, 1.2); mitte_(L, andersen, 430, 640, 1.12, "offen", "ernst", 0); w = P_(L, 1.1, (430, 250), lambda t: (14 * math.sin(t * 1.4), 0, 1, 0, 1)); regenwolke(w, 420, 270, 1.6); plakette(L, 860, 330, 3, 1.0, .4); return L
def s25():      # Post aus Dänemark
    L = garten(53, .95); e = P_(L, 1.0, (540, 620), lambda t: (0, -300 * (1 - weich(t / .3)), 1, .16 * (1 - weich(t / .35)), 1)); f = form(540, 580, 1.2, dreh=-.03); zeitung(e, f, "KOPENHAGEN", "", 84); flagge(e, form(*f([(0, -90)])[0], .85, False, -.03)); return L
def s26():      # der Verriss
    L = himb(55, .8); e = P_(L, 1.0, (560, 560)); f = form(560, 540, 1.35, dreh=.02); e.f(f([(-330, -400), (330, -400), (330, 420), (-330, 420)]), (240, 230, 206), False); ft(e, f, 0, -300, "Neues Buch", 84); e.s(f([(-270, -240), (270, -240)]), 7, TINTE, False, False); buch(e, form(*f([(-130, 10)])[0], .8), (70, 120, 130), "H.C.A."); [e.s(f([(70, y), (270, y)]), 10, (150, 134, 130), False, False) for y in range(-160, 200, 44)]
    q = P_(L, 1.2, (560, 700), lambda t: (0, 0, 1 + 1.4 * (1 - weich((t - 1.2) / .18)), 0, weich((t - 1.2) / .08))); g = form(560, 770, 1.1, dreh=-.14); q.s(g([(-330, -80), (330, -80), (330, 80), (-330, 80), (-330, -80)]), 16, HIMB, False, False); q.f(g([(-318, -68), (318, -68), (318, 68), (-318, 68)]), (252, 226, 214), False); ft(q, g, 0, -4, "SCHLECHT", 120, HIMB); return L
def s27():      # Catherine kommt aus dem Haus
    L = []; b = P_(L, .4); L[:0] = garten(57, .95); kasten(b, -60, -60, 1140, 2000, (178, 88, 72)); [b.s([(x + (j % 2) * 60, y), (x + 100 + (j % 2) * 60, y)], 5, (120, 54, 52), False, False) for j, y in enumerate(range(0, 1300, 46)) for x in range(-60, 1140, 120)]; kasten(b, 210, 110, 870, 1500, FELLW); kasten(b, 250, 150, 830, 1500, (72, 50, 62)); L.append(licht(540, 500, 560, k=.4)); mitte_(L, cath, 540, 600, 1.1, "gross", "auf", -8); s = P_(L, 1.2); strauch(s, 60, 1080, 1.0); strauch(s, 1030, 1080, 1.0); return L
def liegend(e, f):
    """Andersen liegt bäuchlings auf dem Rasen, Kopf links"""
    s = f.s; e.s(f([(120, 10), (330, 16), (560, 24)]), 92 * s, (190, 170, 138), True, False); e.s(f([(120, 36), (330, 50), (540, 58)]), 60 * s, (130, 112, 96), True, False); e.f(f([(540, -30), (600, -50), (640, -10), (628, 84), (560, 80)]), (60, 42, 44)); p = e.f(f([(-190, -40), (-90, -92), (60, -84), (200, -60), (290, 30), (180, 74), (-60, 76), (-190, 50)]), AROCK); e.in_(p, f([(-300, 20), (400, 10), (400, 120), (-300, 120)]), mal(AROCK, .55)); e.s(f([(-120, 10), (-260, 60), (-420, 66)]), 58 * s, mal(AROCK, 1.25), True, False); e.f(f(kreis(-436, 64, 32)), HA["h"])
    e.f(f([(-196, -46), (-160, -56), (-150, 50), (-196, 50)]), FELLW, False); e.f(f([(-330, -30), (-280, -70), (-200, -60), (-180, 10), (-210, 60), (-300, 66), (-340, 30)]), HA["h"]); [e.f(f(kreis(x, y, r)), AHAAR) for x, y, r in ((-310, -56, 34), (-262, -86, 40), (-210, -70, 38), (-186, -26, 32), (-240, -40, 40), (-296, -20, 28))]; [e.s(f([(x - 20, y + 6), (x, y - 14), (x + 20, y + 6)]), 6 * s, mal(AHAAR, 1.7)) for x, y in ((-300, -56), (-256, -90), (-212, -70), (-240, -36))]
def s28():      # mit dem Gesicht im Gras
    L = garten(59, 1.0); b = P_(L, .4); landhaus(b, form(720, 500, .62)); wiese(L, 690, .6); s = P_(L, .7); strauch(s, 120, 700, .9); e = P_(L, 1.0, (520, 900), lambda t: (0, 0, 1 + .012 * math.sin(t * 9), 0, 1)); liegend(e, form(500, 900, 1.05)); g = P_(L, 1.2); r = np.random.default_rng(8); [g.s([(x, 1050 + r.uniform(0, 30)), (x + r.uniform(-14, 14), 985 + r.uniform(0, 30))], 11, mal(RASEN, r.uniform(.6, 1.2))) for x in r.uniform(20, 1060, 80)]; z = P_(L, .9); z.f([(150, 1060), (330, 1010), (420, 1090), (230, 1150)], (236, 226, 204), False); return L
def s29():      # Tränensee
    L = garten(59, .9); wiese(L, 520, .5); e = P_(L, 1.0, (560, 760), lambda t: (0, 0, 1 + .016 * math.sin(t * 11), 0, 1)); liegend(e, form(1010, 760, 1.9)); p = P_(L, 1.1, (430, 960), lambda t: (0, 0, .7 + .3 * weich(t / 1.2), 0, 1)); p.f(kreis(440, 950, 380, 70), (110, 184, 214)); p.f(kreis(400, 936, 240, 30), (176, 224, 238)); traenen(L, 420, 850, 1.1, 3, 30, v=80); return L
def s30():      # der größte Fehler
    L = himb(61, 1.1); strahlen(L, 540, 560, (240, 120, 144), .25); plakette(L, 540, 560, 4, 2.3, .05); return L
def s31():      # er fährt einfach nicht ab
    L = []; tapete(L, (118, 190, 164), 63, .95, 1060); e = P_(L, 1.0, (540, 1000)); f = form(540, 740, 1.15); sessel(e, f); andersen(e, form(540, 520, .98), "zu", "froh"); g = form(540, 740, 1.15); lehnen(e, g)
    for v in (-1, 1): arm(e, [(540 + v * 240, 710), (540 + v * 300, 790), (540 + v * 264, 850)], 84, AROCK); e.f(kreis(540 + v * 262, 850, 44), HA["h"])
    k = P_(L, 1.1); schrankkoffer(k, form(900, 1060, .62)); netz(k, 1024, 980, 130, -1, 1); return L
def kalenderblatt(e, f, n): e.f(f([(-186, -226), (214, -226), (214, 250), (-186, 250)]), (60, 34, 46), False); e.f(f([(-200, -240), (200, -240), (200, 236), (-200, 236)]), PAPIER, False); e.f(f([(-200, -240), (200, -240), (200, -130), (-200, -130)]), HIMB, False); ft(e, f, 0, -188, "WOCHE", 78, FELLW); ft(e, f, 0, 46, str(n), 320)
def s32():      # drei, vier, fünf
    L = butter(65, 1.0); T_ = [seit("Aus zwei Wochen", "werden drei", 1) - .05, seit("Aus zwei Wochen", "dann vier", 1), seit("Aus zwei Wochen", "dann fünf", 1)]
    for i, (x, y, n, t0) in enumerate(((250, 380, 2, -1), (800, 400, 3, T_[0]), (260, 860, 4, T_[1]), (800, 870, 5, T_[2]))): e = P_(L, 1.0 + .04 * i, (x, y), lambda t, t0=t0: (0, 0, 1 + .8 * (1 - weich((t - t0) / .18)), 0, weich((t - t0) / .1) if t0 > 0 else 1)); kalenderblatt(e, form(x, y, .92, dreh=(-.05, .04, .03, -.05)[i]), n)
    return L
def s33():      # Kate
    L = minze(67, 1.05); strahlen(L, 540, 560, (150, 220, 192), .08); mitte_(L, kate, 540, 540, 1.2, "eng", "ernst", 10); s = P_(L, 1.2); schild(s, form(540, 1010, 1.0, dreh=-.02), "Kate Dickens", 310); return L
def s34():      # der Langweiler redet und redet
    L = butter(69, .9); mitte_(L, andersen, 300, 500, 1.0, "zu", "auf", 0)
    for i, (x, y, g) in enumerate(((690, 200, 100), (810, 370, 124), (720, 560, 104))): e = P_(L, 1.1 + .04 * i, (x, y), auf_(.15 + .4 * i, .25)); sprech(e, x - 230, y - 80, x + 230, y + 76, 470, y + 110); e.text((x, y - 6), "bla bla", FK(g), TINTE)
    return L
def s35():      # und blieb
    L = nachtb(71, 1.3, y=460); e = P_(L, 1.0, (540, 800)); f = form(540, 640, 1.1); sessel(e, f); andersen(e, form(540, 440, .92), "offen", "froh"); lehnen(e, f); n = P_(L, 1.2); netz(n, -10, -10, 470); netz(n, 1090, -10, 420, -1); netz(n, 270, 470, 200, 1, 1); s = P_(L, 1.25, (860, 0), lambda t: (0, 26 * math.sin(t * 1.6), 1, 0, 1)); s.s([(860, -80), (860, 330)], 5, (226, 226, 236), False, False); s.f(kreis(860, 366, 40, 46), TINTE); [s.s([(860 + v * 20, 350 + i * 14), (860 + v * 76, 320 + i * 22), (860 + v * 90, 370 + i * 26)], 8, TINTE, True, False) for v in (-1, 1) for i in range(4)]; [s.f(kreis(860 + v * 13, 384, 9), FELLW) for v in (-1, 1)]; return L
def s36():      # Abreise unter Tränen
    L = garten(73, 1.0); b = P_(L, .4); landhaus(b, form(830, 560, .5)); wiese(L, 760, .5); w = P_(L, .6); w.f([(-80, 1040), (1160, 1020), (1160, 1200), (-80, 1210)], (206, 172, 122)); p_ = P_(L, .95, (880, 1090), lambda t: (16 * t, -9 * abs(math.sin(t * 7)), 1, .02 * math.sin(t * 7), 1)); schimmel(p_, form(840, 1105, .6), False, c=(176, 112, 74)); p_.s([(660, 920), (840, 915)], 12, TINTE, True, False); kutsche(L, 280, 1100, .95, lambda e, f: andersen(e, f, "offen", "schmerz", koerper=False), 16); t = P_(L, 1.1, (280, 700), lambda q: (16 * q + 0, 5 * math.sin(q * 9), 1, 0, 1)); [t.f([(280 + v * 24, 800), (280 + v * 24 - 11, 834), (280 + v * 24, 850), (280 + v * 24 + 11, 834)], (110, 184, 226)) for v in (-1, 1)]; return L
def s37():      # schönste Zeit seines Lebens
    L = lavend(75, 1.1, c=(255, 210, 220)); e = P_(L, 1.0, (540, 1000), wipp(.03, 1.6)); andersen(e, form(540, 620, 1.12), "zu", "froh")
    a = P_(L, 1.2, (540, 1000), wipp(.03, 1.6)); f = form(540, 1010, .62); bildrahmen(a, f, 300, 190); landhaus(a, form(540, 1040, .32)); [finger(a, [(540 + v * 236, 960 + i * 34), (540 + v * 180, 962 + i * 34)], 32, HA["h"]) for v in (-1, 1) for i in range(3)]
    for i, (x, y, q) in enumerate(((210, 330, .5), (870, 280, .6), (760, 160, .3), (320, 180, .32))): h = P_(L, 1.15, (x, y), lambda t, i=i: (0, -14 * t, 1 + .1 * math.sin(t * 4 + i), .1 * math.sin(t * 2 + i), 1)); herz_(h, form(x, y, q), HIMB)
    return L
def s38():      # Tür zum Gästezimmer
    L = []; tapete(L, (118, 190, 164), 77, .9, 1060); b = P_(L, .6); tuerf(b, 560, 190, 980, 1060, (150, 88, 66)); schild(b, form(770, 300, .8), "Gästezimmer", 230, 56, 76); e = P_(L, 1.1, (300, 1000), lambda t: (50 * t, -6 * abs(math.sin(t * 5)), 1, 0, 1)); geher(e, 270, 1120, .92, DROCK, "d"); h = P_(L, 1.15, (450, 700), lambda t: (50 * t, -6 * abs(math.sin(t * 5)), 1, 0, 1)); f = form(440, 640, .5, dreh=.1); h.f(f([(-110, -80), (110, -80), (110, 100), (-110, 100)]), PAPIER, False); return L
def s39():      # der Hammer
    L = []; tapete(L, boden_=0, s=79, k=.6); e = P_(L, 1.0, (420, 300)); f = form(430, 580, 1.25, dreh=-.03); zettel(e, f, (), 270, 270); [e.s(f([(-210, y), (200 - 60 * (i % 2), y + 4)]), 10, TINTE, False) for i, y in enumerate((-130, -60, 10, 80, 150))]
    h = P_(L, 1.25, (900, 560), lambda t: (0, 0, 1, .5 * abs(math.sin(t * 5.2)), 1)); h.s([(500, 250), (900, 560)], 40, MOEBEL, False, False); g = form(480, 236, 1.0, dreh=.66); h.f(g([(-40, -110), (50, -110), (50, 80), (-40, 80)]), (128, 132, 156), False); h.f(g([(10, -110), (50, -110), (50, 80), (10, 80)]), (74, 78, 104), False); griff(h, 860, 560, -1, HD, DROCK, 1.1); return L
def s40():      # das Zimmer
    L = []; tapete(L, (118, 190, 164), 81, 1.0, 0, k=.7, y=300); b = P_(L, .8); bett(b, 790); z = P_(L, 1.0, (540, 160), wipp(.01, 3)); zettel(z, form(540, 270, 1.0), ("Hans Andersen", "schlief hier", "5 Wochen."), 300, 180, 86); return L
def s41():      # eine Ewigkeit
    L = nachtb(83, 1.25, y=420); 
    for i, (w, x, g) in enumerate(((kate, 200, .74), (cath, 880, .76), (dickens, 540, .84))): e = P_(L, .9 + .06 * i, (x, 1000), wipp(.01, 1.2, i)); f = form(x, 600 + 20 * (i == 2), g); w(e, f, "zu", "ernst"); (netz(e, x + (-150 if i == 0 else 150) * g, 600 - 190 * g, 170, 1 if i == 0 else -1) if i < 2 else None)
    u = P_(L, .8); f = form(540, 220, 1.1); uhr(u, f, 5, 0); m = P_(L, 1.15, (540, 220), lambda t: (0, 0, 1, 9 * t, 1)); m.s([(540, 236), (540, 128)], 12, HIMB, False, False); n = P_(L, 1.2); netz(n, -10, -10, 330); netz(n, 1090, -10, 330, -1); return L
def s42():      # unbeantwortete Post
    L = butter(85, .85); mitte_(L, dickens, 320, 480, 1.0, "eng", "ernst", -14); p = P_(L, 1.1); pult(p, 990); r = np.random.default_rng(4); [umschlag(p, form(790 + r.uniform(-24, 24), 940 - i * 58, .86, False, r.uniform(-.10, .10)), HIMB) for i in range(11)]; netz(p, 990, 260, 170, -1, 1); return L
def s43():      # er wartet am Fenster
    L = nachtb(87, 1.2); b = P_(L, .5); kasten(b, -60, -60, 1140, 2000, (120, 100, 130)); kasten(b, 520, 130, 1010, 860, FELLW); kasten(b, 548, 158, 982, 832, (62, 84, 140)); [b.f(kreis(x, y, 8), FELLW) for x, y in zip(np.random.default_rng(3).uniform(556, 974, 40), np.random.default_rng(4).uniform(166, 700, 40))]; b.f([(548, 740), (760, 700), (982, 750), (982, 832), (548, 832)], (222, 228, 240)); kasten(b, 758, 158, 774, 832, FELLW); kasten(b, 548, 480, 982, 496, FELLW); mitte_(L, andersen, 330, 560, 1.05, "offen", "ernst", 14); p = P_(L, 1.15); pult(p, 1020); kasten(p, 566, 866, 906, 1046, (60, 34, 46)); kasten(p, 556, 856, 896, 1036, PAPIER); kasten(p, 816, 872, 876, 940, HIMB); p.text((710, 976), "An Dickens", FK(70), TINTE); li = E(1.0, True, flacker=.3); kerze(p, li, 960, 850, 170, 30, .5, 330); L.append(li); return L
def s44():      # ratlos
    L = minze(89, .9); mitte_(L, andersen, 540, 640, 1.18, "gross", "ernst", 0)
    for i, (x, y, g, d) in enumerate(((190, 340, 400, 14), (890, 310, 440, -12), (540, 210, 330, 4))): e = P_(L, 1.1, (x, y), lambda t, i=i: (0, 10 * math.sin(t * 2 + i), .05 + .95 * weich((t - .25 * i) / .25), .06 * math.sin(t * 2 + i), 1)); e.text((x, y), "?", FB(g), (HIMB, BUTTER, HIMB)[i], dreh=d)
    return L
def s45():      # hätte es doch jemand gesagt
    L = butter(91, 1.0); mitte_(L, dickens, 250, 660, .96, "offen", "auf", 14); mitte_(L, andersen, 850, 680, .94, "offen", "ernst", -14, tiefe=.95); e = P_(L, 1.2, (500, 330), auf_(seit("Vielleicht hätte", "dass es Zeit") - .1)); sprech(e, 190, 130, 890, 370, 330, 500); e.text((540, 206), "Es ist Zeit", FB(100), TINTE); e.text((540, 304), "zu gehen.", FB(100), HIMB); return L
def s46():      # höfliches Lächeln
    L = lavend(93, 1.05); familie(L, "offen", "lach"); t = P_(L, 1.1, (300, 420), lambda q: (0, 120 * ((q * .5) % 1), 1, 0, 1)); [t.f([(x, 380), (x - 16, 426), (x, 446), (x + 16, 426)], (176, 224, 246)) for x in (656, 100, 990)]; return L
def s47():      # wer könnte das sein?
    L = himb(95, 1.0); 
    for i, (x, g) in enumerate(((190, .8), (890, .8), (540, 1.05))): e = P_(L, .9 + .1 * i, (x, 1000), wipp(.014, 2, i)); f = form(x, 560, g); c = ((58, 30, 62), (58, 30, 62), (34, 20, 44))[i]; e.f(f([(0, -200), (110, -170), (140, -40), (110, 120), (50, 200), (90, 250), (330, 320), (400, 560), (420, 1400), (-420, 1400), (-400, 560), (-330, 320), (-90, 250), (-50, 200), (-110, 120), (-140, -40), (-110, -170)]), c); ft(e, f, 0, 0, "?", 260, BUTTER)
    return L
def heute(e, f, haar, farbe, *a, C=HR, br=1.0): mann(e, f, 1, *a, farbe, haar, C, br=br); e.f(f([(-120, 214), (0, 262), (120, 214), (130, 262), (0, 330), (-130, 262)]), mal(farbe, .75))
def s48():      # Verabschieden im Flur
    L = neu((236, 214, 176), (150, 112, 92), 97, 1.0); b = P_(L, .5); tuerf(b, 600, 170, 980, 1100, (86, 132, 128)); kasten(b, -60, 1100, 1140, 2000, (120, 78, 60)); kasten(b, 60, 440, 420, 462, MOEBEL); [b.s([(x, 462), (x, 510)], 14, MESS, False, False) for x in (110, 370)]; b.f([(66, 500), (150, 500), (170, 800), (50, 800)], (190, 120, 60), False); u = P_(L, .6); f = form(300, 230, .8); uhr(u, f, 11, 0); m = P_(L, .62, (300, 230), lambda t: (0, 0, 1, 3 * t, 1)); m.s([(300, 236), (300, 156)], 9, HIMB, False, False)
    g = P_(L, .95, (290, 1000), wipp(.01, 1.2)); heute(g, form(290, 640, .92), (92, 64, 48), (96, 130, 176), "eng", "ernst", 12); e = P_(L, 1.05, (760, 1000), wipp(.03, 4)); f = form(770, 610, 1.0); heute(e, f, (196, 132, 70), (212, 82, 62), "offen", "lach", -12, C=HF); e.f(f([(-140, -100), (-120, -200), (0, -250), (120, -200), (140, -100), (0, -128)]), (70, 90, 130)); e.f(f([(-144, -134), (144, -134), (144, -92), (-144, -92)]), (100, 124, 170), False); e.f(f(kreis(0, -262, 34)), FELLW); s = P_(L, 1.2, (540, 330), auf_(.9)); sprech(s, 420, 110, 1000, 290, 700, 410); s.text((710, 196), "Ach, und noch was …", FK(66), TINTE); return L
def s49():      # verschicken
    L = minze(99, 1.0); strahlen(L, 540, 640, (150, 220, 192), .08); e = P_(L, 1.0, (540, 700), wipp(.02, 1.8)); f = form(540, 790, .98, dreh=-.03); handy(e, f, 400); g = f([(0, -80)])[0]; e.f(f([(-196, -300), (196, -300), (196, 130), (-196, 130)]), (222, 90, 120), False); andersen(e, form(g[0], g[1] - 14, .66, dreh=-.03), "offen", "froh", koerper=False)
    q = P_(L, 1.15, tuple(f([(60, 240)])[0]), auf_(1.0)); q.f(f([(-60, 180), (200, 180), (212, 240), (200, 300), (-60, 300), (-72, 240)]), MINZE); ft(q, f, 70, 238, "gesendet", 60); return L


PLAN = [("s01", None, "", ""), ("s02", "dass er einen Zettel", "staub", "hart"), ("s03", "Es war Hans", "gold", "tinte"), ("s04", "der Dichter von", "", "hart"), ("s05", "und dem hässlichen", "", "hart"), ("s06", "Andersen verehrt", "gold", "hart"), ("s07", "und schreibt ihm", "", "hart"), ("s08", "Dickens antwortet", "", "hart"), ("s09", "Irgendwann schreibt", "staub", "hart"), ("s10", "Vermutlich hat", "", "hart"),
        ("s11", "Im Juni", "gold", "tinte"), ("s12", "Er will höchstens", "", "hart"), ("s13", "Und dann macht", "", "hart"), ("s14", "was man als Gast", "", "hart"), ("s15", "Fehler Nummer eins", "gold", "tinte"), ("s16", "Andersen erklärt", "", "hart"), ("s17", "dass ein Sohn", "", "hart"), ("s18", "Die Familie ist", "", "schlag"), ("s19", "Dickens schickt", "", "hart"),
        ("s20", "Fehler Nummer zwei", "funken", "tinte"), ("s21", "Dickens bietet", "staub", "hart"), ("s22", "Da schiebt", "", "hart"), ("s23", "und marschiert", "gold", "hart"), ("s24", "Fehler Nummer drei", "regen", "tinte"), ("s25", "Aus Dänemark kommt", "", "hart"), ("s26", "und darin steht", "staub", "hart"), ("s27", "Als Dickens Frau", "", "hart"), ("s28", "liegt Andersen", "", "hart"), ("s29", "und weint", "", "hart"),
        ("s30", "Der größte", "funken", "schlag"), ("s31", "Er fährt einfach", "staub", "hart"), ("s32", "Aus zwei Wochen", "", "hart"), ("s33", "Dickens Tochter", "", "hart"), ("s34", "Er war ein", "", "hart"), ("s35", "und er blieb", "staub", "hart"), ("s36", "Als Andersen endlich", "", "tinte"), ("s37", "Für ihn war", "gold", "hart"), ("s38", "Dickens geht", "", "hart"), ("s39", "und hängt dort", "staub", "hart"),
        ("s40", "Hans Andersen schlief", "staub", "blende"), ("s41", "Der Familie kam", "staub", "hart"), ("s42", "Danach beantwortet", "staub", "tinte"), ("s43", "Andersen schreibt weiter", "", "hart"), ("s44", "Er hat nie", "", "hart"), ("s45", "Vielleicht hätte", "", "blende"), ("s46", "Aber dafür", "", "hart"), ("s47", "Du kennst", "", "tinte"), ("s48", "der sich beim", "", "hart"), ("s49", "Schick ihm", "gold", "hart")]
ZITATE = [("Er war ein knochiger", "blieb als Andersen", "Kate Dickens", "über Hans Christian Andersen"), ("Hans Andersen schlief", "Ewigkeit", "Charles Dickens", "Zettel im Gästezimmer, 1857")]
TITEL = ("s03", [("DER SCHLIMMSTE GAST", 196, "GARABD.TTF", 74, 5, False), ("ENGLAND 1857", 286, "GARABD.TTF", 50, 9, False)]); SCHLUSS = [("Und er blieb", 180, "GARAIT.TTF", 88, 0, False), ("und blieb.", 276, "GARAIT.TTF", 88, 0, False)]
ZEITEN = {}; STOESSE = [("und darin steht", 0, 1.3)]; ERSETZEN = {"achtzehnhundertsiebenundfünfzig": "1857"}; STICH = (1.03, 1.0, .97)
