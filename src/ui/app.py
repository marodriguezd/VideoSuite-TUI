"""VideoSuite TUI main application."""

import shutil

from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

from i18n import init_locale, t
from ui.screens import HubScreen
from ui.theme import VERDIGRIS_THEME


def check_ffmpeg_available() -> tuple[bool, str]:
    """Check if ffmpeg and ffprobe are available on the system."""
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")

    if not ffmpeg:
        return False, t("app.ffmpeg_not_found")
    if not ffprobe:
        return False, t("app.ffprobe_not_found")
    return True, ""


class VideoSliceApp(App):
    """Main application class for VideoSuite TUI."""

    TITLE = "VideoSuite TUI"

    CSS = """
    Screen {
        align: center middle;
    }
    """

    BINDINGS = [
        ("q", "quit", t("app.quit")),
        ("escape", "quit", t("app.quit")),
    ]

    def __init__(self, start_tab: str = None, video_path: str = None, **kwargs):
        init_locale()
        super().__init__(**kwargs)
        self.register_theme(VERDIGRIS_THEME)
        self.theme = "verdigris"
        self.start_tab = start_tab
        self.start_video_path = video_path

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield HubScreen()
        yield Footer()

    async def on_mount(self) -> None:
        available, error = check_ffmpeg_available()
        if not available:
            self.notify(
                t("app.ffmpeg_warning", error=error),
                severity="error",
                timeout=20,
            )

        hub = self.query_one(HubScreen)
        if self.start_video_path:
            hub.shared_video_path = self.start_video_path
        if self.start_tab:
            hub.active_tab_id = self.start_tab
