"""Base screen class for Video Slice TUI screens."""

import os

from textual import work
from textual.app import ComposeResult
from textual.containers import Container
from textual.reactive import reactive
from textual.widgets import (
    Static,
)

from i18n import t
from logic import (
    build_cut_command,
    clean_video_path,
    ensure_output_dir_verbose,
    format_hhmmss,
    generate_clip_filename,
    get_output_directory,
    get_video_duration,
    run_ffmpeg,
    validate_output_path,
)


class RangeExportMixin:
    """Shared range-export engine for the TUI Clipper and Splitter.

    Both tools cut the loaded video into ``self._ranges`` with
    build_cut_command and report the aggregate verdict the same way;
    they differ only in the output folder name and the empty-queue
    message, which each screen sets as class attributes. (This body
    used to exist twice, once per screen.)
    """

    output_folder_name: str = ""
    empty_ranges_key: str = ""

    def _get_output_directory(self) -> str:
        return get_output_directory(
            self._custom_output_path, self.video_path, self.output_folder_name
        )

    @work
    async def export_clips(self):
        if not self.video_path:
            self.show_status(f"⚠️ {t('common.no_video_loaded')}", "warning")
            return

        video_path = clean_video_path(self.video_path)

        if not os.path.exists(video_path):
            self.show_status(f"❌ {t('common.file_not_found_export')}", "error")
            return

        if not self._ranges:
            self.show_status(f"⚠️ {t(self.empty_ranges_key)}", "warning")
            return

        out_dir = self._get_output_directory()

        valid, error_msg = validate_output_path(out_dir)
        if not valid:
            self.show_status(f"❌ {error_msg}", "error")
            return

        success, error_msg = ensure_output_dir_verbose(out_dir)
        if not success:
            self.show_status(
                f"❌ {t('common.could_not_create_output_dir', error=error_msg)}",
                "error",
            )
            return

        use_reencode = self.reencode_cb.value
        total = len(self._ranges)

        self.progress_bar.display = True
        self.progress_bar.update(total=total, progress=0)
        self.progress_label.update(
            f"🔄 {t('common.exporting_progress', completed=0, total=total)}"
        )

        self.show_status(
            f"🚀 {t('common.starting_export', total=total, out_dir=out_dir)}",
            "success",
        )

        completed = 0
        failed = 0
        extension = os.path.splitext(video_path)[1] or ".mp4"
        for r in self._ranges:
            out_name = generate_clip_filename(
                r.idx,
                r.start,
                r.end,
                format_hhmmss(r.start),
                format_hhmmss(r.end),
                extension=extension,
            ).replace(":", "-")
            out_path = os.path.join(out_dir, out_name)
            duration = r.end - r.start

            cmd = build_cut_command(
                video_path, r.start, duration, out_path, use_reencode
            )

            success = await run_ffmpeg(cmd, lambda text: None, r.idx, out_path)
            if success:
                completed += 1
            else:
                failed += 1

            self.progress_bar.update(progress=completed + failed)
            self.progress_label.update(
                "🔄 "
                + t(
                    "common.exporting_progress",
                    completed=completed + failed,
                    total=total,
                )
            )

        self.progress_bar.display = False
        self.progress_label.update("")

        if failed == 0:
            self.show_status(
                "✅ "
                + t(
                    "common.export_complete",
                    completed=completed,
                    total=total,
                    out_dir=out_dir,
                ),
                "success",
            )
        else:
            self.show_status(
                ("⚠️ " if completed else "❌ ")
                + t(
                    "common.export_finished_with_errors",
                    completed=completed,
                    total=total,
                    failed=failed,
                    out_dir=out_dir,
                ),
                "warning" if completed else "error",
            )


class ScreenBase(Container):
    """Base class for all tool screens with shared functionality."""

    video_path = reactive("", always_update=True)
    _video_duration = reactive(None)
    _load_generation = 0  # Token to prevent stale results from older async calls

    def watch_video_path(self, new_path: str) -> None:
        """Called when video_path changes."""
        if new_path:
            self.run_worker(self.load_video_info())

    CSS = """
    Screen {
        align: center middle;
    }
    .screen-container {
        width: 100%;
        height: 100%;
        padding: 2;
    }
    .screen-title {
        dock: top;
        text-align: center;
        text-style: bold;
        margin: 1 0;
        padding: 1;
        background: $boost;
        color: $accent;
        border: double $accent;
    }
    .section-header {
        text-style: bold;
        margin: 1 0;
        color: $accent;
    }
    .control-row {
        height: auto;
        margin: 1 0;
        layout: horizontal;
        align: center middle;
    }
    .control-row > Button {
        width: auto;
        min-width: 16;
    }
    .input-group {
        width: 1fr;
        height: auto;
        padding: 0 1;
    }
    .input-group > Label {
        margin-bottom: 1;
        text-style: bold;
        color: $accent;
    }
    .input-section {
        dock: top;
        height: auto;
    }
    .output-section {
        dock: top;
        height: auto;
        padding: 1 0;
    }
    .export-row {
        dock: top;
        height: auto;
        margin: 1 0;
    }
    .data-section {
        height: 1fr;
        border: round $primary;
        padding: 1;
    }
    .status-bar {
        dock: bottom;
        height: 1;
        background: $surface;
        color: $text;
    }
    .status-bar.error { color: $error; }
    .status-bar.success { color: $success; }
    .status-bar.warning { color: $warning; }
    .progress-section {
        dock: bottom;
        height: auto;
        min-height: 3;
    }
    .progress-section > Static {
        margin-bottom: 1;
    }
    DataTable {
        height: auto;
        min-height: 3;
        border: none;
    }
    Input {
        width: 1fr;
        height: 3;
    }
    Button {
        margin: 0 1;
    }
    Checkbox {
        margin: 0 2;
    }
    .times-section {
        dock: top;
        height: auto;
    }
    .time-inputs {
        height: auto;
        margin: 1 0;
    }
    """

    async def on_mount(self) -> None:
        """Initial sync with hub state."""
        from ui.screens.hub_screen import HubScreen

        try:
            hub = self.app.query_one(HubScreen)
            if hub.shared_video_path and self.video_path != hub.shared_video_path:
                self.video_path = hub.shared_video_path
        except Exception:
            pass

        self.watch(
            self.app.query_one(HubScreen),
            "shared_video_path",
            self._on_hub_video_path_changed,
        )
        self.watch(
            self.app.query_one(HubScreen),
            "shared_export_path",
            self._on_hub_export_path_changed,
        )

    def _on_hub_video_path_changed(self, path: str) -> None:
        if path != self.video_path:
            self.video_path = path

    def _on_hub_export_path_changed(self, path: str) -> None:
        if path != getattr(self, "_custom_output_path", ""):
            self._custom_output_path = path

    def compose(self) -> ComposeResult:
        yield from self._compose_content()
        self.status_bar = Static("", classes="status-bar")
        yield self.status_bar

    def _compose_content(self) -> ComposeResult:
        raise NotImplementedError("Subclasses must implement _compose_content")

    @property
    def video_duration(self) -> float | None:
        return self._video_duration

    def show_status(self, message: str, style: str = "", duration: float = 3.0):
        self.status_bar.update(message)
        if style:
            self.status_bar.set_class(True, style)
        # One governed timer per screen: a new message cancels the
        # previous timer, so an old countdown can never erase a newer
        # message (the old code spawned one orphan asyncio task per
        # call, and whichever slept longest won).
        if getattr(self, "_status_timer", None) is not None:
            self._status_timer.stop()
            self._status_timer = None
        if style not in ("error",):
            self._status_timer = self.set_timer(duration, self._clear_status)

    def _clear_status(self) -> None:
        self._status_timer = None
        self.status_bar.update("")

    def open_file_dialog(self, callback, multi: bool = False):
        """Open the native media chooser, falling back to terminal path entry."""
        from ui.components.file_dialog import open_native_dialog
        from ui.components.path_prompt import prompt_for_path
        from ui.preferences import get_last_media_dir

        def fallback():
            title = (
                t("dialog.add_media_paths") if multi else t("dialog.enter_media_path")
            )
            prompt_for_path(self.app, title, callback, multi=multi)

        open_native_dialog(
            self.app,
            callback,
            mode="files" if multi else "file",
            title=(
                t("dialog.select_media_files")
                if multi
                else t("dialog.select_media_file")
            ),
            initialdir=get_last_media_dir(),
            fallback=fallback,
            on_error=lambda message: self.show_status(
                t("dialog.paste_instead", message=message), "warning", duration=8
            ),
        )

    def open_folder_dialog(self, callback):
        """Open the native folder chooser, with a terminal path fallback."""
        from ui.components.file_dialog import open_native_dialog
        from ui.components.path_prompt import prompt_for_path

        open_native_dialog(
            self.app,
            callback,
            mode="folder",
            title=t("dialog.select_output_folder"),
            fallback=lambda: prompt_for_path(
                self.app, t("dialog.enter_output_folder"), callback
            ),
            on_error=lambda message: self.show_status(
                t("dialog.paste_instead", message=message), "warning", duration=8
            ),
        )

    def on_video_cleared(self) -> None:
        """Called when a video is cleared. Subclasses override to clear queues."""
        pass

    async def load_video_info(self):
        if not self.video_path:
            return

        # Check generation to ignore stale results
        current_gen = self._load_generation + 1
        self._load_generation = current_gen

        path = clean_video_path(self.video_path)

        if not os.path.exists(path):
            self.show_status(f"❌ {t('status.file_not_found', path=path)}", "error")
            return

        duration = await get_video_duration(path)
        # Only use result if this is still the current generation
        if current_gen != self._load_generation:
            return

        if duration is not None:
            self._video_duration = duration
            self.show_status(
                "✅ "
                + t(
                    "status.media_loaded",
                    name=os.path.basename(path),
                    duration=format_hhmmss(duration),
                ),
                "success",
            )
        else:
            self.show_status(f"⚠️ {t('status.no_duration')}", "warning")
