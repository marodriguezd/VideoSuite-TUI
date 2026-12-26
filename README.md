# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI cuts, splits, merges and compresses video files through FFmpeg. It runs as a terminal app built on Textual, or as a desktop GUI built on CustomTkinter, with the same four tools in both: Clipper, Splitter, Merger and Compressor.

**English** · [Español](README_ES.md) · [Deutsch](README_DE.md) · [Français](README_FR.md) · [Italiano](README_IT.md) · [简体中文](README_ZH.md)

> Formerly Video-Slice-TUI. Video-Compressor-TUI was merged into this suite in the 0.2.0 release and its repository is archived; batch compression and conversion live here now.

![Hub Screen](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## Download

Pre-built executables are attached to each release on the [Releases page](https://github.com/marodriguezd/VideoSuite-TUI/releases): `VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` and `VideoSuite-linux-x64`. No Python installation is needed.

FFmpeg is not included in the executables. VideoSuite drives the system `ffmpeg` and `ffprobe`, so install FFmpeg (see Prerequisites) and make sure both are on your `PATH`. The app checks at startup and tells you if they are missing.

## Prerequisites

- Python 3.14 or newer (only for running from source)
- FFmpeg, installed and on your `PATH`:
  - Windows: [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Installation

Clone the repository and start the launcher. It creates `.venv` and installs the Python dependencies the first time it runs.

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

To set up the environment manually instead, run `uv sync` (uv creates `.venv` from `uv.lock`).

## Usage

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # Desktop GUI

python src/main.py                       # TUI
python src/main.py --gui                 # Desktop GUI
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| Flag | Description |
|------|-------------|
| `--gui`, `-g` | Launch the GUI instead of the TUI |
| `--tool <name>` | Open a specific tool: `clipper`, `splitter`, `merger` or `compressor` |
| `--video <path>` | Pre-load a video file (used with clipper and splitter) |

Both interfaces open native file and folder pickers. In the TUI, if Tkinter or a desktop display is unavailable, the picker falls back to asking for a pasted path. On Linux, install Tkinter for the native dialogs (`python3-tk` on Debian/Ubuntu, `python3-tkinter` on Fedora, `tk` on Arch Linux).

| Key | Action |
|-----|--------|
| `Tab` | Cycle through controls |
| `q` / `Esc` | Quit the application (Esc closes an open dialog first) |
| Mouse | Full click support for all buttons and tabs |

### Interface languages

The TUI, the desktop GUI and the CLI speak English, Español, Deutsch, Français, Italiano and 简体中文. The language comes from the saved `language` preference, falling back to the system locale. Set `VIDEOSUITE_LANG` to a locale code (`en`, `es`, `de`, `fr`, `it`, `zh`) to force one, or pick the language in the Hub of either interface; a change there applies the next time the app starts.

## Tools

### Hub

The Hub holds the shared video and the shared export folder. Clipper and Splitter read both from the Hub, so one selection feeds both tools. Merger and Compressor keep their own file queues and only take the export folder from the Hub.

### Clipper

Define time ranges in a list and export each one as its own file. Ranges can be cut with stream copy, which is fast and does not re-encode, or with re-encoding for frame-accurate cuts.

![Clipper Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

Split one video into chunks of equal length (an interval in MM:SS or HH:MM:SS) or into a target number of chunks. The chunks are generated as a range list and exported like Clipper ranges.

![Splitter Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

Queue several video files, order them, and merge them into a single file with FFmpeg's concat demuxer. The queue belongs to the Merger: changing or clearing the Hub's shared video does not touch it.

![Merger Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

Batch-compress or convert a queue of files. Add files or a folder (subfolders optional), pick an output format (MP4, MKV, MOV or WEBM), a quality profile (CRF 19, 23, 26 or 30), an encoding preset and a filename suffix (`_compressed` by default), then run the batch with live progress per file. Like the Merger, the Compressor keeps its own queue inside its tab.

![Compressor Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### Desktop GUI

The same suite as a desktop GUI (CustomTkinter):

![GUI Hub Screen](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![GUI Clipper Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![GUI Splitter Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![GUI Merger Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![GUI Compressor Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## Testing

One command verifies everything: `./gauntlet.sh` runs the ruff format check, ruff lint, the guardrail tests and the full test suite, and CI runs exactly that command on every pull request. Last verified run (Python 3.14, Linux, under Xvfb): 221 passed, 13 skipped.

```bash
./gauntlet.sh
```

The suite covers time parsing, path cleaning and FFmpeg command building (unit), FFmpeg operations against real files (integration), and CLI arguments and imports (E2E). Some integration tests use a real video file: set `TEST_VIDEO_PATH` to one to enable them.

## Project Structure

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Unified entry point
│   ├── logic/               # Core processing logic
│   │   ├── time_utils.py    # Time parsing and formatting
│   │   ├── ffmpeg_utils.py  # FFmpeg process runners
│   │   ├── ffmpeg_builder.py # FFmpeg command building
│   │   ├── input_parsing.py # Pasted-path cleaning
│   │   ├── output_utils.py  # Output path validation
│   │   ├── split_utils.py   # Split range generation
│   │   └── models.py        # Domain models
│   ├── i18n/                # UI catalogs: en, es, de, fr, it, zh
│   └── ui/                  # Interfaces
│       ├── app.py           # Textual app
│       ├── screens/         # TUI screens (hub + the four tools)
│       ├── components/      # Shared TUI components and base screens
│       ├── gui/             # CustomTkinter GUI (hub + the four tools)
│       └── preferences.py   # Saved UI preferences
├── tests/                   # Unit, integration, E2E and guardrail tests
├── packaging/               # PyInstaller build script and release notes
├── gauntlet.sh              # The one verification command
├── AGENTS.md                # House rules and the gauntlet contract
├── arranque.sh              # Launcher (creates .venv on first run)
├── uv.lock                  # Locked dependencies (uv)
└── pytest.ini               # Pytest configuration
```

## License

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

This project is licensed under the GNU General Public License v3.0 (GPL-3.0-only). See the [LICENSE](LICENSE) file for details.

---

*Created by [marodriguezd](https://github.com/marodriguezd)*
