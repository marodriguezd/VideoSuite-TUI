"""Clipper screen for Video Slice TUI."""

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
    format_hhmmss,
    parse_time,
)
from ui.components import RangeExportMixin, ScreenBase


class ClipperScreen(RangeExportMixin, ScreenBase):
    """Screen for clipping videos into custom ranges."""

    output_folder_name = CLIPPER_OUTPUT_NAME
    empty_ranges_key = "clipper.no_ranges_export"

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
