"""show_status timer governance (audit 2026-12-14, high #4).

One governed timer per screen: a new message cancels the previous
countdown, so an old timer never erases a newer message; error
messages are sticky (no timer at all).

The waits poll with generous deadlines instead of fixed sleeps: on a
heavily loaded machine a bare ``pilot.pause()`` can time out waiting
for the message pump, which says nothing about the timer logic.
"""

import asyncio

from ui import VideoSliceApp
from ui.screens import ClipperScreen


def _status_text(screen) -> str:
    return str(screen.status_bar.render())


async def _pump(seconds: float) -> None:
    """Let the app's event loop run for ``seconds`` of wall time."""
    deadline = asyncio.get_running_loop().time() + seconds
    while asyncio.get_running_loop().time() < deadline:
        await asyncio.sleep(0.05)


async def _wait_until(predicate, timeout: float = 30.0) -> None:
    deadline = asyncio.get_running_loop().time() + timeout
    while asyncio.get_running_loop().time() < deadline:
        if predicate():
            return
        await asyncio.sleep(0.05)
    assert predicate()


class TestShowStatusTimer:
    async def test_new_message_survives_the_old_timer(self):
        app = VideoSliceApp()
        async with app.run_test():
            screen = app.query_one(ClipperScreen)
            screen.show_status("first", duration=0.3)
            screen.show_status("second", duration=30.0)
            await _pump(1.0)
            assert _status_text(screen) == "second"

    async def test_timer_clears_when_it_expires(self):
        app = VideoSliceApp()
        async with app.run_test():
            screen = app.query_one(ClipperScreen)
            screen.show_status("temp", duration=0.3)
            assert _status_text(screen) == "temp"
            await _wait_until(lambda: _status_text(screen) == "")

    async def test_error_is_sticky(self):
        app = VideoSliceApp()
        async with app.run_test():
            screen = app.query_one(ClipperScreen)
            screen.show_status("boom", "error", duration=0.3)
            await _pump(1.0)
            assert _status_text(screen) == "boom"

    async def test_message_after_error_clears_normally(self):
        app = VideoSliceApp()
        async with app.run_test():
            screen = app.query_one(ClipperScreen)
            screen.show_status("boom", "error")
            screen.show_status("fresh", duration=0.3)
            await _wait_until(lambda: _status_text(screen) == "")
