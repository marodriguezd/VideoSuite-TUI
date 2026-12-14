import asyncio
import os
import threading
from tkinter import filedialog, messagebox

import customtkinter as ctk

from i18n import t
from logic.ffmpeg_builder import (
    COMPRESSOR_OUTPUT_NAME,
    QUALITY_PROFILES,
    build_output_filename,
    build_transcode_command,
    is_supported_media_file,
    list_media_files_from_directory,
)
from logic.ffmpeg_utils import get_video_duration, run_ffmpeg_with_progress
from logic.output_utils import ensure_output_dir_verbose, validate_output_path
from ui.preferences import get_last_media_dir, set_last_media_dir

FORMAT_VALUES = ["mp4", "mkv", "mov", "webm"]
PRESET_VALUES = ["fast", "medium", "slow"]


def quality_labels() -> dict[str, str]:
    """Display label -> QUALITY_PROFILES key, built from the profiles
    themselves so the menu can never drift from src/logic."""
    return {
        f"{t(f'compressor.quality_name_{key}')} (CRF {profile['crf']})": key
        for key, profile in QUALITY_PROFILES.items()
    }


class CompressorGUI(ctk.CTkFrame):
    """Compressor screen for batch-compressing/converting a queue of files.

    Mirror of the TUI Compressor screen: unlike Clipper/Splitter, which use
    the Hub's shared video, Compressor keeps its OWN file queue in this tab.
    The Hub's shared export folder is honoured when set; otherwise output
    goes next to the first queued file (same semantics as the TUI screen).
    """

    def __init__(self, master, shared_state, **kwargs):
        super().__init__(master, **kwargs)
        self.shared_state = shared_state
        self.media_list = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)  # Queue area expands

        self.label = ctk.CTkLabel(
            self, text="Video Compressor", font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.controls_frame = ctk.CTkFrame(self)
        self.controls_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.add_files_button = ctk.CTkButton(
            self.controls_frame,
            text=t("compressor.add_files"),
            command=self._add_files_dialog,
        )
        self.add_files_button.grid(row=0, column=0, padx=10, pady=10)

        self.add_folder_button = ctk.CTkButton(
            self.controls_frame,
            text=t("compressor.add_folder"),
            command=self._add_folder_dialog,
        )
        self.add_folder_button.grid(row=0, column=1, padx=10, pady=10)

        self.clear_button = ctk.CTkButton(
            self.controls_frame,
            text=t("compressor.clear_queue"),
            fg_color="transparent",
            border_width=2,
            command=self._clear_queue,
        )
        self.clear_button.grid(row=0, column=2, padx=10, pady=10)

        self.recursive_var = ctk.BooleanVar(value=True)
        self.recursive_check = ctk.CTkCheckBox(
            self.controls_frame,
            text=t("compressor.include_subfolders"),
            variable=self.recursive_var,
        )
        self.recursive_check.grid(row=0, column=3, padx=10, pady=10)

        self.controls_frame.grid_columnconfigure(4, weight=1)

        self.queue_label = ctk.CTkLabel(
            self,
            text=t("compressor.files_to_compress"),
            font=ctk.CTkFont(weight="bold"),
        )
        self.queue_label.grid(row=2, column=0, padx=20, pady=(10, 0), sticky="w")

        self.queue_frame = ctk.CTkScrollableFrame(self)
        self.queue_frame.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")
        self.queue_frame.grid_columnconfigure(0, weight=1)

        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        self.format_label = ctk.CTkLabel(
            self.options_frame, text=t("compressor.format_label")
        )
        self.format_label.grid(row=0, column=0, padx=(10, 5), pady=10)
        self.format_var = ctk.StringVar(value="mp4")
        self.format_menu = ctk.CTkOptionMenu(
            self.options_frame, values=FORMAT_VALUES, variable=self.format_var
        )
        self.format_menu.grid(row=0, column=1, padx=5, pady=10)

        self.quality_label = ctk.CTkLabel(
            self.options_frame, text=t("compressor.quality_label")
        )
        self.quality_label.grid(row=0, column=2, padx=(10, 5), pady=10)
        self.quality_labels = quality_labels()
        default_quality = next(
            label for label, key in self.quality_labels.items() if key == "balanced"
        )
        self.quality_var = ctk.StringVar(value=default_quality)
        self.quality_menu = ctk.CTkOptionMenu(
            self.options_frame,
            values=list(self.quality_labels),
            variable=self.quality_var,
        )
        self.quality_menu.grid(row=0, column=3, padx=5, pady=10)

        self.preset_label = ctk.CTkLabel(
            self.options_frame, text=t("compressor.speed_label")
        )
        self.preset_label.grid(row=0, column=4, padx=(10, 5), pady=10)
        self.preset_var = ctk.StringVar(value="medium")
        self.preset_menu = ctk.CTkOptionMenu(
            self.options_frame, values=PRESET_VALUES, variable=self.preset_var
        )
        self.preset_menu.grid(row=0, column=5, padx=5, pady=10)

        self.suffix_label = ctk.CTkLabel(
            self.options_frame, text=t("compressor.suffix_label")
        )
        self.suffix_label.grid(row=0, column=6, padx=(10, 5), pady=10)
        self.suffix_entry = ctk.CTkEntry(self.options_frame, width=110)
        self.suffix_entry.insert(0, "_compressed")
        self.suffix_entry.grid(row=0, column=7, padx=5, pady=10)

        self.export_button = ctk.CTkButton(
            self,
            text=t("compressor.start_batch"),
            font=ctk.CTkFont(size=16, weight="bold"),
            height=40,
            command=self._start_batch,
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

    def add_files(self, file_paths):
        """Add supported media files to the queue, skipping duplicates."""
        added = 0
        for path in file_paths:
            path = os.path.abspath(path)
            if path in self.media_list:
                continue
            if not is_supported_media_file(path):
                continue
            self.media_list.append(path)
            added += 1
        if added:
            self._update_queue_display()
            self.status_label.configure(text=t("compressor.added_files", count=added))
        else:
            self.status_label.configure(text=t("compressor.no_new_files"))
        return added

    def _add_files_dialog(self):
        initial_dir = get_last_media_dir() or os.path.expanduser("~")
        try:
            filenames = filedialog.askopenfilenames(
                initialdir=initial_dir,
                title=t("compressor.select_media_files"),
                filetypes=(
                    (
                        t("compressor.media_files"),
                        "*.mp4 *.mkv *.avi *.mov *.m4v *.webm *.mp3 *.wav "
                        "*.flac *.m4a *.ogg *.aac",
                    ),
                    (t("common.all_files"), "*.*"),
                ),
            )
        except Exception as error:
            messagebox.showerror(
                t("common.file_chooser_error"),
                t("common.media_picker_error", error=error),
            )
            return
        if filenames:
            self.add_files(list(filenames))
            set_last_media_dir(os.path.dirname(filenames[0]))

    def _add_folder_dialog(self):
        initial_dir = get_last_media_dir() or os.path.expanduser("~")
        try:
            directory = filedialog.askdirectory(
                initialdir=initial_dir, title=t("compressor.select_folder_media")
            )
        except Exception as error:
            messagebox.showerror(
                t("common.folder_chooser_error"),
                t("compressor.folder_picker_error", error=error),
            )
            return
        if directory:
            found = list_media_files_from_directory(
                directory, recursive=self.recursive_var.get()
            )
            if found:
                self.add_files(found)
                set_last_media_dir(directory)
            else:
                self.status_label.configure(text=t("compressor.no_media_in_folder"))

    def _clear_queue(self):
        self.media_list = []
        self._update_queue_display()

    def _remove_item(self, index):
        self.media_list.pop(index)
        self._update_queue_display()

    def _update_queue_display(self):
        for widget in self.queue_frame.winfo_children():
            widget.destroy()

        for i, path in enumerate(self.media_list):
            row = ctk.CTkFrame(self.queue_frame)
            row.grid(row=i, column=0, padx=5, pady=2, sticky="ew")
            row.grid_columnconfigure(0, weight=1)

            lbl = ctk.CTkLabel(row, text=f"{i + 1}. {os.path.basename(path)}")
            lbl.grid(row=0, column=0, padx=10, pady=5, sticky="w")

            del_btn = ctk.CTkButton(
                row,
                text="X",
                width=30,
                fg_color="#aa0000",
                hover_color="#880000",
                command=lambda idx=i: self._remove_item(idx),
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

    def _log(self, message):
        self.after(0, lambda: self.status_label.configure(text=message.strip()))
        print(message.strip())

    def _get_output_directory(self):
        """Hub export folder if set, else the first queued file's folder."""
        export_root = self.shared_state.get("export_path")
        if export_root:
            return export_root
        if self.media_list:
            return os.path.dirname(self.media_list[0])
        return os.path.join(os.getcwd(), COMPRESSOR_OUTPUT_NAME)

    def _start_batch(self):
        if self.is_processing:
            return

        if not self.media_list:
            messagebox.showerror(t("common.error"), t("compressor.add_files_first_gui"))
            return

        out_dir = self._get_output_directory()

        valid, err = validate_output_path(out_dir)
        if not valid:
            messagebox.showerror(t("common.error"), err)
            return

        success, err = ensure_output_dir_verbose(out_dir)
        if not success:
            messagebox.showerror(
                t("common.error"),
                t("common.could_not_create_output_dir", error=err),
            )
            return

        out_format = self.format_var.get() or "mp4"
        quality_key = self.quality_labels.get(self.quality_var.get(), "balanced")
        profile = QUALITY_PROFILES.get(quality_key, QUALITY_PROFILES["balanced"])
        preset = self.preset_var.get() or "medium"
        suffix = self.suffix_entry.get().strip() or "_compressed"

        settings = {
            "out_format": out_format,
            "crf": int(profile["crf"]),
            "video_codec": str(profile["video_codec"]),
            "audio_bitrate": str(profile["audio_bitrate"]),
            "preset": preset,
            "suffix": suffix,
        }

        self.is_processing = True
        self.export_button.configure(state="disabled")
        self.add_files_button.configure(state="disabled")
        self.add_folder_button.configure(state="disabled")
        self.clear_button.configure(state="disabled")
        self.progress_bar.set(0)

        threading.Thread(
            target=self._run_processing,
            args=(list(self.media_list), out_dir, settings),
            daemon=True,
        ).start()

    def _run_processing(self, queue, out_dir, settings):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            self._batch_result = loop.run_until_complete(
                self._process_async(queue, out_dir, settings)
            )
        finally:
            loop.close()
            self.is_processing = False
            self.after(0, self._on_processing_finished)

    async def _process_async(self, queue, out_dir, settings):
        total = len(queue)
        completed = 0
        failed = 0
        not_smaller = 0

        for idx, input_path in enumerate(queue, start=1):
            out_name = build_output_filename(
                input_path,
                suffix=settings["suffix"],
                extension=f".{settings['out_format']}",
            )
            out_path = os.path.join(out_dir, out_name)

            cmd = build_transcode_command(
                input_path=input_path,
                output_path=out_path,
                crf=settings["crf"],
                preset=settings["preset"],
                video_codec=settings["video_codec"],
                audio_bitrate=settings["audio_bitrate"],
                emit_progress=True,
            )

            input_duration = await get_video_duration(input_path)

            def update_file_progress(ratio, idx=idx, input_path=input_path):
                global_ratio = ((idx - 1) + ratio) / total
                self.after(0, lambda p=global_ratio: self.progress_bar.set(p))
                self._log(
                    t(
                        "compressor.processing_with_percent",
                        current=idx,
                        total=total,
                        name=os.path.basename(input_path),
                        percent=int(global_ratio * 100),
                    )
                )

            self._log(
                t(
                    "compressor.processing",
                    current=idx,
                    total=total,
                    name=os.path.basename(input_path),
                )
            )
            success = await run_ffmpeg_with_progress(
                cmd,
                self._log,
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

            progress = idx / total
            self.after(0, lambda p=progress: self.progress_bar.set(p))

        return {
            "completed": completed,
            "failed": failed,
            "not_smaller": not_smaller,
            "total": total,
        }

    def _on_processing_finished(self):
        self.export_button.configure(state="normal")
        self.add_files_button.configure(state="normal")
        self.add_folder_button.configure(state="normal")
        self.clear_button.configure(state="normal")

        result = getattr(self, "_batch_result", None) or {}
        completed = result.get("completed", 0)
        failed = result.get("failed", 0)
        not_smaller = result.get("not_smaller", 0)
        total = result.get("total", 0)

        if failed == 0 and not_smaller == 0:
            messagebox.showinfo(
                t("common.success"),
                t("compressor.batch_success", completed=completed, total=total),
            )
            self.status_label.configure(text=t("common.ready"))
        elif failed == 0:
            messagebox.showwarning(
                t("compressor.completed_with_notes"),
                t(
                    "compressor.batch_notes",
                    completed=completed,
                    total=total,
                    not_smaller=not_smaller,
                ),
            )
            self.status_label.configure(
                text=t("compressor.done_not_smaller", not_smaller=not_smaller)
            )
        else:
            messagebox.showwarning(
                t("compressor.completed_with_errors"),
                t(
                    "compressor.batch_errors",
                    completed=completed,
                    failed=failed,
                    not_smaller=not_smaller,
                ),
            )
            self.status_label.configure(
                text=t("compressor.done_with_errors", failed=failed)
            )
        self.progress_bar.set(0)
