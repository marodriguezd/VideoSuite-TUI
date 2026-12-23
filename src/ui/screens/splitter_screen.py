"""Splitter screen for Video Slice TUI."""

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import (
    Button,
    Checkbox,
    DataTable,
    Input,
    Label,
    ProgressBar,
    RadioButton,
    RadioSet,
    Static,
)

from i18n import t
from logic import (
    SPLITTER_OUTPUT_NAME,
    build_ranges_by_count,
    build_ranges_by_interval,
    format_hhmmss,
    parse_time,
)
from ui.components import RangeExportMixin, ScreenBase
from ui.preferences import get_splitter_mode, set_splitter_mode


class SplitterScreen(RangeExportMixin, ScreenBase):
    """Screen for splitting videos into equal chunks."""

    output_folder_name = SPLITTER_OUTPUT_NAME
    empty_ranges_key = "splitter.no_chunks_export"

    CSS = (
        ScreenBase.CSS
        + """
    .split-section {
        height: auto;
    }
    .split-inputs {
        height: auto;
        margin: 1 0;
    }
    .input-group {
        width: 1fr;
    }
    /* RadioSet is a VerticalScroll: its vertical arrangement is the
       library's own, so the set stays vertical and compact instead of
       fighting the container for a horizontal layout. */
    #split_mode {
        height: auto;
        border: none;
        padding: 0;
        background: transparent;
    }
    #split_mode > RadioButton {
        width: auto;
    }
    """
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._ranges = []
        self._next_idx = 1
        self._custom_output_path = None
        self._split_mode = "time"

    def _compose_content(self) -> ComposeResult:
        with Vertical(classes="screen-container"):
            yield Static("🔪 MEDIA SPLITTER", classes="screen-title")

            with Vertical(classes="split-section"):
                yield Label(t("splitter.settings"), classes="section-header")
                with Horizontal(classes="split-inputs"):
                    with Vertical(classes="input-group"):
                        yield Label(t("splitter.mode_label"))
                        with RadioSet(id="split_mode"):
                            yield RadioButton(
                                t("splitter.mode_by_time"), id="mode_time"
                            )
                            yield RadioButton(
                                t("splitter.mode_by_chunks"), id="mode_count"
                            )

                    self.interval_group = Vertical(classes="input-group")
                    with self.interval_group:
                        yield Label(t("splitter.interval_label"))
                        self.interval_input = Input(
                            placeholder=t("splitter.interval_placeholder")
                        )
                        yield self.interval_input

                    self.count_group = Vertical(classes="input-group")
                    with self.count_group:
                        yield Label(t("splitter.count_label"))
                        self.total_chunks_input = Input(
                            placeholder=t("splitter.count_placeholder")
                        )
                        yield self.total_chunks_input

                yield Button(t("splitter.generate"), id="split_btn", variant="success")

            with Vertical(classes="data-section"):
                yield Static(t("splitter.chunk_queue"), classes="section-header")
                self.ranges_table = DataTable()
                self.ranges_table.add_columns(
                    "#", t("table.start"), t("table.end"), t("table.duration")
                )
                self.ranges_table.cursor_type = "row"
                yield self.ranges_table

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

        if btn.id == "split_btn":
            self.split_video()

        elif btn.id == "export_btn":
            self.export_clips()

    async def on_mount(self) -> None:
        await super().on_mount()
        self._split_mode = get_splitter_mode()
        self._apply_split_mode_ui()

    def on_radio_set_changed(self, event: RadioSet.Changed) -> None:
        if event.radio_set.id != "split_mode":
            return
        self._split_mode = "count" if event.pressed.id == "mode_count" else "time"
        self._apply_split_mode_ui()
        set_splitter_mode(self._split_mode)

    def _apply_split_mode_ui(self) -> None:
        is_count_mode = self._split_mode == "count"
        self.query_one("#mode_count", RadioButton).value = is_count_mode
        self.query_one("#mode_time", RadioButton).value = not is_count_mode
        self.interval_group.display = not is_count_mode
        self.count_group.display = is_count_mode

    def on_video_cleared(self) -> None:
        """Reset internal state and clear UI tables."""
        self._ranges = []
        self._next_idx = 1
        if hasattr(self, "ranges_table"):
            self.ranges_table.clear()

    def split_video(self):
        try:
            if not self.video_path or not self._video_duration:
                self.show_status(f"{t('common.load_video_first')}", "warning")
                return

            self._ranges = []
            self.ranges_table.clear()
            self._next_idx = 1

            if self._split_mode == "count":
                total_chunks_str = self.total_chunks_input.value.strip()
                if not total_chunks_str:
                    self.show_status(f"{t('splitter.enter_total_chunks')}", "warning")
                    return

                total_chunks = int(total_chunks_str)
                if total_chunks <= 0:
                    raise ValueError(t("splitter.total_chunks_positive"))

                self._ranges = build_ranges_by_count(self._video_duration, total_chunks)
            else:
                interval_str = self.interval_input.value.strip()
                if not interval_str:
                    self.show_status(f"{t('splitter.enter_interval')}", "warning")
                    return
                if ":" not in interval_str:
                    raise ValueError(t("splitter.interval_format"))

                chunk_seconds = parse_time(interval_str)
                if chunk_seconds <= 0:
                    raise ValueError(t("splitter.interval_positive"))

                self._ranges = build_ranges_by_interval(
                    self._video_duration, chunk_seconds
                )

            for r in self._ranges:
                self.ranges_table.add_row(
                    str(r.idx),
                    format_hhmmss(r.start),
                    format_hhmmss(r.end),
                    f"{int(r.duration())}s",
                )

            self.show_status(
                f"{t('splitter.generated_chunks', count=len(self._ranges))}",
                "success",
            )

        except Exception as exc:
            self.show_status(f"{t('common.error_detail', error=exc)}", "error")
