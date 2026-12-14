# 🎬 VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-Required-green.svg)](https://ffmpeg.org/)
[![Tests](https://img.shields.io/badge/Tests-150%20passed-green.svg)](#-testing)

**VideoSuite TUI** is a modern, high-performance video suite designed for effortless video manipulation. Built with [Textual](https://github.com/Textualize/textual) for the terminal and CustomTkinter for the desktop, it provides a suite of professional tools—Clipper, Splitter, Merger, and Compressor—powered by the robust FFmpeg engine.

> **Formerly Video-Slice-TUI.** Video-Compressor-TUI was merged into this suite in the 0.2.0 release, and its repository is being archived; batch compression/conversion now lives here.

![Hub Screen](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

---

## 🚀 Overview

Tired of complex GUI video editors or bloated software? VideoSuite TUI brings professional-grade video processing directly to your terminal — or to the mirrored desktop GUI, if you prefer. It offers a clean, keyboard-centric workflow that simplifies common tasks like extracting highlights, creating chunks for social media, or concatenating multiple clips.

## ✨ Key Features

### 🌐 Interface languages

The UI (TUI, desktop GUI and CLI) is available in **English**, **Español**, **Deutsch**, **Français**, **Italiano** and **简体中文**. The language is taken from the saved `language` preference, falling back to your system locale; set `VIDEOSUITE_LANG` to a locale code (`en`, `es`, `de`, `fr`, `it`, `zh`) to force one. You can also pick the language in the Hub of either interface; the change applies the next time the app starts.

### 🏠 Centralized Hub
Managing your project starts here. Select your main video and define your global export route. The Hub acts as the command center, propagating your settings across all tools for a seamless experience.

### ✂️ Video Clipper
Extract specific moments with precision. Define multiple time ranges, preview durations, and choose between lightning-fast "Stream Copy" or frame-accurate "Re-encoding".

![Clipper Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### 🔪 Video Splitter
Automate your content creation. Split long videos by interval (MM:SS / HH:MM:SS) or by target total chunks with a single click. Ideal for platform-specific uploads.

![Splitter Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### 🔗 Video Merger
Combine multiple video files into a single, high-quality output. Add videos to your queue, manage their order, and merge them instantly using the concat protocol.

![Merger Tool](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### 🗜️ Video Compressor
Batch-compress or convert a whole queue of files. Add files or a folder (with optional subfolders), pick an output format (MP4/MKV/MOV/WEBM), a quality profile (CRF 19/23/26/30), an encoding speed preset and a filename suffix (`_compressed` by default), and run the batch with live progress. Unlike Clipper/Splitter, which use the Hub's shared video, Compressor keeps its own file queue inside its tab; the Hub's shared export folder is honoured when set.

The Compressor tab exists in both interfaces: the TUI and the desktop GUI.

---

## 📥 Download

Pre-built executables are attached to each release on the
[Releases page](https://github.com/marodriguezd/VideoSuite-TUI/releases):
`VideoSuite-windows-x64.exe`, `VideoSuite-macos-arm64` and
`VideoSuite-linux-x64` — no Python installation needed.

**FFmpeg is not included in the executables.** VideoSuite drives the
system `ffmpeg`/`ffprobe`, so install FFmpeg (see Prerequisites below)
and make sure it is on your `PATH`; the app checks at startup and tells
you if it is missing. Prefer running from source? That route is
unchanged — see Installation below.

---

## 🛠️ Prerequisites

- **Python 3.14+**
- **FFmpeg**: Must be installed and accessible in your system's PATH.
  - **Windows**: [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - **macOS**: `brew install ffmpeg`
  - **Linux**: `sudo apt install ffmpeg`

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/marodriguezd/VideoSuite-TUI.git
   cd VideoSuite-TUI
   ```

2. **Start the app:** the launcher creates `.venv` and installs the Python dependencies the first time it runs.
   ```bash
   ./arranque.sh
   ```

   To install the environment manually, run `python3 -m venv .venv` followed by `.venv/bin/python -m pip install -r requirements.txt`.

## ⌨️ Usage

### Launch the application:
```bash
# Using the shortcut script (recommended for Linux/macOS)
./arranque.sh          # Launches TUI
./arranque.sh --gui    # Launches GUI

# Full application with all tools
python src/main.py         # Default (TUI)
python src/main.py --gui   # GUI mode

# Launch directly to a specific tool
python src/main.py --tool clipper --video "C:\path\to\video.mp4"
python src/main.py --gui --tool splitter --video "C:\path\to\video.mp4"
```

The TUI and desktop GUI both open native file and folder pickers. The TUI falls back to asking for a pasted path if Tkinter or a desktop display is unavailable. On Linux, install Tkinter for native dialogs (`python3-tkinter` on Fedora, `python3-tk` on Debian/Ubuntu, or `tk` on Arch Linux).

### CLI Arguments:
| Flag | Description |
|------|-------------|
| `--gui`, `-g` | Launch the **GUI** version instead of TUI |
| `--tool <name>` | Launch specific tool: `clipper`, `splitter`, `merger`, or `compressor` |
| `--video <path>` | Pre-load a video file (used with clipper/splitter) |

### Keyboard Shortcuts
| Key | Action |
|-----|--------|
| `Tab` | Cycle through controls |
| `q` / `Esc` | Quit Application |
| `Mouse` | Full click support for all buttons and tabs |

---

## 🧪 Testing

The project includes a test suite covering unit, integration, E2E, and guardrail scenarios. Verification is one command — `./gauntlet.sh` (ruff format check, ruff lint, guardrail tests, full suite) — and CI runs exactly that command on every pull request. Last verified run (Python 3.14, Linux, under Xvfb): **150 passed, 12 skipped**. In a headless run without `$DISPLAY`, the 8 GUI scroll tests error out at window creation (they pass with a display); the gauntlet runs the suite under `xvfb-run` automatically when no display is present.

### Run all tests:
```bash
# Set video path for integration tests (Windows)
set TEST_VIDEO_PATH=C:\Users\marod\Videos\2025-12-17 00-00-10.mp4

# One command verifies everything: format, lint, guardrails and the
# full test suite (under xvfb when headless)
./gauntlet.sh
```

### Test Coverage:
- **Unit tests**: Time parsing, path cleaning, command building, models
- **Integration tests**: FFmpeg operations with real video files
- **E2E tests**: CLI arguments, syntax verification, imports

---

## 🏛️ Project Structure

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # Unified entry point
│   ├── logic/               # Core processing logic
│   │   ├── __init__.py      # Module exports
│   │   ├── time_utils.py    # Time parsing/formatting
│   │   ├── ffmpeg_utils.py  # FFmpeg wrappers
│   │   ├── ffmpeg_builder.py # FFmpeg command building
│   │   ├── input_parsing.py # Path cleaning utilities
│   │   ├── output_utils.py  # Output path utilities
│   │   ├── split_utils.py   # Split range generation
│   │   └── models.py        # Domain models
│   └── ui/                  # Terminal interface
│       ├── app.py           # Main App class
│       ├── screens/         # TUI tool screens (hub, clipper, splitter, merger, compressor)
│       ├── gui/             # Desktop GUI screens (same five tools)
│       └── components/      # Reusable UI components
├── tests/                   # Test suite
│   ├── test_logic/          # Unit tests
│   ├── test_integration/    # Integration tests
│   └── test_e2e/            # End-to-end tests
├── requirements.txt         # Dependencies
└── pytest.ini               # Pytest configuration
```

## 📄 License

This project is licensed under the **GNU General Public License v3.0** (GPL-3.0-only). See the [LICENSE](LICENSE) file for details.

---

*Created by [marodriguezd](https://github.com/marodriguezd)*
