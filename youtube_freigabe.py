"""Einmalige Freigabe: erlaubt dem Upload-Workflow, Videos auf den YouTube-Kanal „Zitat des Tages“ hochzuladen.

Ablauf:
  1. In der Google Cloud Console (am besten dasselbe Projekt wie für „Wort des Tages“) unter
     APIs & Dienste → Anmeldedaten → „Anmeldedaten erstellen“ → OAuth-Client-ID → Typ „Desktop-App“
     anlegen und die JSON-Datei herunterladen (landet als client_secret_….json im Download-Ordner).
  2. python youtube_freigabe.py [--app] [Pfad zur JSON-Datei]
     --app: Freigabe für den Kanal @zitatdestages-app (App-Videos, Secrets YOUTUBE_APP_*), danach startet der Upload
     Der Browser öffnet sich: anmelden, den Kanal „Zitat des Tages“ wählen, Zugriff erlauben.
  3. Das Skript prüft den Kanalnamen und speichert Client-ID, Client-Secret und Refresh-Token
     direkt als GitHub-Secrets (YOUTUBE_ZDT_*) im Repo neverever007/zitat-video. Nichts davon wird angezeigt.

Benötigt: pip install google-auth-oauthlib google-api-python-client, angemeldetes gh-CLI.
"""
import json
import subprocess
import sys
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

REPO = "neverever007/zitat-video"
APP = "--app" in sys.argv
PRE = "YOUTUBE_APP" if APP else "YOUTUBE_ZDT"
NAME = "@zitatdestages-app" if APP else "Zitat des Tages (@ZitatdesTagesDE)"
KANAL = "UCLG5ESCrAukZZx99YHLMfew" if APP else "UC_NewM6PsZnW22qv5WR_2Ww"  # beide heißen „Zitat des Tages“, daher die Kennung
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.readonly",
          "https://www.googleapis.com/auth/youtube.force-ssl"]  # Beschreibungen nachträglich ändern


def client_file():
    pfad = [a for a in sys.argv[1:] if not a.startswith("--")]
    if pfad:
        return Path(pfad[0])
    files = sorted((Path.home() / "Downloads").glob("client_secret*.json"), key=lambda p: p.stat().st_mtime)
    if not files:
        sys.exit("Keine client_secret_….json im Download-Ordner gefunden. Pfad bitte als Argument angeben.")
    return files[-1]


def set_secret(name, value):
    subprocess.run(["gh", "secret", "set", name, "-R", REPO], input=value.encode(), check=True,
                   stdout=subprocess.DEVNULL)


def main():
    path = client_file()
    print(f"Client-Datei: {path.name}")
    conf = json.loads(path.read_text(encoding="utf-8"))
    client = conf.get("installed") or conf.get("web")
    if not client:
        sys.exit("Die Datei ist kein OAuth-Client (Typ „Desktop-App“ wählen).")

    flow = InstalledAppFlow.from_client_secrets_file(str(path), SCOPES)
    print(f"Im Browser anmelden und den Kanal {NAME} auswählen …")
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent select_account",
                                  open_browser=True)
    if not creds.refresh_token:
        sys.exit("Google hat kein Refresh-Token geliefert – bitte erneut ausführen.")

    yt = build("youtube", "v3", credentials=creds)
    items = yt.channels().list(part="snippet", mine=True).execute().get("items", [])
    names = [c["snippet"]["title"] for c in items]
    print("Freigegebener Kanal:", ", ".join(names) or "keiner")
    if [c["id"] for c in items] != [KANAL]:
        sys.exit(f"Das ist nicht der Kanal {NAME} – nichts gespeichert. Bitte erneut ausführen "
                 "und beim Anmelden den richtigen Kanal wählen.")

    set_secret(f"{PRE}_CLIENT_ID", client["client_id"])
    set_secret(f"{PRE}_CLIENT_SECRET", client["client_secret"])
    set_secret(f"{PRE}_REFRESH_TOKEN", creds.refresh_token)
    print(f"Fertig: Zugang als GitHub-Secrets in {REPO} gespeichert. Die JSON-Datei kann jetzt gelöscht werden.")
    if APP:
        subprocess.run(["gh", "workflow", "run", "youtube-app.yml", "-R", REPO], check=True)
        print("Der Upload der App-Videos ist gestartet und läuft bei GitHub weiter, auch wenn der PC aus ist.")


if __name__ == "__main__":
    main()
