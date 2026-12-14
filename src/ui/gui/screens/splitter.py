import asyncio
import os
import threading
from tkinter import messagebox

import customtkinter as ctk

from i18n import t
from logic.ffmpeg_builder import (
    SPLITTER_OUTPUT_NAME,
)
from logic.ffmpeg_utils import get_video_duration
from logic.split_utils import build_ranges_by_count, build_ranges_by_interval
from logic.time_utils import format_hhmmss

from .base import RangeExportGUI


class SplitterGUI(RangeExportGUI):
    OUTPUT_FOLDER = SPLITTER_OUTPUT_NAME
    EMPTY_QUEUE_KEY = "splitter.no_chunks"
    PROCESSING_KEY = "splitter.processing_chunk"
    """Splitter screen for dividing a video into multiple parts."""

    def __init__(self, master, shared_state, **kwargs):
        super().__init__(master, **kwargs)
        self.shared_state = shared_state
        self.ranges = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        self.label = ctk.CTkLabel(
            self, text="Video Splitter", font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.config_frame = ctk.CTkFrame(self)
        self.config_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.config_frame.grid_columnconfigure(2, weight=1)

        self.mode_label = ctk.CTkLabel(
            self.config_frame, text=t("splitter.mode_label_gui")
        )
        self.mode_label.grid(row=0, column=0, padx=10, pady=10)

        self._by_time_label = t("splitter.by_time_option")
        self.mode_var = ctk.StringVar(value=self._by_time_label)
        self.mode_menu = ctk.CTkOptionMenu(
            self.config_frame,
            values=[self._by_time_label, t("splitter.by_chunks_option")],
            variable=self.mode_var,
            command=self._on_mode_change,
        )
        self.mode_menu.grid(row=0, column=1, padx=10, pady=10)

        self.value_label = ctk.CTkLabel(
            self.config_frame, text=t("splitter.interval_seconds_label")
        )
        self.value_label.grid(row=0, column=2, padx=10, pady=10, sticky="e")

        self.value_entry = ctk.CTkEntry(
            self.config_frame, placeholder_text=t("splitter.value_placeholder")
        )
        self.value_entry.grid(row=0, column=3, padx=10, pady=10)

        self.gen_button = ctk.CTkButton(
            self.config_frame,
            text=t("splitter.generate"),
            command=self._generate_chunks,
        )
        self.gen_button.grid(row=0, column=4, padx=10, pady=10)

        self.queue_label = ctk.CTkLabel(
            self,
            text=t("splitter.generated_chunks_label"),
            font=ctk.CTkFont(weight="bold"),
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

    def _on_mode_change(self, mode):
        if mode == self._by_time_label:
            self.value_label.configure(text=t("splitter.interval_seconds_label"))
        else:
            self.value_label.configure(text=t("splitter.chunk_count_label"))

    def _generate_chunks(self):
        video_path = self.shared_state.get("video_path")
        if not video_path or not os.path.exists(video_path):
            messagebox.showerror(t("common.error"), t("common.no_valid_video_hub"))
            return

        val_str = self.value_entry.get().strip()
        if not val_str:
            return

        self.status_label.configure(text=t("splitter.getting_duration"))
        threading.Thread(
            target=self._run_get_duration, args=(video_path, val_str), daemon=True
        ).start()

    def _run_get_duration(self, video_path, val_str):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        duration = loop.run_until_complete(get_video_duration(video_path))
        loop.close()

        if duration is None:
            self.after(
                0,
                lambda: messagebox.showerror(
                    t("common.error"), t("splitter.could_not_get_duration")
                ),
            )
            self.after(0, lambda: self.status_label.configure(text=t("common.ready")))
            return

        self.after(0, lambda: self._on_duration_received(duration, val_str))

    def _on_duration_received(self, duration, val_str):
        mode = self.mode_var.get()
        try:
            if mode == self._by_time_label:
                interval = float(val_str)
                self.ranges = build_ranges_by_interval(duration, interval)
            else:
                count = int(val_str)
                self.ranges = build_ranges_by_count(duration, count)

            self._update_queue_display()
            self.status_label.configure(
                text=t("splitter.generated_chunks_status", count=len(self.ranges))
            )
        except ValueError as e:
            messagebox.showerror(
                t("common.error"), t("splitter.invalid_input", error=e)
            )
            self.status_label.configure(text=t("common.ready"))

    def _update_queue_display(self):
        for widget in self.queue_frame.winfo_children():
            widget.destroy()

        for i, r in enumerate(self.ranges):
            row = ctk.CTkFrame(self.queue_frame)
            row.grid(row=i, column=0, padx=5, pady=2, sticky="ew")
            row.grid_columnconfigure(0, weight=1)

            txt = t(
                "splitter.part_row",
                idx=r.idx,
                start=format_hhmmss(r.start),
                end=format_hhmmss(r.end),
                duration=f"{r.duration():.2f}",
            )
            lbl = ctk.CTkLabel(row, text=txt)
            lbl.grid(row=0, column=0, padx=10, pady=5, sticky="w")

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

    def _action_buttons(self) -> list:
        return [self.export_button, self.gen_button]
