"""Einmalige Freigabe: erlaubt dem Upload-Workflow, Videos auf den YouTube-Kanal „Zitat des Tages“ hochzuladen.

Ablauf:
  1. In der Google Cloud Console (am besten dasselbe Projekt wie für „Wort des Tages“) unter
     APIs & Dienste → Anmeldedaten → „Anmeldedaten erstellen“ → OAuth-Client-ID → Typ „Desktop-App“
     anlegen und die JSON-Datei herunterladen (landet als client_secret_….json im Download-Ordner).
  2. python youtube_freigabe.py [Pfad zur JSON-Datei]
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
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.readonly",
          "https://www.googleapis.com/auth/youtube.force-ssl"]  # Beschreibungen nachträglich ändern


def client_file():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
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
    print("Im Browser anmelden und den Kanal „Zitat des Tages“ auswählen …")
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent select_account",
                                  open_browser=True)
    if not creds.refresh_token:
        sys.exit("Google hat kein Refresh-Token geliefert – bitte erneut ausführen.")

    yt = build("youtube", "v3", credentials=creds)
    items = yt.channels().list(part="snippet", mine=True).execute().get("items", [])
    names = [c["snippet"]["title"] for c in items]
    print("Freigegebener Kanal:", ", ".join(names) or "keiner")
    if not any("zitat" in n.lower() for n in names):
        sys.exit("Das ist nicht der Kanal „Zitat des Tages“ – nichts gespeichert. Bitte erneut ausführen "
                 "und beim Anmelden den richtigen Kanal wählen.")

    set_secret("YOUTUBE_ZDT_CLIENT_ID", client["client_id"])
    set_secret("YOUTUBE_ZDT_CLIENT_SECRET", client["client_secret"])
    set_secret("YOUTUBE_ZDT_REFRESH_TOKEN", creds.refresh_token)
    print(f"Fertig: Zugang als GitHub-Secrets in {REPO} gespeichert. Die JSON-Datei kann jetzt gelöscht werden.")


if __name__ == "__main__":
    main()
