"""„Link im Kanalprofil“ im Bild, nur in der YouTube-Kopie eines Videos.

TikTok, Instagram, Facebook und Webseite bekommen weiter das unveränderte Original.
  einblenden(video, bild, ziel, ab)   legt ein durchsichtiges Bild (1080x1920) ab Sekunde „ab“ über das Video
  schlusshinweis(video, ziel)         gezeichnete Videos (Tintenbuch): in den letzten Sekunden dort, wo sonst die Untertitel
                                      stehen; nach dem letzten Wort ist dieser Platz frei (tintenbuch/film.py)
Geht etwas schief, kommt das Original zurück: Der Upload darf daran nie scheitern.
"""
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SEKUNDEN = 2.7  # das Schlussbild läuft 3,4 s, der letzte Untertitel ist nach 0,5 s weg
SCHRIFT = Path(__file__).resolve().parent / "tintenbuch" / "schriften" / "EBGaramond12-Bold.otf"


def ffmpeg():
    if shutil.which("ffmpeg"):
        return "ffmpeg"
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def dauer(video):
    aus = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(video)], capture_output=True, text=True, errors="replace").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", aus).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def einblenden(video, bild, ziel, ab=0.0):
    video, ziel = Path(video), Path(ziel)
    png = ziel.with_suffix(".png")
    try:
        bild.save(png)
        blende = f",fade=t=in:st={ab:.2f}:d=0.4:alpha=1" if ab > 0 else ""
        subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-i", str(video), "-loop", "1", "-framerate", "30", "-i", str(png),
                        "-filter_complex", f"[1:v]format=rgba{blende}[h];[0:v][h]overlay=0:0:shortest=1:enable='gte(t,{ab:.2f})'[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                        "-c:a", "copy", "-movflags", "+faststart", str(ziel)], check=True, timeout=1200)
        if abs(dauer(ziel) - dauer(video)) > 0.3:
            raise RuntimeError("Länge stimmt nicht")
        return ziel
    except Exception as e:
        print(f"Hinweis im Bild nicht möglich, YouTube bekommt das Original: {str(e)[:300]}", flush=True)
        return video
    finally:
        png.unlink(missing_ok=True)


def schlussbild():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f1, f2 = ImageFont.truetype(str(SCHRIFT), 46), ImageFont.truetype(str(SCHRIFT), 54)
    z1, z2 = "Die App Zitat des Tages", "Link im Kanalprofil"
    b = max(d.textlength(z1, font=f1), d.textlength(z2, font=f2)) / 2 + 48
    d.rounded_rectangle([W / 2 - b, 1216, W / 2 + b, 1386], radius=36, fill=(12, 10, 8, 200), outline=(240, 200, 110, 255), width=3)
    d.text((W / 2, 1266), z1, font=f1, fill=(250, 246, 238, 255), anchor="mm")
    d.text((W / 2, 1334), z2, font=f2, fill=(240, 200, 110, 255), anchor="mm")
    return im


def schlusshinweis(video, ziel):
    try:
        return einblenden(video, schlussbild(), ziel, max(0.0, dauer(video) - SEKUNDEN))
    except Exception as e:
        print(f"Hinweis im Bild nicht möglich, YouTube bekommt das Original: {str(e)[:300]}", flush=True)
        return Path(video)
