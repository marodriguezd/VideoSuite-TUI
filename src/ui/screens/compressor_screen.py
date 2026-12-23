"""Compressor screen for batch compression/conversion with FFmpeg.

Ported from Video-Compressor-TUI and adapted to this project's current
conventions (ScreenBase, hub preferences/dialogs). Unlike Clipper/Splitter,
which work on the Hub's single shared video, Compressor keeps its OWN queue
of files inside this screen: batch compression is a multi-file workflow and
the Hub is not rewritten for it. The Hub's shared export path is honoured
when set (via ScreenBase's ``_custom_output_path``).
"""

import os

from textual import work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import (
    Button,
    Checkbox,
    DataTable,
    Input,
    Label,
    ProgressBar,
    Select,
    Static,
)

from i18n import t
from logic import (
    COMPRESSOR_OUTPUT_NAME,
    QUALITY_PROFILES,
    build_output_filename,
    build_transcode_command,
    ensure_output_dir_verbose,
    get_video_duration,
    is_supported_media_file,
    list_media_files_from_directory,
    run_ffmpeg_with_progress,
    validate_output_path,
)
from ui.components import ScreenBase


class CompressorScreen(ScreenBase):
    """Screen for batch-compressing/converting a queue of media files."""

    CSS = (
        ScreenBase.CSS
        + """
    .settings-grid {
        layout: grid;
        grid-size: 2;
        grid-gutter: 1;
        height: auto;
    }
    .settings-grid > .input-group {
        height: auto;
        min-height: 5;
    }
    """
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._queue: list[str] = []
        self._custom_output_path = None

    def _compose_content(self) -> ComposeResult:
        with Vertical(classes="screen-container"):
            yield Static("🗜️ MEDIA COMPRESSOR", classes="screen-title")

            with Vertical(classes="data-section"):
                yield Static(t("compressor.batch_queue"), classes="section-header")
                self.queue_table = DataTable()
                self.queue_table.add_columns(t("compressor.source_file"))
                self.queue_table.cursor_type = "row"
                yield self.queue_table

                with Horizontal(classes="control-row"):
                    yield Button(
                        t("compressor.add_files"),
                        id="comp_add_files_btn",
                        variant="primary",
                    )
                    yield Button(
                        t("compressor.add_folder"),
                        id="comp_add_folder_btn",
                        variant="primary",
                    )
                    yield Button(
                        t("common.remove_selected"),
                        id="comp_del_btn",
                        variant="error",
                    )
                    yield Button(
                        t("compressor.clear_queue"),
                        id="comp_clear_btn",
                        variant="error",
                    )

                with Horizontal(classes="control-row"):
                    self.recursive_cb = Checkbox(
                        t("compressor.include_subfolders_long"), value=True
                    )
                    yield self.recursive_cb

            with Vertical(classes="settings-grid"):
                with Vertical(classes="input-group"):
                    yield Label(t("compressor.output_format"))
                    self.format_select = Select(
                        [
                            (t("compressor.format_mp4_recommended"), "mp4"),
                            ("MKV", "mkv"),
                            ("MOV", "mov"),
                            ("WEBM", "webm"),
                        ],
                        value="mp4",
                    )
                    yield self.format_select

                with Vertical(classes="input-group"):
                    yield Label(t("compressor.quality_profile"))
                    self.quality_select = Select(
                        [
                            (t("compressor.quality_highest"), "highest"),
                            (t("compressor.quality_balanced"), "balanced"),
                            (t("compressor.quality_smaller"), "smaller"),
                            (t("compressor.quality_tiny"), "tiny"),
                        ],
                        value="balanced",
                    )
                    yield self.quality_select

                with Vertical(classes="input-group"):
                    yield Label(t("compressor.speed_preset"))
                    self.preset_select = Select(
                        [
                            (t("compressor.preset_fast"), "fast"),
                            (t("compressor.preset_medium"), "medium"),
                            (t("compressor.preset_slow"), "slow"),
                        ],
                        value="medium",
                    )
                    yield self.preset_select

                with Vertical(classes="input-group"):
                    yield Label(t("compressor.filename_suffix"))
                    self.suffix_input = Input(value="_compressed")
                    yield self.suffix_input

            with Horizontal(classes="export-row"):
                yield Button(
                    t("compressor.start_batch"), id="export_btn", variant="success"
                )

            with Vertical(classes="progress-section"):
                self.progress_label = Static("")
                yield self.progress_label
                self.progress_bar = ProgressBar(total=100, show_eta=False)
                self.progress_bar.display = False
                yield self.progress_bar

    # -- queue management -------------------------------------------------

    def add_files(self, file_paths) -> None:
        """Add supported media files to the queue, skipping duplicates."""
        added = 0
        for path in file_paths:
            if path in self._queue:
                continue
            if not is_supported_media_file(path):
                continue
            self._queue.append(path)
            self.queue_table.add_row(path)
            added += 1
        if added:
            self.show_status(f"{t('compressor.added_files', count=added)}", "success")
        else:
            self.show_status(f"{t('compressor.no_new_files')}", "warning")

    def delete_selected_file(self) -> None:
        try:
            if self.queue_table.row_count == 0:
                self.show_status(f"{t('compressor.no_files_remove')}", "warning")
                return
            cursor_row = self.queue_table.cursor_row
            row = self.queue_table.get_row_at(cursor_row)
            path_to_delete = row[0]
            self._queue.remove(path_to_delete)
            self.queue_table.clear()
            for path in self._queue:
                self.queue_table.add_row(path)
            self.show_status(
                "🗑️ "
                + t(
                    "compressor.removed_file",
                    name=os.path.basename(path_to_delete),
                ),
                "warning",
            )
        except Exception as exc:
            self.show_status(f"{t('compressor.error_removing', error=exc)}", "error")

    def on_video_cleared(self) -> None:
        # The Hub's shared video was cleared; Compressor's own queue is
        # independent and deliberately left untouched.
        pass

    # -- events -----------------------------------------------------------

    def on_button_pressed(self, event: Button.Pressed) -> None:
        btn = event.button

        if btn.id == "comp_add_files_btn":

            def handle_files(file_paths):
                if file_paths:
                    if isinstance(file_paths, str):
                        self.add_files([file_paths])
                    else:
                        self.add_files(list(file_paths))

            self.open_file_dialog(handle_files, multi=True)

        elif btn.id == "comp_add_folder_btn":

            def handle_folder(folder_path):
                if folder_path:
                    found = list_media_files_from_directory(
                        folder_path, recursive=self.recursive_cb.value
                    )
                    if found:
                        self.add_files(found)
                    else:
                        self.show_status(
                            f"{t('compressor.no_media_in_folder')}", "warning"
                        )

            self.open_folder_dialog(handle_folder)

        elif btn.id == "comp_del_btn":
            self.delete_selected_file()

        elif btn.id == "comp_clear_btn":
            self._queue = []
            self.queue_table.clear()
            self.show_status(f"🗑️ {t('compressor.queue_cleared')}", "warning")

        elif btn.id == "export_btn":
            self.compress_videos()

    # -- execution --------------------------------------------------------

    def _selected_values(self) -> tuple[str, str, str]:
        out_format = self.format_select.value
        if out_format == Select.BLANK:
            out_format = "mp4"
        quality_key = self.quality_select.value
        if quality_key == Select.BLANK:
            quality_key = "balanced"
        preset = self.preset_select.value
        if preset == Select.BLANK:
            preset = "medium"
        return str(out_format), str(quality_key), str(preset)

    def _get_output_directory(self) -> str:
        if self._custom_output_path:
            return self._custom_output_path
        if self._queue:
            return os.path.dirname(self._queue[0])
        return os.path.join(os.getcwd(), COMPRESSOR_OUTPUT_NAME)

    @work
    async def compress_videos(self) -> None:
        if not self._queue:
            self.show_status(f"{t('compressor.add_files_first')}", "warning")
            return

        out_format, quality_key, preset = self._selected_values()
        profile = QUALITY_PROFILES.get(quality_key, QUALITY_PROFILES["balanced"])
        crf = int(profile["crf"])
        video_codec = str(profile["video_codec"])
        audio_bitrate = str(profile["audio_bitrate"])
        suffix = self.suffix_input.value.strip() or "_compressed"

        out_dir = self._get_output_directory()
        valid, error_msg = validate_output_path(out_dir)
        if not valid:
            self.show_status(f"{error_msg}", "error")
            return

        success_dir, error_msg = ensure_output_dir_verbose(out_dir)
        if not success_dir:
            self.show_status(
                f"{t('common.could_not_create_output_dir', error=error_msg)}",
                "error",
            )
            return

        total = len(self._queue)
        completed = 0
        failed = 0
        not_smaller = 0

        self.progress_bar.display = True
        self.progress_bar.update(total=100, progress=0)

        for idx, input_path in enumerate(list(self._queue), start=1):
            out_name = build_output_filename(
                input_path, suffix=suffix, extension=f".{out_format}"
            )
            out_path = os.path.join(out_dir, out_name)

            cmd = build_transcode_command(
                input_path=input_path,
                output_path=out_path,
                crf=crf,
                preset=preset,
                video_codec=video_codec,
                audio_bitrate=audio_bitrate,
                emit_progress=True,
            )

            input_duration = await get_video_duration(input_path)

            def update_file_progress(ratio: float, idx=idx, input_path=input_path):
                global_ratio = ((idx - 1) + ratio) / total
                percent = int(max(0, min(100, global_ratio * 100)))
                self.progress_bar.update(progress=percent)
                self.progress_label.update(
                    "🔄 "
                    + t(
                        "compressor.processing_percent",
                        percent=percent,
                        current=idx,
                        total=total,
                        name=os.path.basename(input_path),
                    )
                )

            self.progress_label.update(
                "🔄 "
                + t(
                    "compressor.processing",
                    current=idx,
                    total=total,
                    name=os.path.basename(input_path),
                )
            )
            success = await run_ffmpeg_with_progress(
                cmd,
                lambda _: None,
                update_file_progress,
                idx,
                out_path,
                input_duration,
            )

            if success:
                completed += 1
                if (
                    os.path.exists(input_path)
                    and os.path.exists(out_path)
                    and os.path.getsize(out_path) >= os.path.getsize(input_path)
                ):
                    not_smaller += 1
            else:
                failed += 1

            self.progress_bar.update(progress=int((idx / total) * 100))

        self.progress_bar.display = False
        self.progress_label.update("")

        if failed == 0 and not_smaller == 0:
            self.show_status(
                t("compressor.done", completed=completed, total=total),
                "success",
            )
        elif failed == 0:
            self.show_status(
                t(
                    "compressor.done_with_notes",
                    completed=completed,
                    total=total,
                    not_smaller=not_smaller,
                ),
                "warning",
            )
        else:
            self.show_status(
                t(
                    "compressor.finished_with_errors",
                    completed=completed,
                    failed=failed,
                    not_smaller=not_smaller,
                ),
                "warning",
            )
