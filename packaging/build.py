#!/usr/bin/env python3
"""Build the standalone VideoSuite executable with PyInstaller.

Produces a single-file, console-mode executable in ``dist/`` named
``VideoSuite`` (``VideoSuite.exe`` on Windows) containing the TUI, the
desktop GUI and the CLI in one binary.

FFmpeg is deliberately NOT bundled: the suite drives the system
``ffmpeg``/``ffprobe`` (checked at startup, with a clear message when
missing), so the release notes declare it as a requirement instead of
hiding a large third-party binary inside the download.

Usage:  python packaging/build.py
"""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent


def _icon_args() -> list[str]:
    """The app icon for this platform, generated from ``icon.svg``.

    Windows embeds the .ico, macOS the .icns; on Linux PyInstaller
    accepts the PNG (the ELF carries no icon there — desktop launchers
    use the same PNG). Without this the executables ship with
    PyInstaller's default icon.
    """
    if sys.platform.startswith("win"):
        name = "icon.ico"
    elif sys.platform == "darwin":
        name = "icon.icns"
    else:
        name = "icon.png"
    icon = HERE / name
    return [f"--icon={icon}"] if icon.exists() else []


def _gui_theme_data() -> list[str]:
    """Bundle the GUI's Verdigris theme JSON inside the ``ui.gui`` package."""
    source = ROOT / "src" / "ui" / "gui" / "verdigris_theme.json"
    return ["--add-data", f"{source}{os.pathsep}ui/gui"]


def main() -> int:
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--name",
        "VideoSuite",
        *_icon_args(),
        "--paths",
        str(ROOT / "src"),
        "--collect-all",
        "customtkinter",
        "--collect-all",
        "textual",
        *_gui_theme_data(),
        str(ROOT / "src" / "main.py"),
    ]
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=ROOT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
