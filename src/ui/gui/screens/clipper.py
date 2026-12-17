from tkinter import messagebox

import customtkinter as ctk

from i18n import t
from logic.ffmpeg_builder import (
    CLIPPER_OUTPUT_NAME,
)
from logic.models import Range
from logic.time_utils import format_hhmmss, parse_time

from .base import RangeExportGUI


class ClipperGUI(RangeExportGUI):
    OUTPUT_FOLDER = CLIPPER_OUTPUT_NAME
    EMPTY_QUEUE_KEY = "clipper.no_ranges_queue"
    PROCESSING_KEY = "clipper.processing_clip"
    """Clipper screen for cutting specific ranges from a video."""

    def __init__(self, master, shared_state, **kwargs):
        super().__init__(master, **kwargs)
        self.shared_state = shared_state
        self.ranges = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)  # Queue area expands

        self.label = ctk.CTkLabel(
            self, text="Video Clipper", font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure((1, 3), weight=1)

        self.start_label = ctk.CTkLabel(self.input_frame, text=t("clipper.start_label"))
        self.start_label.grid(row=0, column=0, padx=(10, 5), pady=10)
        self.start_entry = ctk.CTkEntry(
            self.input_frame, placeholder_text=t("clipper.start_placeholder")
        )
        self.start_entry.grid(row=0, column=1, padx=5, pady=10, sticky="ew")

        self.end_label = ctk.CTkLabel(self.input_frame, text=t("clipper.end_label"))
        self.end_label.grid(row=0, column=2, padx=(10, 5), pady=10)
        self.end_entry = ctk.CTkEntry(
            self.input_frame, placeholder_text=t("clipper.end_placeholder_gui")
        )
        self.end_entry.grid(row=0, column=3, padx=5, pady=10, sticky="ew")

        self.add_button = ctk.CTkButton(
            self.input_frame, text=t("clipper.add_range"), command=self._add_range
        )
        self.add_button.grid(row=0, column=4, padx=10, pady=10)

        self.queue_label = ctk.CTkLabel(
            self, text=t("clipper.ranges_to_export"), font=ctk.CTkFont(weight="bold")
        )
        self.queue_label.grid(row=2, column=0, padx=20, pady=(10, 0), sticky="w")

        self.queue_frame = ctk.CTkScrollableFrame(self)
        self.queue_frame.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")
        self.queue_frame.grid_columnconfigure(0, weight=1)

        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        self.precise_var = ctk.BooleanVar(value=False)
        self.precise_check = ctk.CTkCheckBox(
            self.options_frame,
            text=t("common.precise_cut_reencode"),
            variable=self.precise_var,
        )
        self.precise_check.grid(row=0, column=0, padx=10, pady=10)

        self.clear_button = ctk.CTkButton(
            self.options_frame,
            text=t("common.clear_all"),
            fg_color="transparent",
            border_width=2,
            border_color="#545560",
            text_color="#C4C5D6",
            command=self._clear_ranges,
        )
        self.clear_button.grid(row=0, column=1, padx=10, pady=10, sticky="e")
        self.options_frame.grid_columnconfigure(1, weight=1)

        self.export_button = ctk.CTkButton(
            self,
            text=t("common.start_export"),
            font=ctk.CTkFont(size=16, weight="bold"),
            height=40,
            command=self._start_export,
        )
        self.export_button.grid(row=5, column=0, padx=20, pady=10, sticky="ew")

        self.progress_bar = ctk.CTkProgressBar(self)
        self.progress_bar.grid(row=6, column=0, padx=20, pady=(0, 5), sticky="ew")
        self.progress_bar.set(0)

        self.status_label = ctk.CTkLabel(
            self, text=t("common.ready"), text_color="gray"
        )
        self.status_label.grid(row=7, column=0, padx=20, pady=(0, 10))

        self.is_processing = False

    def _add_range(self):
        start_str = self.start_entry.get().strip()
        end_str = self.end_entry.get().strip()

        if not start_str or not end_str:
            return

        try:
            start_s = parse_time(start_str)
            end_s = parse_time(end_str)

            if end_s <= start_s:
                messagebox.showerror(t("common.error"), t("clipper.end_after_start"))
                return

            idx = len(self.ranges) + 1
            new_range = Range(start_s, end_s, idx)
            self.ranges.append(new_range)
            self._update_queue_display()

            self.start_entry.delete(0, ctk.END)
            self.end_entry.delete(0, ctk.END)
            self.start_entry.focus()

        except ValueError as e:
            messagebox.showerror(t("common.error"), t("clipper.invalid_time", error=e))

    def _update_queue_display(self):
        for widget in self.queue_frame.winfo_children():
            widget.destroy()

        for i, r in enumerate(self.ranges):
            row = ctk.CTkFrame(self.queue_frame)
            row.grid(row=i, column=0, padx=5, pady=2, sticky="ew")
            row.grid_columnconfigure(0, weight=1)

            txt = t(
                "clipper.clip_row",
                idx=r.idx,
                start=format_hhmmss(r.start),
                end=format_hhmmss(r.end),
                duration=f"{r.duration():.2f}",
            )
            lbl = ctk.CTkLabel(row, text=txt)
            lbl.grid(row=0, column=0, padx=10, pady=5, sticky="w")

            del_btn = ctk.CTkButton(
                row,
                text="X",
                width=30,
                fg_color="#560D16",
                text_color="#FFDAD6",
                hover_color="#380D15",
                command=lambda idx=i: self._remove_range(idx),
            )
            del_btn.grid(row=0, column=1, padx=5, pady=5)

            # Bind scroll events to row and its children
            self._bind_scroll_to_widgets(row)

    def _bind_scroll_to_widgets(self, widget):
        """Recursively bind mouse wheel events to propagate to the scrollable frame."""
        widget.bind("<MouseWheel>", self._on_mouse_wheel)
        widget.bind("<Button-4>", self._on_mouse_wheel)
        widget.bind("<Button-5>", self._on_mouse_wheel)
        for child in widget.winfo_children():
            self._bind_scroll_to_widgets(child)

    def _on_mouse_wheel(self, event):
        """Redirect mouse wheel events to the scrollable frame canvas."""
        # Support Linux (Button-4/5) and Windows/macOS (MouseWheel)
        if event.num == 4:
            delta = -1
        elif event.num == 5:
            delta = 1
        else:
            delta = int(-1 * (event.delta / 120))

        # Access CTkScrollableFrame internal canvas
        try:
            if hasattr(self.queue_frame, "_parent_canvas"):
                self.queue_frame._parent_canvas.yview_scroll(delta, "units")
            elif hasattr(self.queue_frame, "_canvas"):
                self.queue_frame._canvas.yview_scroll(delta, "units")
        except Exception:
            pass

    def _remove_range(self, index):
        self.ranges.pop(index)
        for i, r in enumerate(self.ranges):
            r.idx = i + 1
        self._update_queue_display()

    def _clear_ranges(self):
        self.ranges = []
        self._update_queue_display()

    def _action_buttons(self) -> list:
        return [self.export_button, self.clear_button, self.add_button]
