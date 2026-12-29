"""Gemeinsames Filmwerkzeug der Tintenbuch-Reihe: Bild, Untertitel, Zitattafeln, Schnitt.
Aufruf: python film.py <ordner> bauen [szenen] | bogen [zeiten] | film [teile] | fertig
Der Videoordner enthält skript.md, stimme.mp3, worte.json, szenen.py und klang.py. szenen.py liefert:
  PLAN      [(funktion, wortfolge des beginns oder None, teilchen, schnitt)]; teilchen: staub glut funken gold nebel regen schnee ""; schnitt: "" hart tinte schlag blende
  ZITATE    [(erste wortfolge, letztes wort, zeile 1, zeile 2)]
  TITEL     (szene, [(text, y, schrift, größe, sperrung, gold)]);  SCHLUSS (gleiche zeilen) nach dem letzten wort
  ZEITEN    {szene: (wortfolge, wortversatz, sekunden)}: die szene bekommt diesen zeitpunkt als argument
  STOESSE   [(wortfolge, wortversatz, sekunden)]: kurzer bildstoß;  STUMM {szene}: ohne untertitel
  KOPF      [(zeilen, erste szene, letzte szene)]: schrift, die über diese szenen hinweg ohne einblenden steht (wort-filme)
  MAXMB     höchste größe des fertigen films in MB (sonst 42)
  ERSETZEN  {gesprochen: geschrieben}, z. B. ausgeschriebene jahreszahlen;  STICH (r, g, b): farbstich des ganzen videos"""
import os, json, math, pickle, re, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
WERK = Path(__file__).resolve().parent
if __name__ == "__main__": os.environ["TINTE_ORDNER"] = str(Path(sys.argv[1]).resolve())
O = Path(os.environ["TINTE_ORDNER"]); sys.path.insert(0, str(WERK)); sys.path.insert(0, str(O))
from nacht import W, H, rauschfeld
import szenen
X = lambda n, d: getattr(szenen, n, d)
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); KERNE = max(1, min(8, os.cpu_count() or 1)); FPS = 30; K = 24; CACHE = O / "zwischen"
WORTE = json.load(open(O / "worte.json", encoding="utf8")); norm = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower()); _w = [norm(x[0]) for x in WORTE]


def ab(p, i0=0):
    q = norm(p).split(); return next(i for i in range(i0, len(_w)) if _w[i:i + len(q)] == q)


S = [(n, 0.0 if p is None else WORTE[ab(p)][1] - .10, te, st) for n, p, te, st in szenen.PLAN]; ENDE = WORTE[-1][2]; DAUER = ENDE + 3.4
zeitpunkt = lambda z: WORTE[ab(z[0]) + z[1]][1] + z[2]
Q = []
for k, (a, b, z1, z2) in enumerate(X("ZITATE", [])): i0 = ab(a); Q.append((i0, ab(b, i0) + 1, k + 1, z1, z2))
STOESSE = [x[1] for x in S if x[3] == "schlag"] + [zeitpunkt(z) for z in X("STOESSE", [])]; STUMM = X("STUMM", set()); ERSETZEN = X("ERSETZEN", {}); STICH = np.array(X("STICH", (1, 1, 1)), np.float32)


def bauen(n):
    s = next(x for x in S if x[0] == n)[1]; fn = getattr(szenen, n); korn = np.clip((rauschfeld(5, 190, 2) - .60) * 3.2, 0, .8) * (.35 + .65 * rauschfeld(6, 9, 3)); korn = korn.astype(np.float32)
    z = X("ZEITEN", {}).get(n); L = fn(zeitpunkt(z) - s) if z else fn()
    return [e if e.im is None else e.fertig(korn) if (e.licht or e.im) else e for e in L]


# ── Schrift wie in den App-Videos (makkabaeus/bild.py): Creme, das gerade gesprochene Wort golden, Kommendes gedimmt ──
from nacht import schrift
FONT, FQ, FQ_S, FZ = [schrift(a, b) for a, b in (("GARABD.TTF", 64), ("GARAIT.TTF", 68), ("GARA.TTF", 38), ("GARABD.TTF", 32))]
CAP_W, CAP_Y, LH, QLH, QM = 720, 1230, 84, 84, 1010; CREAM, GOLD = (250, 246, 238), (240, 200, 110); _d = ImageDraw.Draw(Image.new("L", (1, 1)))
phr, cur = [], []; imzitat = {i for a, b, *_ in Q for i in range(a, b)}
KLEIN = set("der die das des den dem ein eine einen er man ihm ihn ihr im in auf vor aus und mit von zu denen seinen seinem neben für".split())
def aufteilen(ws):
    """Satz in gleich lange Stücke bis 46 Zeichen teilen, nie hinter einem kleinen Bindewort"""
    tx = lambda q: len(" ".join(x[0] for x in q)); n = math.ceil(tx(ws) / 46)
    if n < 2: return [ws]
    ziel = tx(ws) / n; k = min(range(2, len(ws) - 1), key=lambda k: abs(tx(ws[:k]) - ziel) + (14 if norm(ws[k - 1][0]) in KLEIN else 0) - (7 if ws[k - 1][0][-1] in ",;" else 0) + (99 if tx(ws[:k]) > 46 else 0)); return [ws[:k]] + aufteilen(ws[k:])
for j, w in enumerate(WORTE):
    if j in imzitat: continue
    kern = re.sub(r"[.,;:!?„“]", "", w[0]); cur.append([w[0].replace(kern, ERSETZEN.get(kern, kern)), w[1], w[2]])
    if re.search(r"[.?!:]“?$", w[0]): phr += aufteilen(cur); cur = []
erste = sorted([p[0][1] for p in phr] + [WORTE[q[0]][1] for q in Q]) + [1e9]
PH = [(p[0][1] - .12, min(p[-1][2] + .5, next(x for x in erste if x > p[-1][1]) - .12), p) for p in phr]; QU = [(WORTE[a][1] - .10, min(WORTE[b - 1][2] + 1.1, next(x for x in erste if x > WORTE[b - 1][1]) - .1), WORTE[a:b], n, s1, s2) for a, b, n, s1, s2 in Q]


def zeilen(ws, font, maxw):
    L, c = [], []
    for w in ws:
        if c and _d.textlength(" ".join(x[0] for x in c + [w]), font=font) > maxw: L.append(c); c = [w]
        else: c.append(w)
    L.append(c)
    if len(L) >= 2 and len(L[-1]) == 1 and len(L[-2]) > 2 and _d.textlength(L[-2][-1][0] + " " + L[-1][0][0], font=font) <= maxw: L[-1] = L[-2][-1:] + L[-1]; L[-2] = L[-2][:-1]
    return L


def setze(ds, d, L, font, y, lh, akt, kommend):
    j = 0
    for ln in L:
        x = W / 2 - _d.textlength(" ".join(q[0] for q in ln), font=font) / 2
        for w in ln:
            col = GOLD + (255,) if j == akt else CREAM + ((255,) if j < akt else (kommend,)); ds.text((x + 3, y + 4), w[0], font=font, fill=(0, 0, 0, 240), anchor="lm"); d.text((x, y), w[0], font=font, fill=col, anchor="lm"); x += _d.textlength(w[0] + " ", font=font); j += 1
        y += lh


_t = {}
def tafel(ws, t, zitat=None):
    akt = max([j for j, w in enumerate(ws) if w[1] - .04 <= t] or [-1]); key = (ws[0][1], akt)
    if key not in _t:
        if len(_t) > 12: _t.clear()
        if zitat is None:
            img, sh = Image.new("RGBA", (W, 330)), Image.new("RGBA", (W, 330)); L = zeilen(ws, FONT, CAP_W); setze(ImageDraw.Draw(sh), ImageDraw.Draw(img), L, FONT, 165 - (len(L) - 1) * LH // 2, LH, akt, 150); sh = sh.filter(ImageFilter.GaussianBlur(7)); sh.alpha_composite(img); a = np.asarray(sh).astype(np.float32); _t[key] = (a[..., :3], a[..., 3:] / 255, CAP_Y - 165)
        else:
            L = zeilen(ws, FQ, CAP_W); h = len(L) * QLH; ho = h + 400; band = Image.new("L", (W, ho), 0); ImageDraw.Draw(band).rectangle((0, 95, W, ho - 95), fill=172); band = band.filter(ImageFilter.GaussianBlur(42)); img, sh = Image.new("RGBA", (W, ho)), Image.new("RGBA", (W, ho)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh); setze(ds, d, L, FQ, 180 + QLH // 2, QLH, akt, 105)
            for dd, off, c in ((ds, 3, (0, 0, 0, 230)), (d, 0, GOLD + (255,))):
                dd.text((W // 2 + off, 105 + off), f"ZITAT {zitat[0]} / {len(Q)}" if len(Q) > 1 else "ZITAT", font=FZ, fill=c, anchor="mm"); dd.line((W // 2 - 70 + off, 140 + off, W // 2 + 70 + off, 140 + off), fill=c, width=2); dd.text((W // 2 + off, h + 236 + off), "— " + zitat[1], font=FQ_S, fill=c, anchor="mm"); dd.text((W // 2 + off, h + 284 + off), zitat[2], font=FQ_S, fill=c, anchor="mm")
            sh = sh.filter(ImageFilter.GaussianBlur(7)); b = Image.merge("RGBA", (Image.new("L", band.size, 0),) * 3 + (band,)); b.alpha_composite(sh); b.alpha_composite(img); a = np.asarray(b).astype(np.float32); _t[key] = (a[..., :3], a[..., 3:] / 255, QM - h // 2 - 180)
    return _t[key]


def verlauf(zeil):
    """Goldtitel wie in den App-Videos: (Text, y, Schrift, Größe, Sperrung, gold)"""
    img = Image.new("RGBA", (W, H))
    for txt, y, fo, gr, sperr, gold in zeil:
        f = schrift(fo, gr); b = [_d.textlength(c, font=f) for c in txt]; x = W / 2 - (sum(b) + sperr * (len(txt) - 1)) / 2; m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        for c, w in zip(txt, b): d.text((x, y), c, font=f, fill=255, anchor="lm"); x += w + sperr
        sh = Image.new("RGBA", (W, H)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.7)))); img.alpha_composite(sh); v = np.clip((np.arange(H) - (y - gr * .36)) / (gr * .72), 0, 1)[:, None]; o, u = np.array((255, 236, 184) if gold else (255, 252, 246)), np.array((198, 134, 50) if gold else (214, 204, 188)); a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (o * (1 - v) + u * v)[:, None]; a[..., 3] = np.asarray(m); img.alpha_composite(Image.fromarray(a, "RGBA"))
    a = np.asarray(img).astype(np.float32); return a[..., :3], a[..., 3:] / 255


# ── Bild ──
def teilchen(im, art, t, s):
    if not art: return
    n = {"staub": 70, "glut": 60, "funken": 80, "gold": 70, "nebel": 0, "regen": 130, "schnee": 110}[art]; r = np.random.default_rng(int(s * 97) + 5); x, y, v, g, ph = r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(.4, 1.4, n), r.uniform(.8, 2.4, n), r.uniform(0, 6.28, n)
    tempo, col = {"staub": (-14, (120, 140, 150)), "glut": (-150, (255, 96, 40)), "funken": (-260, (255, 160, 70)), "gold": (-34, (255, 206, 120)), "nebel": (0, (0, 0, 0)), "regen": (1500, (120, 150, 170)), "schnee": (90, (190, 200, 210))}[art]; e = np.zeros((H // 2, W // 2, 3), np.float32)
    for i in range(n):
        yy = (y[i] + tempo * v[i] * t) % H; xx = (x[i] + 34 * math.sin(ph[i] + t * v[i] * 1.6)) % W; a = .35 + .65 * abs(math.sin(ph[i] + t * 2.3 * v[i])); l = abs(tempo) * v[i] * .03; cv2.line(e, (int(xx / 2), int(yy / 2)), (int((xx + 3 * math.sin(ph[i] + t)) / 2), int((yy + l) / 2)), tuple(c * a for c in col), max(1, int(g[i] * (1.2 if art != "staub" else .8))), cv2.LINE_AA)
    e = e + 1.6 * cv2.GaussianBlur(e, (0, 0), 5); im += cv2.resize(e, (W, H)) * .8


def teil(a):
    nr, frames, ziel = a; cv2.setNumThreads(1); geladen = {}; bilder = []
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); wab = []
    for v in range(3): a_, b_ = rauschfeld(70 + v, 26, 2) - .5, rauschfeld(80 + v, 26, 2) - .5; wab.append(((a_ * 9).astype(np.float32), (b_ * 9).astype(np.float32)))
    fleck = [cv2.resize(rauschfeld(90 + v, 3, 6), (W, H)) for v in range(3)]; vig = np.clip(1.12 - .55 * (np.hypot((gx / W - .5) * 1.25, (gy / H - .42) * 1.15) * 1.25) ** 2.2, .25, 1)[..., None]; unten = (1 - .80 * np.clip((gy - 1010) / 330, 0, 1) ** 1.1)[..., None].astype(np.float32); vig = np.repeat((vig * unten).astype(np.float32), 3, 2); nebfeld = np.clip((gy - 500) / 700, .15, 1)
    korn = [np.random.default_rng(q).normal(0, 4.2, (H, W, 1)).astype(np.float32).repeat(3, 2) for q in range(6)]; rauch = rauschfeld(44, 3, 5, W * 2, H); TI = verlauf(szenen.TITEL[1]) if X("TITEL", None) else None; AB = verlauf(szenen.SCHLUSS) if X("SCHLUSS", None) else None; KO = []
    for z_, a_, b_ in X("KOPF", []):
        c_, al_ = verlauf(z_); ys = np.where(al_.any((1, 2)))[0]; r_ = slice(ys[0], ys[-1] + 1); c_, al_ = c_ * al_, 1 - al_
        if len(z_) == 1: m_ = (ys[0] + ys[-1]) / 2; al_ = np.minimum(al_, 1 - .58 * np.exp(-(np.abs(np.arange(H) - m_) / 46) ** 4)[:, None, None]); r_ = slice(max(0, int(m_) - 80), int(m_) + 80)      # einzelne Zeile: dunkles Band dahinter
        KO.append((r_, c_[r_].astype(np.float32), al_[r_].astype(np.float32), a_, b_))
    e = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-threads", "2", str(ziel)], stdin=subprocess.PIPE) if ziel else None
    for n in frames:
        t = n / FPS; i = max(j for j, x in enumerate(S) if x[1] <= t + 1e-6); name, s, te, st = S[i]; end = S[i + 1][1] if i + 1 < len(S) else DAUER; q = t - s; u = q / max(1.2, end - s)
        if name not in geladen:
            geladen = {name: pickle.load(open(CACHE / f"{name}.pkl", "rb"))}
            for L in geladen[name]:
                if L.licht: L.k = cv2.resize(L.a, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
                else: ys, xs = np.where(L.a[::4, ::4, 3] > 0); L.box = (max(0, xs.min() * 4 - 14), max(0, ys.min() * 4 - 14), min(W, xs.max() * 4 + 18), min(H, ys.max() * 4 + 18))
        im = np.zeros((H, W, 3), np.float32); hub = min(.13, .036 * (end - s)); z0 = 1 + hub * (u if i % 3 != 1 else 1 - u); px = (0, 26, -26)[i % 3] * (u - .5); stoss = 0.0
        for c in STOESSE:
            if 0 <= t - c < .35: stoss = (1 - (t - c) / .35) ** 2
        for L in geladen[name]:
            z = 1 + (z0 - 1) * (.35 + L.tiefe) + .06 * stoss * L.tiefe; dx, dy, sk, dr, al = (0, 0, 1, 0, 1) if L.weg is None else L.weg(q); cx, cy = L.mitte
            c, w_ = math.cos(dr) * sk, math.sin(dr) * sk; A = np.array([[c, -w_, cx + dx - c * cx + w_ * cy], [w_, c, cy + dy - w_ * cx - c * cy], [0, 0, 1]]); B = np.array([[z, 0, 540 - z * 540 + px * L.tiefe], [0, z, 700 - z * 700], [0, 0, 1]]); M = np.linalg.inv(B @ A).astype(np.float32)
            if L.licht:
                f_ = 1 if not L.flacker else 1 - L.flacker * (.5 + .3 * math.sin(t * 11.3 + L.tiefe) + .3 * math.sin(t * 23.1 + 1.7) * math.sin(t * 5.3)); m4 = M[:2].copy(); m4[:, 2] /= 4
                g = cv2.resize(cv2.warpAffine(L.k, m4, (W // 4, H // 4), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), (W, H), interpolation=cv2.INTER_LINEAR)
                cv2.multiply(g, (f_ * al,) * 4, g); im = cv2.subtract(cv2.add(im, g), cv2.multiply(im, g, scale=1 / 300)); continue
            if L.tiefe <= .01: X0, Y0, X1, Y1 = 0, 0, W, H
            else:
                P = B @ A; e4 = np.array([[a, b, 1] for a in (L.box[0], L.box[2]) for b in (L.box[1], L.box[3])]).T; e4 = (P @ e4)[:2]; X0, Y0 = [int(max(0, v)) for v in e4.min(1) - 8]; X1, Y1 = int(min(W, e4[0].max() + 8)), int(min(H, e4[1].max() + 8))
                if X1 <= X0 or Y1 <= Y0: continue
            zz = np.s_[Y0:Y1, X0:X1]; wa = wab[(n // 5) % 3]; gx_, gy_ = gx[zz], gy[zz]
            mx = cv2.add(cv2.addWeighted(gx_, float(M[0, 0]), gy_, float(M[0, 1]), float(M[0, 2])), cv2.multiply(wa[0][zz], float(L.leben))); my = cv2.add(cv2.addWeighted(gx_, float(M[1, 0]), gy_, float(M[1, 1]), float(M[1, 2])), cv2.multiply(wa[1][zz], float(L.leben)))
            g = cv2.remap(L.a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if L.tiefe <= .01 else cv2.BORDER_CONSTANT); a1 = g[..., 3]; g3 = cv2.cvtColor(g, cv2.COLOR_RGBA2RGB)
            if L.tiefe <= .01: im = g3.astype(np.float32); continue
            r_ = cv2.merge([cv2.subtract(255, cv2.multiply(a1, float(al)) if al < 1 else a1)] * 3); neu = cv2.multiply(im[zz], r_, scale=1 / 255, dtype=cv2.CV_32F); im[zz] = cv2.scaleAdd(g3.astype(np.float32), float(al), neu)
        sch = int(t * 26) % W; nb = rauch[:, sch:sch + W]; k = .55 if te == "nebel" else .16; ne = cv2.multiply(cv2.threshold(nb - .42, 0, 0, cv2.THRESH_TOZERO)[1], nebfeld, scale=k); im = cv2.add(im, cv2.merge([ne * 150, ne * 165, ne * 172])); teilchen(im, te, q, s); im = cv2.multiply(im, vig)
        if st == "tinte" and q < .5:                 # das Bild blutet aus der Tinte auf
            m = np.clip((q / .5 * 1.25 - fleck[i % 3]) / .10, 0, 1)[..., None]; im *= m
        if i + 1 < len(S) and S[i + 1][3] == "tinte" and end - t < .22: m = np.clip((((end - t) / .22) * 1.25 - fleck[(i + 1) % 3][::-1]) / .12, 0, 1)[..., None]; im *= .15 + .85 * m
        if st == "blende" and q < .35: im = im * (.15 + .85 * q / .35)
        if st == "schlag" and q < .10: im = im * .35 + np.array((250, 226, 200), np.float32) * .65 * (1 - q / .10)
        im = cv2.add(im * STICH, korn[n % 6])
        for a_, e_, p in PH:
            if a_ <= t < e_ and name not in STUMM: c, al, y = tafel(p, t); al = al * min(1, (t - a_) / .12 + .1, (e_ - t) / .12); im[y:y + c.shape[0]] = im[y:y + c.shape[0]] * (1 - al) + c * al
        for a_, e_, p, nq, s1, s2 in QU:
            if a_ <= t < e_: c, al, y = tafel(p, t, (nq, s1, s2)); al = al * min(1, (t - a_) / .25 + .05, (e_ - t) / .2); im[y:y + c.shape[0]] = im[y:y + c.shape[0]] * (1 - al) + c * al
        if TI and name == szenen.TITEL[0]: al = TI[1] * min(1, max(0, (q - .15) / .4), (end - t) / .3); im = im * (1 - al) + TI[0] * al
        if AB and t > ENDE + .5: al = AB[1] * min(1, (t - ENDE - .5) / .5); im = im * (1 - al) + AB[0] * al
        for r_, c_, al_, a_, b_ in KO:
            if a_ <= i <= b_ and t < ENDE + .5: im[r_] = im[r_] * al_ + c_
        im = np.clip(im, 0, 255).astype(np.uint8)
        if e: e.stdin.write(im.tobytes())
        else: bilder.append(im)
    if e: e.stdin.close(); assert e.wait() == 0
    return bilder


class Bahn:
    """Bewegung als Tabelle, damit sie zwischengespeichert werden kann"""
    def __init__(self, f): self.p = [f(i / 120) for i in range(120 * 9)]
    def __call__(self, t): return self.p[min(len(self.p) - 1, max(0, int(t * 120)))]


def speichern(n):
    cv2.setNumThreads(1); L = bauen(n)
    for e in L: e.weg = Bahn(e.weg) if e.weg else None; e.r = None
    pickle.dump(L, open(CACHE / f"{n}.pkl", "wb")); return n


if __name__ == "__main__":
    import film            # Hilfsprozesse finden Klassen und Funktionen unter dem Modulnamen
    t0 = time.time(); art, rest = sys.argv[2], sys.argv[3:]; CACHE.mkdir(exist_ok=True); (O / "teile").mkdir(exist_ok=True); ges = int(DAUER * FPS); gr = [ges * i // K for i in range(K + 1)]
    print("Länge", round(DAUER, 1), "Szenen", len(S), "kürzeste/längste", round(min(b[1] - a[1] for a, b in zip(S, S[1:])), 2), round(max(b[1] - a[1] for a, b in zip(S, S[1:])), 2))
    if art == "bauen":
        with ProcessPoolExecutor(KERNE) as ex: list(ex.map(film.speichern, rest or [x[0] for x in S]))
    elif art in ("bilder", "bogen"):
        z = [float(a) for a in rest] or [s + .62 * ((S[i + 1][1] if i + 1 < len(S) else DAUER) - s) for i, (_, s, *_) in enumerate(S)]
        with ProcessPoolExecutor(KERNE) as ex: B = [r[0] for r in ex.map(film.teil, [(i, [int(a * FPS)], None) for i, a in enumerate(z)])]
        sp = 7 if len(B) > 4 else len(B); gr_ = (324, 576) if sp == 7 else (540, 960); m = Image.new("RGB", (gr_[0] * sp, gr_[1] * math.ceil(len(B) / sp)))
        for i, b in enumerate(B): m.paste(Image.fromarray(b).resize(gr_, Image.LANCZOS), (gr_[0] * (i % sp), gr_[1] * (i // sp)))
        m.save(O / "bogen.jpg", quality=90)
    elif art == "film":
        with ProcessPoolExecutor(KERNE) as ex: list(ex.map(film.teil, [(i, range(gr[i], gr[i + 1]), O / f"teile/{i:02d}.mp4") for i in ([int(a) for a in rest] or range(K))]))
    elif art == "fertig":
        (O / "teile/liste.txt").write_text("".join(f"file '{i:02d}.mp4'\n" for i in range(K)))
        subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-i", str(O / "teile/liste.txt"), "-i", str(O / "ton.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", f"{int(X('MAXMB', 42) * 8000 / DAUER)}k", "-bufsize", f"{int(X('MAXMB', 42) * 16000 / DAUER)}k", "-threads", "10", "-pix_fmt", "yuv420p", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-t", f"{ges / FPS:.3f}", "-movflags", "+faststart", str(O / "fertig.mp4")], check=True)
    print(art, round(time.time() - t0), "s")
