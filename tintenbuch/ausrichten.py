"""Wortzeiten: faster-whisper (Prozessor) hört die Stimme ab, die Zeiten werden auf den Originaltext übertragen.
Aufruf (Umgebung mit faster-whisper): python ausrichten.py <ordner>"""
import difflib, json, re, subprocess, sys
from pathlib import Path
import imageio_ffmpeg, numpy as np
from faster_whisper import WhisperModel
o = Path(sys.argv[1])
roh = open(o / "skript.md", encoding="utf8").read()
if "## Belege" in roh: text = roh.split(":\n", 1)[1].split("## Belege")[0]   # neuer Aufbau: Sprechtext als Fließtext
else: text = " ".join(re.sub(r"^\d+\.\s*", "", z) for z in open(o / "skript.md", encoding="utf8").read().split("## Quellen")[0].splitlines() if re.match(r"\d+\.", z))
W = text.split()
norm = lambda w: re.sub(r"[^a-z0-9äöüß]", "", w.lower())
# Ton selbst einlesen: neuere PyAV-Versionen vertragen sich nicht mit dem Einlesen in faster-whisper
ton = np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", str(o / "stimme.mp3"), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
seg, _ = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=8).transcribe(ton, language="de", word_timestamps=True, initial_prompt=" ".join(sorted({w for w in re.findall(r"[A-ZÄÖÜ][a-zäöüß]{5,}", text)}))[:300])
H = [(norm(w.word), w.start, w.end) for s in seg for w in s.words if norm(w.word)]
a, b = [norm(w) for w in W], [h[0] for h in H]
t = [None] * len(W); gut = 0
for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
    for k in range(n): t[i + k] = [H[j + k][1], H[j + k][2]]; gut += 1
i = 0
while i < len(t):
    if t[i] is None:
        j = i
        while j < len(t) and t[j] is None: j += 1
        s = t[i - 1][1] if i else 0; e = t[j][0] if j < len(t) else s + .4 * (j - i)
        print("geschätzt:", W[i:j], "gehört:", [h[0] for h in H if s - .05 <= h[1] < e])
        for k in range(i, j): t[k] = [s + (e - s) * (k - i) / (j - i), s + (e - s) * (k - i + 1) / (j - i)]
        i = j
    else: i += 1
json.dump([[w, *x] for w, x in zip(W, t)], open(o / "worte.json", "w", encoding="utf8"), ensure_ascii=False)
print(f"{gut}/{len(W)} Wörter erkannt, Ende {t[-1][1]:.1f}s")
