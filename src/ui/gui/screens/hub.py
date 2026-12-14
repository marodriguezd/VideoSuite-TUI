import os
from tkinter import filedialog, messagebox

import customtkinter as ctk

from i18n import language_options, t
from logic.input_parsing import clean_pasted_path
from ui.preferences import (
    clear_language,
    get_language,
    get_last_media_dir,
    set_language,
    set_last_media_dir,
)


class HubGUI(ctk.CTkFrame):
    """Hub screen for selecting input video and export directory."""

    def __init__(self, master, shared_state, **kwargs):
        super().__init__(master, **kwargs)
        self.shared_state = shared_state

        self.grid_columnconfigure(0, weight=1)

        self.label = ctk.CTkLabel(
            self, text="VideoSuite Hub", font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.video_frame = ctk.CTkFrame(self)
        self.video_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.video_frame.grid_columnconfigure(1, weight=1)

        self.video_label = ctk.CTkLabel(
            self.video_frame, text=t("gui.input_video"), font=ctk.CTkFont(weight="bold")
        )
        self.video_label.grid(row=0, column=0, padx=10, pady=10)

        self.video_entry = ctk.CTkEntry(
            self.video_frame, placeholder_text=t("gui.video_placeholder")
        )
        self.video_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.video_entry.bind("<FocusOut>", self._on_video_entry_change)
        self.video_entry.bind("<Return>", self._on_video_entry_change)

        self.video_button = ctk.CTkButton(
            self.video_frame, text=t("common.browse"), command=self._browse_video
        )
        self.video_button.grid(row=0, column=2, padx=10, pady=10)

        self.export_frame = ctk.CTkFrame(self)
        self.export_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.export_frame.grid_columnconfigure(1, weight=1)

        self.export_label = ctk.CTkLabel(
            self.export_frame, text=t("gui.export_dir"), font=ctk.CTkFont(weight="bold")
        )
        self.export_label.grid(row=0, column=0, padx=10, pady=10)

        self.export_entry = ctk.CTkEntry(
            self.export_frame, placeholder_text=t("gui.export_placeholder")
        )
        self.export_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.export_entry.bind("<FocusOut>", self._on_export_entry_change)
        self.export_entry.bind("<Return>", self._on_export_entry_change)

        self.export_button = ctk.CTkButton(
            self.export_frame, text=t("common.browse"), command=self._browse_export
        )
        self.export_button.grid(row=0, column=2, padx=10, pady=10)

        self.language_frame = ctk.CTkFrame(self)
        self.language_frame.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

        self.language_label = ctk.CTkLabel(
            self.language_frame, text=t("hub.language"), font=ctk.CTkFont(weight="bold")
        )
        self.language_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self._language_options = language_options()
        current_language = get_language()
        current_index = next(
            (
                index
                for index, (_, code) in enumerate(self._language_options)
                if code == current_language
            ),
            0,
        )
        self.language_var = ctk.StringVar(
            value=self._language_options[current_index][0]
        )
        self.language_menu = ctk.CTkOptionMenu(
            self.language_frame,
            values=[label for label, _ in self._language_options],
            variable=self.language_var,
            command=self._on_language_selected,
        )
        self.language_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.language_note = ctk.CTkLabel(
            self.language_frame,
            text=t("hub.language_restart_note"),
            text_color="gray",
        )
        self.language_note.grid(
            row=1, column=0, columnspan=2, padx=10, pady=(0, 10), sticky="w"
        )

        self.status_label = ctk.CTkLabel(self, text="", text_color="gray")
        self.status_label.grid(row=4, column=0, padx=20, pady=10)

        self._update_ui_from_state()

    def _update_ui_from_state(self):
        if self.shared_state.get("video_path"):
            self.video_entry.delete(0, ctk.END)
            self.video_entry.insert(0, self.shared_state["video_path"])

        if self.shared_state.get("export_path"):
            self.export_entry.delete(0, ctk.END)
            self.export_entry.insert(0, self.shared_state["export_path"])

    def _on_language_selected(self, choice):
        """Persist the picked language; it applies on the next start."""
        code = dict(self._language_options)[choice]
        if code is None:
            clear_language()
        else:
            set_language(code)

    def _on_video_entry_change(self, event=None):
        path = clean_pasted_path(self.video_entry.get())
        self.video_entry.delete(0, ctk.END)
        self.video_entry.insert(0, path)
        self.shared_state["video_path"] = path
        if path and os.path.exists(path):
            set_last_media_dir(os.path.dirname(os.path.abspath(path)))

    def _on_export_entry_change(self, event=None):
        path = clean_pasted_path(self.export_entry.get())
        self.export_entry.delete(0, ctk.END)
        self.export_entry.insert(0, path)
        self.shared_state["export_path"] = path

    def _browse_video(self):
        initial_dir = get_last_media_dir() or os.path.expanduser("~")
        if not os.path.isdir(initial_dir):
            initial_dir = os.path.expanduser("~")
        try:
            filename = filedialog.askopenfilename(
                initialdir=initial_dir,
                title=t("gui.select_video_file"),
                filetypes=(
                    (t("common.video_files"), "*.mp4 *.mkv *.avi *.mov *.m4v"),
                    (t("common.all_files"), "*.*"),
                ),
            )
        except Exception as error:
            messagebox.showerror(
                t("common.file_chooser_error"),
                t("common.media_picker_error", error=error),
            )
            return
        if filename:
            filename = os.path.abspath(filename)
            self.video_entry.delete(0, ctk.END)
            self.video_entry.insert(0, filename)
            self.shared_state["video_path"] = filename
            set_last_media_dir(os.path.dirname(filename))

    def _browse_export(self):
        initial_dir = (
            self.shared_state.get("export_path")
            or get_last_media_dir()
            or os.path.expanduser("~")
        )
        if not os.path.isdir(initial_dir):
            initial_dir = get_last_media_dir() or os.path.expanduser("~")
        try:
            directory = filedialog.askdirectory(
                initialdir=initial_dir, title=t("gui.select_export_directory")
            )
        except Exception as error:
            messagebox.showerror(
                t("common.folder_chooser_error"),
                t("gui.export_picker_error", error=error),
            )
            return
        if directory:
            directory = os.path.abspath(directory)
            self.export_entry.delete(0, ctk.END)
            self.export_entry.insert(0, directory)
            self.shared_state["export_path"] = directory
