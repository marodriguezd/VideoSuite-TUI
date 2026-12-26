# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI schneidet, teilt, führt zusammen und komprimiert Videodateien über FFmpeg. Es läuft als Terminal-App auf Basis von Textual oder als Desktop-GUI auf Basis von CustomTkinter, mit denselben vier Werkzeugen in beiden: Clipper, Splitter, Merger und Compressor.

[English](README.md) · [Español](README_ES.md) · **Deutsch** · [Français](README_FR.md) · [Italiano](README_IT.md) · [简体中文](README_ZH.md)

> Früher Video-Slice-TUI. Video-Compressor-TUI wurde in der Version 0.2.0 in diese Suite aufgenommen, und sein Repository ist archiviert; Stapelkompression und -konvertierung leben jetzt hier.

![Hub-Bildschirm](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## Download

Fertige Programme sind jedem Release auf der [Releases-Seite](https://github.com/marodriguezd/VideoSuite-TUI/releases) angehängt: `VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` und `VideoSuite-linux-x64`. Eine Python-Installation ist nicht nötig.

FFmpeg ist in den Programmen nicht enthalten. VideoSuite steuert das `ffmpeg` und `ffprobe` des Systems, also installieren Sie FFmpeg (siehe Voraussetzungen) und stellen Sie sicher, dass beide im `PATH` liegen. Die App prüft das beim Start und meldet sich, wenn sie fehlen.

## Voraussetzungen

- Python 3.14 oder neuer (nur für den Start aus dem Quellcode)
- FFmpeg, installiert und im `PATH`:
  - Windows: [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Installation

Klonen Sie das Repository und starten Sie den Launcher. Beim ersten Start erstellt er `.venv` und installiert die Python-Abhängigkeiten.

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

Um die Umgebung stattdessen von Hand einzurichten, führen Sie `uv sync` aus (uv erstellt `.venv` aus `uv.lock`).

## Verwendung

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # Desktop-GUI

python src/main.py                       # TUI
python src/main.py --gui                 # Desktop-GUI
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| Option | Beschreibung |
|--------|--------------|
| `--gui`, `-g` | Startet die GUI statt der TUI |
| `--tool <name>` | Öffnet ein bestimmtes Werkzeug: `clipper`, `splitter`, `merger` oder `compressor` |
| `--video <pfad>` | Lädt eine Videodatei vor (wird mit clipper und splitter verwendet) |

Beide Oberflächen öffnen die nativen Datei- und Ordnerdialoge des Systems. In der TUI fragt der Dialog nach einem eingefügten Pfad, wenn Tkinter oder ein Desktop-Display nicht verfügbar ist. Unter Linux installieren Sie Tkinter für die nativen Dialoge (`python3-tk` auf Debian/Ubuntu, `python3-tkinter` auf Fedora, `tk` auf Arch Linux).

| Taste | Aktion |
|-------|--------|
| `Tab` | Zwischen den Steuerelementen wechseln |
| `q` / `Esc` | Anwendung beenden (Esc schließt zuerst einen offenen Dialog) |
| Maus | Vollständige Klickunterstützung für alle Schaltflächen und Tabs |

### Oberflächensprachen

TUI, Desktop-GUI und CLI sprechen English, Español, Deutsch, Français, Italiano und 简体中文. Die Sprache stammt aus der gespeicherten Einstellung `language` und fällt sonst auf das Gebietsschema des Systems zurück. Setzen Sie `VIDEOSUITE_LANG` auf einen Sprachcode (`en`, `es`, `de`, `fr`, `it`, `zh`), um eine Sprache zu erzwingen, oder wählen Sie die Sprache im Hub einer der beiden Oberflächen; eine Änderung dort gilt ab dem nächsten Start der App.

## Werkzeuge

### Hub

Der Hub hält das gemeinsame Video und den gemeinsamen Exportordner. Clipper und Splitter lesen beides aus dem Hub, sodass eine einzige Auswahl beide Werkzeuge versorgt. Merger und Compressor führen ihre eigenen Dateiwarteschlangen und übernehmen vom Hub nur den Exportordner.

### Clipper

Definieren Sie Zeitbereiche in einer Liste und exportieren Sie jeden als eigene Datei. Bereiche lassen sich per Stream Copy schneiden, was schnell ist und nicht neu kodiert, oder mit Neukodierung für bildgenaue Schnitte.

![Clipper-Werkzeug](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

Teilt ein Video in Stücke gleicher Länge (ein Intervall in MM:SS oder HH:MM:SS) oder in eine Zielanzahl von Stücken. Die Stücke werden als Bereichsliste erzeugt und wie Clipper-Bereiche exportiert.

![Splitter-Werkzeug](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

Stellen Sie mehrere Videodateien in eine Warteschlange, ordnen Sie sie und führen Sie sie mit dem Concat-Demuxer von FFmpeg zu einer einzigen Datei zusammen. Die Warteschlange gehört dem Merger: Das gemeinsame Video des Hubs zu ändern oder zu leeren, lässt sie unberührt.

![Merger-Werkzeug](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

Komprimiert oder konvertiert eine Warteschlange von Dateien im Stapel. Fügen Sie Dateien oder einen Ordner hinzu (Unterordner optional), wählen Sie ein Ausgabeformat (MP4, MKV, MOV oder WEBM), ein Qualitätsprofil (CRF 19, 23, 26 oder 30), ein Kodierungs-Preset und ein Dateinamenssuffix (`_compressed` als Standard) und starten Sie den Stapel mit Fortschrittsanzeige pro Datei. Wie der Merger führt der Compressor seine eigene Warteschlange in seinem Tab.

![Compressor-Werkzeug](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### Desktop-GUI

Dieselbe Suite als Desktop-GUI (CustomTkinter):

![Hub-Bildschirm (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![Clipper-Werkzeug (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![Splitter-Werkzeug (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![Merger-Werkzeug (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![Compressor-Werkzeug (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## Tests

Ein einziger Befehl prüft alles: `./gauntlet.sh` führt die Formatprüfung von ruff, das ruff-Lint, die Guardrail-Tests und die vollständige Testsuite aus, und die CI führt genau diesen Befehl bei jedem Pull Request aus. Letzter verifizierter Lauf (Python 3.14, Linux, unter Xvfb): 221 bestanden, 13 übersprungen.

```bash
./gauntlet.sh
```

Die Suite deckt Zeitanalyse, Pfadbereinigung und den Bau von FFmpeg-Befehlen ab (Unit), FFmpeg-Operationen an echten Dateien (Integration) sowie CLI-Argumente und Importe (E2E). Einige Integrationstests verwenden eine echte Videodatei: Setzen Sie `TEST_VIDEO_PATH` auf eine, um sie zu aktivieren.

## Projektstruktur

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Einheitlicher Einstiegspunkt
│   ├── logic/               # Zentrale Verarbeitungslogik
│   │   ├── time_utils.py    # Zeitanalyse und -formatierung
│   │   ├── ffmpeg_utils.py  # FFmpeg-Prozessläufer
│   │   ├── ffmpeg_builder.py # Bau von FFmpeg-Befehlen
│   │   ├── input_parsing.py # Bereinigung eingefügter Pfade
│   │   ├── output_utils.py  # Prüfung von Ausgabepfaden
│   │   ├── split_utils.py   # Erzeugung von Teilungsbereichen
│   │   └── models.py        # Domänenmodelle
│   ├── i18n/                # UI-Kataloge: en, es, de, fr, it, zh
│   └── ui/                  # Oberflächen
│       ├── app.py           # Textual-App
│       ├── screens/         # TUI-Bildschirme (Hub + die vier Werkzeuge)
│       ├── components/      # Gemeinsame TUI-Komponenten und Basisbildschirme
│       ├── gui/             # CustomTkinter-GUI (Hub + die vier Werkzeuge)
│       └── preferences.py   # Gespeicherte UI-Einstellungen
├── tests/                   # Unit-, Integrations-, E2E- und Guardrail-Tests
├── packaging/               # PyInstaller-Buildskript und Release Notes
├── gauntlet.sh              # Der eine Prüfbefehl
├── AGENTS.md                # Hausregeln und der Gauntlet-Vertrag
├── arranque.sh              # Launcher (erstellt .venv beim ersten Start)
├── uv.lock                  # Fixierte Abhängigkeiten (uv)
└── pytest.ini               # Pytest-Konfiguration
```

## Lizenz

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

Dieses Projekt steht unter der GNU General Public License v3.0 (GPL-3.0-only). Einzelheiten stehen in der Datei [LICENSE](LICENSE).

---

*Erstellt von [marodriguezd](https://github.com/marodriguezd)*
