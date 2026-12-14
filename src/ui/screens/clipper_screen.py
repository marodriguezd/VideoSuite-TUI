"""Clipper screen for Video Slice TUI."""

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
    Static,
)

from i18n import t
from logic import (
    CLIPPER_OUTPUT_NAME,
    Range,
    build_cut_command,
    clean_video_path,
    ensure_output_dir_verbose,
    format_hhmmss,
    generate_clip_filename,
    get_output_directory,
    parse_time,
    run_ffmpeg,
    validate_output_path,
)
from ui.components import ScreenBase


class ClipperScreen(ScreenBase):
    """Screen for clipping videos into custom ranges."""

    CSS = (
        ScreenBase.CSS
        + """
    .input-section {
        height: auto;
    }
    .time-inputs {
        height: auto;
        margin: 1 0;
    }
    """
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._ranges = []
        self._next_idx = 1
        self._custom_output_path = None

    def _compose_content(self) -> ComposeResult:
        with Vertical(classes="screen-container"):
            yield Static("✂️ MEDIA CLIPPER", classes="screen-title")

            with Vertical(classes="times-section"):
                yield Label(t("clipper.times"), classes="section-header")
                with Horizontal(classes="time-inputs"):
                    with Vertical(classes="input-group"):
                        yield Label(t("clipper.start_time"))
                        self.start_input = Input(placeholder="00:00:00")
                        yield self.start_input

                    with Vertical(classes="input-group"):
                        yield Label(t("clipper.end_time"))
                        self.end_input = Input(placeholder=t("clipper.end_placeholder"))
                        yield self.end_input

                    with Vertical(classes="input-group", id="add-btn-group"):
                        yield Label("")
                        yield Button(
                            t("clipper.add_range"),
                            id="add_range_btn",
                            variant="success",
                        )

            with Vertical(classes="data-section"):
                yield Static(t("clipper.clip_queue"), classes="section-header")
                self.ranges_table = DataTable()
                self.ranges_table.add_columns(
                    "#", t("table.start"), t("table.end"), t("table.duration")
                )
                self.ranges_table.cursor_type = "row"
                yield self.ranges_table

                with Horizontal(classes="control-row"):
                    yield Button(
                        t("common.remove_selected"), id="del_btn", variant="error"
                    )

            with Horizontal(classes="export-row"):
                self.reencode_cb = Checkbox(t("common.precise_cut_slower"), value=False)
                yield self.reencode_cb
                yield Button(
                    t("common.start_export"), id="export_btn", variant="success"
                )

            with Vertical(classes="progress-section"):
                self.progress_label = Static("")
                yield self.progress_label
                self.progress_bar = ProgressBar(total=100, show_eta=False)
                self.progress_bar.display = False
                yield self.progress_bar

    def on_button_pressed(self, event: Button.Pressed) -> None:
        btn = event.button

        if btn.id == "add_range_btn":
            self.add_range()

        elif btn.id == "del_btn":
            self.delete_selected_range()

        elif btn.id == "export_btn":
            self.export_clips()

    def on_video_cleared(self) -> None:
        """Reset internal state and clear UI tables."""
        self._ranges = []
        self._next_idx = 1
        if hasattr(self, "ranges_table"):
            self.ranges_table.clear()

    def add_range(self) -> None:
        start = self.start_input.value.strip()
        end = self.end_input.value.strip()

        if not start:
            self.show_status(f"⚠️ {t('clipper.start_required')}", "warning")
            return

        try:
            s = parse_time(start)

            if not end:
                if self._video_duration is None:
                    self.show_status(f"⚠️ {t('clipper.auto_end_hint')}", "warning")
                    return
                e = self._video_duration
                self.show_status(
                    f"ℹ️ {t('clipper.using_auto_end', time=format_hhmmss(e))}",
                    "warning",
                )
            else:
                e = parse_time(end)

            if not self.video_path:
                self.show_status(f"⚠️ {t('common.load_video_first')}", "warning")
                return

            r = Range(s, e, self._next_idx)
            self._next_idx += 1
            self._ranges.append(r)

            self.ranges_table.add_row(
                str(r.idx),
                format_hhmmss(r.start),
                format_hhmmss(r.end),
                f"{int(r.duration())}s",
            )

            self.show_status(f"✅ {t('clipper.range_added', idx=r.idx)}", "success")

            self.start_input.value = ""
            self.end_input.value = ""
            self.start_input.focus()

        except Exception as exc:
            self.show_status(f"❌ {t('common.error_detail', error=exc)}", "error")

    def delete_selected_range(self):
        try:
            if self.ranges_table.row_count == 0:
                self.show_status(f"⚠️ {t('clipper.no_ranges_delete')}", "warning")
                return

            cursor_row = self.ranges_table.cursor_row
            row = self.ranges_table.get_row_at(cursor_row)
            idx = int(row[0])

            self._ranges = [r for r in self._ranges if r.idx != idx]

            self.ranges_table.clear()
            for r in self._ranges:
                self.ranges_table.add_row(
                    str(r.idx),
                    format_hhmmss(r.start),
                    format_hhmmss(r.end),
                    f"{int(r.duration())}s",
                )

            self.show_status(f"🗑️ {t('clipper.range_deleted', idx=idx)}", "warning")

        except Exception as exc:
            self.show_status(f"❌ {t('common.error_deleting', error=exc)}", "error")

    def _get_output_directory(self) -> str:
        return get_output_directory(
            self._custom_output_path, self.video_path, CLIPPER_OUTPUT_NAME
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
            self.show_status(f"⚠️ {t('clipper.no_ranges_export')}", "warning")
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
