"""Desktop shell for the optional CustomTkinter interface."""

from importlib.resources import files

import customtkinter as ctk

from i18n import init_locale, t
from ui.gui.screens import ClipperGUI, CompressorGUI, HubGUI, MergerGUI, SplitterGUI


class VideoSliceGUIApp(ctk.CTk):
    """Window with persistent navigation and a shared media workspace."""

    SCREENS = {
        "Hub": ("⌂", HubGUI),
        "Clipper": ("✂", ClipperGUI),
        "Splitter": ("▤", SplitterGUI),
        "Merger": ("⇄", MergerGUI),
        "Compressor": ("⇊", CompressorGUI),
    }

    def __init__(self, start_tab: str | None = None, video_path: str | None = None):
        init_locale()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme(
            str(files("ui.gui").joinpath("verdigris_theme.json"))
        )
        super().__init__()

        self.title("VideoSuite TUI")
        self.geometry("1120x760")
        self.minsize(900, 620)
        self.configure(fg_color="#11131A")

        self.shared_state = {"video_path": video_path or "", "export_path": ""}
        self._current_screen = None
        self._nav_buttons = {}

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_workspace()

        for name, (_, screen_class) in self.SCREENS.items():
            screen = screen_class(self.content, self.shared_state)
            self._screens[name] = screen

        target = next(
            (
                name
                for name in self.SCREENS
                if name.lower() == (start_tab or "hub").lower()
            ),
            "Hub",
        )
        self.show_screen(target)

    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self, width=220, corner_radius=0, fg_color="#1A1B23"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.sidebar,
            text="VIDEO\nSUITE",
            justify="left",
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color="#FFFFFF",
        ).grid(row=0, column=0, padx=24, pady=(28, 5), sticky="w")
        ctk.CTkLabel(
            self.sidebar,
            text=t("gui.workspace"),
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color="#C4C5D6",
        ).grid(row=1, column=0, padx=25, pady=(0, 28), sticky="w")

        self._screens = {}
        for row, (name, (icon, _)) in enumerate(self.SCREENS.items(), start=2):
            button = ctk.CTkButton(
                self.sidebar,
                text=f"  {icon}     {name}",
                anchor="w",
                height=44,
                corner_radius=10,
                fg_color="transparent",
                hover_color="#24282B",
                text_color="#C4C5D6",
                command=lambda item=name: self.show_screen(item),
            )
            button.grid(row=row, column=0, padx=14, pady=4, sticky="ew")
            self._nav_buttons[name] = button

        ctk.CTkLabel(
            self.sidebar,
            text=t("gui.ffmpeg_powered"),
            font=ctk.CTkFont(size=11),
            text_color="#C4C5D6",
        ).grid(row=20, column=0, padx=24, pady=20, sticky="sw")

    def _build_workspace(self):
        self.workspace = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        self.workspace.grid(
            row=0, column=1, padx=(18, 24), pady=(20, 18), sticky="nsew"
        )
        self.workspace.grid_columnconfigure(0, weight=1)
        self.workspace.grid_rowconfigure(1, weight=1)

        self.topbar = ctk.CTkFrame(self.workspace, fg_color="#1A1B23", corner_radius=14)
        self.topbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        self.topbar.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.topbar,
            text="Hub",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#FFFFFF",
        )
        self.page_title.grid(row=0, column=0, padx=20, pady=(15, 0), sticky="w")
        self.page_subtitle = ctk.CTkLabel(
            self.topbar,
            text=t("gui.subtitle_hub"),
            font=ctk.CTkFont(size=12),
            text_color="#C4C5D6",
        )
        self.page_subtitle.grid(row=1, column=0, padx=20, pady=(2, 15), sticky="w")

        self.content = ctk.CTkFrame(
            self.workspace, fg_color="transparent", corner_radius=0
        )
        self.content.grid(row=1, column=0, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

    def show_screen(self, name: str):
        screen = self._screens[name]
        if self._current_screen is not None:
            self._current_screen.pack_forget()
        screen.pack(fill="both", expand=True)
        self._current_screen = screen
        self.page_title.configure(text=name)

        subtitles = {
            "Hub": t("gui.subtitle_hub"),
            "Clipper": t("gui.subtitle_clipper"),
            "Splitter": t("gui.subtitle_splitter"),
            "Merger": t("gui.subtitle_merger"),
            "Compressor": t("gui.subtitle_compressor"),
        }
        self.page_subtitle.configure(text=subtitles[name])
        for button_name, button in self._nav_buttons.items():
            active = button_name == name
            button.configure(
                fg_color="#295017" if active else "transparent",
                text_color="#C0F0A5" if active else "#C4C5D6",
            )

    def run(self):
        """Start the application event loop."""
        self.mainloop()


if __name__ == "__main__":
    VideoSliceGUIApp().run()
