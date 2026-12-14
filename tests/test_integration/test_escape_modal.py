"""Escape inside the PathPrompt modal (audit 2026-12-14, high #5).

The modal owns Escape and treats it as Cancel; the App-level
escape-to-quit binding only applies when no modal is open.
"""

from ui import VideoSliceApp
from ui.components.path_prompt import PathPrompt


class TestEscapeInPathPrompt:
    async def test_escape_cancels_dialog_and_app_survives(self):
        results = []
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            app.push_screen(PathPrompt("Pick a file"), results.append)
            await pilot.pause()
            assert isinstance(app.screen, PathPrompt)

            await pilot.press("escape")
            await pilot.pause()

            assert app.is_running
            assert not isinstance(app.screen, PathPrompt)
            assert len(app.screen_stack) == 1
            assert results == [None]

    async def test_escape_cancels_multi_dialog_too(self):
        results = []
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            app.push_screen(PathPrompt("Pick files", multi=True), results.append)
            await pilot.pause()
            await pilot.press("escape")
            await pilot.pause()
            assert app.is_running
            assert not isinstance(app.screen, PathPrompt)
            assert results == [None]

    async def test_escape_on_hub_still_quits(self):
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            assert len(app.screen_stack) == 1
            await pilot.press("escape")
            await pilot.pause()
            assert not app.is_running
