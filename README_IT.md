# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI taglia, divide, unisce e comprime file video tramite FFmpeg. Funziona come applicazione da terminale costruita con Textual o come GUI desktop costruita con CustomTkinter, con gli stessi quattro strumenti in entrambe: Clipper, Splitter, Merger e Compressor.

[English](README.md) · [Español](README_ES.md) · [Deutsch](README_DE.md) · [Français](README_FR.md) · **Italiano** · [简体中文](README_ZH.md)

> In precedenza Video-Slice-TUI. Video-Compressor-TUI è stato unito a questa suite nella versione 0.2.0 e il suo repository è archiviato; la compressione e la conversione in batch vivono ora qui.

![Schermata dell'Hub](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## Download

Gli eseguibili precompilati sono allegati a ogni versione nella [pagina delle Releases](https://github.com/marodriguezd/VideoSuite-TUI/releases): `VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` e `VideoSuite-linux-x64`. Non serve installare Python.

FFmpeg non è incluso negli eseguibili. VideoSuite usa `ffmpeg` e `ffprobe` di sistema, quindi installa FFmpeg (vedi Requisiti) e assicurati che entrambi siano nel `PATH`. L'applicazione lo controlla all'avvio e ti avvisa se mancano.

## Requisiti

- Python 3.14 o successivo (solo per l'esecuzione dai sorgenti)
- FFmpeg, installato e nel `PATH`:
  - Windows: [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Installazione

Clona il repository e avvia il launcher. Al primo avvio crea `.venv` e installa le dipendenze Python.

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

Per preparare l'ambiente a mano, esegui `uv sync` (uv crea `.venv` da `uv.lock`).

## Uso

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # GUI desktop

python src/main.py                       # TUI
python src/main.py --gui                 # GUI desktop
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| Opzione | Descrizione |
|---------|-------------|
| `--gui`, `-g` | Avvia la GUI invece della TUI |
| `--tool <nome>` | Apre uno strumento preciso: `clipper`, `splitter`, `merger` o `compressor` |
| `--video <percorso>` | Precarica un file video (usato con clipper e splitter) |

Entrambe le interfacce aprono i selettori di file e cartelle nativi del sistema. Nella TUI, se Tkinter o un display desktop non sono disponibili, il selettore chiede un percorso incollato. Su Linux, installa Tkinter per le finestre di dialogo native (`python3-tk` su Debian/Ubuntu, `python3-tkinter` su Fedora, `tk` su Arch Linux).

| Tasto | Azione |
|-------|--------|
| `Tab` | Scorrere i controlli |
| `q` / `Esc` | Uscire dall'applicazione (Esc chiude prima una finestra di dialogo aperta) |
| Mouse | Clic completo su tutti i pulsanti e le schede |

### Lingue dell'interfaccia

La TUI, la GUI desktop e la CLI parlano English, Español, Deutsch, Français, Italiano e 简体中文. La lingua proviene dalla preferenza salvata `language` e, in sua assenza, dalle impostazioni regionali del sistema. Imposta `VIDEOSUITE_LANG` con un codice di lingua (`en`, `es`, `de`, `fr`, `it`, `zh`) per forzarne una, oppure scegli la lingua nell'Hub di una delle due interfacce; la modifica si applica al prossimo avvio dell'applicazione.

## Strumenti

### Hub

L'Hub conserva il video condiviso e la cartella di esportazione condivisa. Clipper e Splitter leggono entrambi dall'Hub, quindi una sola selezione alimenta i due strumenti. Merger e Compressor mantengono le proprie code di file e dall'Hub prendono solo la cartella di esportazione.

### Clipper

Definisci intervalli di tempo in un elenco ed esporta ciascuno come file separato. Gli intervalli si possono tagliare con la copia del flusso, veloce e senza ricodifica, o con ricodifica per tagli precisi al fotogramma.

![Strumento Clipper](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

Divide un video in parti di uguale durata (un intervallo in MM:SS o HH:MM:SS) o in un numero obiettivo di parti. Le parti vengono generate come un elenco di intervalli ed esportate come gli intervalli di Clipper.

![Strumento Splitter](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

Metti in coda più file video, ordinali e uniscili in un unico file con il demuxer concat di FFmpeg. La coda appartiene al Merger: cambiare o svuotare il video condiviso dell'Hub non la tocca.

![Strumento Merger](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

Comprime o converte in batch una coda di file. Aggiungi file o una cartella (sottocartelle facoltative), scegli un formato di uscita (MP4, MKV, MOV o WEBM), un profilo di qualità (CRF 19, 23, 26 o 30), un preset di codifica e un suffisso per il nome del file (`_compressed` per impostazione predefinita), poi avvia il batch con l'avanzamento in tempo reale per file. Come il Merger, il Compressor mantiene la propria coda dentro la sua scheda.

![Strumento Compressor](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### Interfaccia grafica desktop

La stessa suite come applicazione desktop (CustomTkinter):

![Schermata dell'Hub (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![Strumento Clipper (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![Strumento Splitter (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![Strumento Merger (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![Strumento Compressor (GUI)](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## Test

Un solo comando verifica tutto: `./gauntlet.sh` esegue il controllo di formato di ruff, il lint di ruff, i test guardrail e la suite completa, e la CI esegue esattamente quel comando su ogni pull request. Ultima esecuzione verificata (Python 3.14, Linux, sotto Xvfb): 221 superati, 13 saltati.

```bash
./gauntlet.sh
```

La suite copre l'analisi dei tempi, la pulizia dei percorsi e la costruzione dei comandi FFmpeg (unitari), le operazioni FFmpeg su file reali (integrazione) e gli argomenti della CLI e le importazioni (E2E). Alcuni test di integrazione usano un file video reale: imposta `TEST_VIDEO_PATH` con uno di essi per attivarli.

## Struttura del progetto

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Punto di ingresso unico
│   ├── logic/               # Logica centrale di elaborazione
│   │   ├── time_utils.py    # Analisi e formattazione dei tempi
│   │   ├── ffmpeg_utils.py  # Esecutori di processi FFmpeg
│   │   ├── ffmpeg_builder.py # Costruzione dei comandi FFmpeg
│   │   ├── input_parsing.py # Pulizia dei percorsi incollati
│   │   ├── output_utils.py  # Convalida dei percorsi di uscita
│   │   ├── split_utils.py   # Generazione degli intervalli di divisione
│   │   └── models.py        # Modelli di dominio
│   ├── i18n/                # Cataloghi dell'interfaccia: en, es, de, fr, it, zh
│   └── ui/                  # Interfacce
│       ├── app.py           # Applicazione Textual
│       ├── screens/         # Schermate TUI (hub + i quattro strumenti)
│       ├── components/      # Componenti TUI condivisi e schermate di base
│       ├── gui/             # GUI CustomTkinter (hub + i quattro strumenti)
│       └── preferences.py   # Preferenze dell'interfaccia salvate
├── tests/                   # Test unitari, di integrazione, E2E e guardrail
├── packaging/               # Script di costruzione PyInstaller e note di versione
├── gauntlet.sh              # L'unico comando di verifica
├── AGENTS.md                # Regole della casa e contratto del gauntlet
├── arranque.sh              # Launcher (crea .venv al primo avvio)
├── uv.lock                  # Dipendenze bloccate (uv)
└── pytest.ini               # Configurazione di pytest
```

## Licenza

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

Questo progetto è pubblicato sotto la GNU General Public License v3.0 (GPL-3.0-only). Vedi il file [LICENSE](LICENSE) per i dettagli.

---

*Creato da [marodriguezd](https://github.com/marodriguezd)*
