"""show_status timer governance (audit 2026-12-14, high #4).

One governed timer per screen: a new message cancels the previous
countdown, so an old timer never erases a newer message; error
messages are sticky (no timer at all).
"""

import asyncio

from ui import VideoSliceApp
from ui.screens import ClipperScreen


def _status_text(screen) -> str:
    return str(screen.status_bar.render())


class TestShowStatusTimer:
    async def test_new_message_survives_the_old_timer(self):
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            screen = app.query_one(ClipperScreen)
            screen.show_status("first", duration=0.2)
            screen.show_status("second", duration=30.0)
            await asyncio.sleep(0.5)
            await pilot.pause()
            assert _status_text(screen) == "second"

    async def test_timer_clears_when_it_expires(self):
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            screen = app.query_one(ClipperScreen)
            screen.show_status("temp", duration=0.2)
            assert _status_text(screen) == "temp"
            await asyncio.sleep(0.5)
            await pilot.pause()
            assert _status_text(screen) == ""

    async def test_error_is_sticky(self):
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            screen = app.query_one(ClipperScreen)
            screen.show_status("boom", "error", duration=0.2)
            await asyncio.sleep(0.5)
            await pilot.pause()
            assert _status_text(screen) == "boom"

    async def test_message_after_error_clears_normally(self):
        app = VideoSliceApp()
        async with app.run_test() as pilot:
            screen = app.query_one(ClipperScreen)
            screen.show_status("boom", "error")
            screen.show_status("fresh", duration=0.2)
            await asyncio.sleep(0.5)
            await pilot.pause()
            assert _status_text(screen) == ""
