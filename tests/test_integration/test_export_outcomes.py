"""Export outcome reporting (audit 2026-12-14, high #1 and #2).

Clipper/Splitter must count FFmpeg failures and say so instead of
announcing total success; the Merger queue is independent of the Hub's
shared video path and must survive it being set or cleared.
"""

import pytest

import i18n as i18n_module
import ui.screens.clipper_screen as clipper_mod
import ui.screens.splitter_screen as splitter_mod
from logic.models import Range
from ui import VideoSliceApp
from ui.screens import ClipperScreen, HubScreen, MergerScreen, SplitterScreen


@pytest.fixture(autouse=True)
def _english():
    i18n_module.set_locale("en")
    yield
    i18n_module.set_locale(None)


def _fake_ffmpeg(result):
    async def fake(cmd, log_callback, idx, out_path):
        return result

    return fake


async def _run_export(screen_cls, module, tmp_path, monkeypatch, result):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"fake")
    monkeypatch.setattr(module, "run_ffmpeg", _fake_ffmpeg(result))
    app = VideoSliceApp()
    async with app.run_test() as pilot:
        screen = app.query_one(screen_cls)
        messages = []
        original_show_status = screen.show_status
        screen.show_status = lambda msg, style="": (
            messages.append(msg),
            original_show_status(msg, style),
        )
        screen.video_path = str(video)
        screen._ranges = [Range(0.0, 5.0, 1), Range(5.0, 9.0, 2)]
        screen.export_clips()
        await app.workers.wait_for_complete()
        await pilot.pause()
        return "\n".join(messages)


class TestClipperSplitterOutcomes:
    async def test_clipper_reports_failures(self, tmp_path, monkeypatch):
        status = await _run_export(
            ClipperScreen, clipper_mod, tmp_path, monkeypatch, result=False
        )
        assert "finished with errors" in status
        assert "0/2" in status

    async def test_clipper_reports_success(self, tmp_path, monkeypatch):
        status = await _run_export(
            ClipperScreen, clipper_mod, tmp_path, monkeypatch, result=True
        )
        assert "Export complete" in status
        assert "2/2" in status

    async def test_splitter_reports_failures(self, tmp_path, monkeypatch):
        status = await _run_export(
            SplitterScreen, splitter_mod, tmp_path, monkeypatch, result=False
        )
        assert "finished with errors" in status
        assert "0/2" in status


class TestMergerQueueIndependence:
    async def test_shared_path_neither_adds_nor_clears(self, tmp_path):
        first = tmp_path / "a.mp4"
        second = tmp_path / "b.mp4"
        third = tmp_path / "c.mp4"
        for f in (first, second, third):
            f.write_bytes(b"fake")
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            hub = app.query_one(HubScreen)
            merger = app.query_one(MergerScreen)
            merger.add_videos([str(first), str(second)])
            await pilot.pause()

            hub.shared_video_path = str(third)
            await pilot.pause()
            assert merger._videos == [str(first), str(second)]

            hub.shared_video_path = ""
            await pilot.pause()
            assert merger._videos == [str(first), str(second)]
