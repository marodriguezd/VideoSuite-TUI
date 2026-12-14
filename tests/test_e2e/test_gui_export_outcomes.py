"""GUI export outcome reporting (audit 2026-12-14, high #1).

Clipper/Splitter/Merger must show the error dialog when FFmpeg fails
instead of the unconditional success dialog. Mirrors the Compressor
pattern: the worker aggregates counts, the finish handler picks the
dialog.
"""

import asyncio
from types import SimpleNamespace
from unittest.mock import MagicMock

import customtkinter as ctk
import pytest

import i18n as i18n_module
import src.ui.gui.screens.clipper as clipper_mod
import src.ui.gui.screens.merger as merger_mod
import src.ui.gui.screens.splitter as splitter_mod
from logic.models import Range
from src.ui.gui.screens.clipper import ClipperGUI
from src.ui.gui.screens.merger import MergerGUI
from src.ui.gui.screens.splitter import SplitterGUI


class MockApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.shared_state = {"video_path": "", "export_path": ""}


@pytest.fixture
def mock_app():
    app = MockApp()
    yield app
    app.destroy()


@pytest.fixture(autouse=True)
def _english():
    i18n_module.set_locale("en")
    yield
    i18n_module.set_locale(None)


def _fake_ffmpeg(result):
    async def fake(cmd, log_callback, idx, out_path):
        return result

    return fake


def _fake_messagebox(monkeypatch, module):
    box = SimpleNamespace(
        showinfo=MagicMock(), showwarning=MagicMock(), showerror=MagicMock()
    )
    monkeypatch.setattr(module, "messagebox", box)
    return box


def _run(screen, coro):
    asyncio.run(coro)
    screen._on_processing_finished()


class TestGuiClipperOutcomes:
    def test_failure_shows_warning_not_success(self, mock_app, monkeypatch, tmp_path):
        box = _fake_messagebox(monkeypatch, clipper_mod)
        monkeypatch.setattr(clipper_mod, "run_ffmpeg", _fake_ffmpeg(False))
        screen = ClipperGUI(mock_app, mock_app.shared_state)
        screen.ranges = [Range(0.0, 5.0, 1), Range(5.0, 9.0, 2)]
        _run(
            screen,
            screen._process_async(str(tmp_path / "v.mp4"), str(tmp_path)),
        )
        box.showwarning.assert_called_once()
        box.showinfo.assert_not_called()
        body = box.showwarning.call_args[0][1]
        assert "0/2" in body and "2 failed" in body

    def test_success_shows_info(self, mock_app, monkeypatch, tmp_path):
        box = _fake_messagebox(monkeypatch, clipper_mod)
        monkeypatch.setattr(clipper_mod, "run_ffmpeg", _fake_ffmpeg(True))
        screen = ClipperGUI(mock_app, mock_app.shared_state)
        screen.ranges = [Range(0.0, 5.0, 1)]
        _run(
            screen,
            screen._process_async(str(tmp_path / "v.mp4"), str(tmp_path)),
        )
        box.showinfo.assert_called_once()
        box.showwarning.assert_not_called()


class TestGuiSplitterOutcomes:
    def test_failure_shows_warning_not_success(self, mock_app, monkeypatch, tmp_path):
        box = _fake_messagebox(monkeypatch, splitter_mod)
        monkeypatch.setattr(splitter_mod, "run_ffmpeg", _fake_ffmpeg(False))
        screen = SplitterGUI(mock_app, mock_app.shared_state)
        screen.ranges = [Range(0.0, 5.0, 1)]
        _run(
            screen,
            screen._process_async(str(tmp_path / "v.mp4"), str(tmp_path)),
        )
        box.showwarning.assert_called_once()
        box.showinfo.assert_not_called()


class TestGuiMergerOutcomes:
    def test_failure_shows_error_not_success(self, mock_app, monkeypatch, tmp_path):
        box = _fake_messagebox(monkeypatch, merger_mod)
        monkeypatch.setattr(merger_mod, "run_ffmpeg", _fake_ffmpeg(False))
        screen = MergerGUI(mock_app, mock_app.shared_state)
        screen.media_list = [str(tmp_path / "a.mp4"), str(tmp_path / "b.mp4")]
        _run(screen, screen._process_async(str(tmp_path / "out.mp4")))
        box.showerror.assert_called_once()
        box.showinfo.assert_not_called()

    def test_success_shows_info(self, mock_app, monkeypatch, tmp_path):
        box = _fake_messagebox(monkeypatch, merger_mod)
        monkeypatch.setattr(merger_mod, "run_ffmpeg", _fake_ffmpeg(True))
        screen = MergerGUI(mock_app, mock_app.shared_state)
        screen.media_list = [str(tmp_path / "a.mp4")]
        _run(screen, screen._process_async(str(tmp_path / "out.mp4")))
        box.showinfo.assert_called_once()
        box.showerror.assert_not_called()
