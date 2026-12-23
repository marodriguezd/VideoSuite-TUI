import os

from textual.app import ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.message import Message
from textual.reactive import reactive
from textual.widgets import (
    Button,
    Label,
    Select,
    Static,
    TabbedContent,
    TabPane,
)

from i18n import language_options, t
from logic.input_parsing import clean_pasted_path
from ui.preferences import (
    clear_language,
    get_language,
    get_last_media_dir,
    set_language,
    set_last_media_dir,
)
from ui.screens.clipper_screen import ClipperScreen
from ui.screens.compressor_screen import CompressorScreen
from ui.screens.merger_screen import MergerScreen
from ui.screens.splitter_screen import SplitterScreen


class HubScreen(Container):
    """Main hub screen with tab navigation using TabbedContent."""

    shared_video_path = reactive("", always_update=True)
    shared_export_path = reactive("", always_update=True)

    CSS = """
    HubScreen {
        align: center middle;
        background: $boost;
    }
    #app-header {
        text-align: center;
        text-style: bold;
        padding: 1;
        background: $primary;
        color: $text;
        border-bottom: thick $accent;
    }
    .hub-content {
        width: 80;
        height: auto;
        padding: 2;
        border: round $accent;
        background: $surface;
    }
    .hub-section {
        margin-bottom: 2;
        height: auto;
    }
    .hub-section > Label {
        margin-bottom: 0;
        text-style: bold;
        color: $accent;
    }
    .path-display {
        margin-bottom: 1;
        background: $boost;
        height: 3;
        padding: 1;
    }
    .path-display.empty {
        color: $text-muted;
        text-style: italic;
    }
    .hub-row {
        height: 3;
        spacing: 1;
        align: center middle;
    }
    .hub-row > Button {
        margin: 0;
        height: 3;
    }
    #hub_browse_video_btn, #hub_browse_export_btn {
        width: 1fr;
    }
    .language-note {
        color: $text-muted;
        text-style: italic;
    }
    #hub_language_select {
        margin-bottom: 1;
        background: $boost;
    }
    #hub_clear_video_btn, #hub_clear_export_btn {
        width: 12;
    }
    .resize-warning {
        margin: 0 0 1 0;
        color: $text-muted;
        text-align: center;
        width: 100%;
        text-style: italic;
        background: $boost;
    }
    TabbedContent {
        height: 1fr;
    }
    TabPane {
        padding: 1 2;
    }
    """

    class UpdateVideoPath(Message):
        """Message to update the shared video path."""

        def __init__(self, path: str) -> None:
            self.path = path
            super().__init__()

    def compose(self) -> ComposeResult:
        yield Static("🎬 VIDEOSUITE TUI", id="app-header")
        yield Label(
            t("hub.resize_note"),
            classes="resize-warning",
        )

        with TabbedContent(initial="hub"):
            with (
                TabPane("🏠 HUB", id="hub"),
                Vertical(classes="hub-content"),
            ):
                with Vertical(classes="hub-section"):
                    yield Label(t("hub.main_media"))
                    self.hub_video_display = Static(
                        t("hub.no_media_selected"), classes="path-display empty"
                    )
                    yield self.hub_video_display
                    with Horizontal(classes="hub-row"):
                        yield Button(
                            t("hub.select_media"),
                            id="hub_browse_video_btn",
                            variant="primary",
                        )
                        yield Button(
                            t("hub.remove"),
                            id="hub_clear_video_btn",
                            variant="error",
                        )

                with Vertical(classes="hub-section"):
                    yield Label(t("hub.export_to"))
                    self.hub_export_display = Static(
                        t("hub.export_placeholder"), classes="path-display empty"
                    )
                    yield self.hub_export_display
                    with Horizontal(classes="hub-row"):
                        yield Button(
                            t("hub.select_folder"),
                            id="hub_browse_export_btn",
                            variant="primary",
                        )
                        yield Button(
                            t("hub.remove"),
                            id="hub_clear_export_btn",
                            variant="error",
                        )

                with Vertical(classes="hub-section"):
                    yield Label(t("hub.language"))
                    self.language_select = Select(
                        language_options(),
                        value=get_language(),
                        allow_blank=False,
                        id="hub_language_select",
                    )
                    yield self.language_select
                    yield Static(
                        t("hub.language_restart_note"), classes="language-note"
                    )
            with TabPane("✂️ Clipper", id="clipper"):
                yield ClipperScreen(id="clipper_screen")
            with TabPane("🔪 Splitter", id="splitter"):
                yield SplitterScreen(id="splitter_screen")
            with TabPane("🔗 Merger", id="merger"):
                yield MergerScreen(id="merger_screen")
            with TabPane("🗜️ Compressor", id="compressor"):
                yield CompressorScreen(id="compressor_screen")

    @property
    def tabbed_content(self) -> TabbedContent:
        return self.query_one(TabbedContent)

    @property
    def active_tab_id(self) -> str:
        return self.tabbed_content.active

    @active_tab_id.setter
    def active_tab_id(self, value: str) -> None:
        self.tabbed_content.active = value

    def on_mount(self) -> None:
        tabbed = self.tabbed_content
        tabbed.watch(tabbed, "active", self._on_tab_changed)

    def _show_path(self, display: Static, path: str, placeholder_key: str) -> None:
        """Render a shared path read-only: value, or muted placeholder."""
        display.update(path if path else t(placeholder_key))
        display.set_class(not path, "empty")

    def _on_tab_changed(self, value: str) -> None:
        if value == "hub":
            self._show_path(
                self.hub_video_display,
                self.shared_video_path,
                "hub.no_media_selected",
            )
            self._show_path(
                self.hub_export_display,
                self.shared_export_path,
                "hub.export_placeholder",
            )

    def on_paste(self, event: Message) -> None:
        """Handle drag and drop (terminal paste)."""
        path = clean_pasted_path(event.text)
        if path:
            self.shared_video_path = path

    def on_button_pressed(self, event: Button.Pressed) -> None:
        btn = event.button.id

        if btn == "hub_browse_video_btn":

            def handle_file(file_path):
                if file_path:
                    self.shared_video_path = file_path

            self.open_file_dialog(handle_file)

        elif btn == "hub_clear_video_btn":
            self.shared_video_path = ""

        elif btn == "hub_browse_export_btn":

            def handle_folder(folder_path):
                if folder_path:
                    self.shared_export_path = folder_path

            self.open_folder_dialog(handle_folder)

        elif btn == "hub_clear_export_btn":
            self.shared_export_path = ""

    def on_select_changed(self, event: Select.Changed) -> None:
        """Persist the language picked in the Hub selector.

        Other screens inside the Hub also use Select widgets and their
        Changed messages bubble up here, so only react to our own.
        The choice applies on the next start (see the note in the UI).
        """
        if event.select is not self.language_select:
            return
        if event.value is None:
            clear_language()
        else:
            set_language(str(event.value))

    def open_file_dialog(self, callback):
        """Open a native file picker, with a path-entry fallback."""
        from ui.components.file_dialog import open_native_dialog
        from ui.components.path_prompt import prompt_for_path

        def on_path(file_path):
            file_path = os.path.abspath(file_path)
            selected_dir = os.path.dirname(file_path)
            if selected_dir:
                set_last_media_dir(selected_dir)
            callback(file_path)

        open_native_dialog(
            self.app,
            on_path,
            mode="file",
            title=t("hub.select_video_or_audio"),
            initialdir=get_last_media_dir(),
            fallback=lambda: prompt_for_path(
                self.app, t("dialog.enter_media_path"), on_path
            ),
            on_error=lambda message: self.notify(
                t("dialog.paste_instead", message=message), severity="warning"
            ),
        )

    def open_folder_dialog(self, callback):
        """Open a native folder picker, with a path-entry fallback."""
        from ui.components.file_dialog import open_native_dialog
        from ui.components.path_prompt import prompt_for_path

        open_native_dialog(
            self.app,
            callback,
            mode="folder",
            title=t("hub.select_export_folder"),
            initialdir=self.shared_export_path or get_last_media_dir(),
            fallback=lambda: prompt_for_path(
                self.app, t("dialog.enter_output_folder"), callback
            ),
            on_error=lambda message: self.notify(
                t("dialog.paste_instead", message=message), severity="warning"
            ),
        )

    def watch_shared_video_path(self, new_path: str) -> None:
        """Propagate shared video path to Clipper and Splitter.

        The Merger is deliberately NOT touched: like the Compressor, it
        keeps its own queue, independent of the shared video path.
        """
        self._show_path(self.hub_video_display, new_path, "hub.no_media_selected")

        for screen_id in ["clipper_screen", "splitter_screen"]:
            try:
                screen = self.query_one(f"#{screen_id}")
                if screen.video_path != new_path:
                    screen.video_path = new_path
            except Exception:
                pass

    def watch_shared_export_path(self, new_path: str) -> None:
        """Propagate shared export path to Clipper and Splitter."""
        self._show_path(self.hub_export_display, new_path, "hub.export_placeholder")

        for screen_id in ["clipper_screen", "splitter_screen"]:
            try:
                screen = self.query_one(f"#{screen_id}")
                screen._custom_output_path = new_path
            except Exception:
                pass

    def on_update_video_path(self, message: UpdateVideoPath) -> None:
        """Handle update message from child screens."""
        self.shared_video_path = message.path
