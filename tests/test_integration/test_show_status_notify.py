"""show_status delegates to Textual notifications (fineness D1).

The hand-rolled status bar this replaces had a timer-governance bug
class (audit 2026-12-14, high #4: an old countdown could erase a
newer message). Notifications have no shared surface to erase, so
the contract is now the mapping itself: every show_status call posts
exactly one notification, with the severity and timeout its style
promises — errors effectively sticky, results long enough to read.
"""

from ui import VideoSliceApp
from ui.screens import ClipperScreen


def _record(app) -> list:
    calls = []
    app.notify = lambda message, **kwargs: calls.append((message, kwargs))
    return calls


class TestShowStatusNotify:
    async def test_plain_message_posts_information_notification(self):
        app = VideoSliceApp()
        async with app.run_test():
            calls = _record(app)
            screen = app.query_one(ClipperScreen)
            screen.show_status("hello")
            assert len(calls) == 1
            message, kwargs = calls[0]
            assert message == "hello"
            assert kwargs["severity"] == "information"
            assert kwargs["timeout"] >= 10.0

    async def test_error_is_sticky(self):
        app = VideoSliceApp()
        async with app.run_test():
            calls = _record(app)
            screen = app.query_one(ClipperScreen)
            screen.show_status("boom", "error", duration=0.3)
            _, kwargs = calls[0]
            assert kwargs["severity"] == "error"
            assert kwargs["timeout"] >= 86400.0

    async def test_warning_and_success_mapping(self):
        app = VideoSliceApp()
        async with app.run_test():
            calls = _record(app)
            screen = app.query_one(ClipperScreen)
            screen.show_status("careful", "warning")
            screen.show_status("done", "success")
            assert calls[0][1]["severity"] == "warning"
            assert calls[0][1]["timeout"] >= 15.0
            assert calls[1][1]["severity"] == "information"
            assert calls[1][1]["timeout"] >= 20.0

    async def test_new_message_never_erases_the_previous_one(self):
        """The high-#4 regression, restated: both messages survive."""
        app = VideoSliceApp()
        async with app.run_test():
            calls = _record(app)
            screen = app.query_one(ClipperScreen)
            screen.show_status("first", duration=0.3)
            screen.show_status("second", duration=30.0)
            assert [message for message, _ in calls] == ["first", "second"]
