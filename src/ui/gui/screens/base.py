"""Shared plumbing for the CustomTkinter tool screens.

GuiScreenBase gives every tool screen the same status logging and the
same worker-thread runner. RangeExportGUI adds the full export flow
that the GUI Clipper and Splitter share verbatim — they differ only
in the output folder, two message keys and which buttons toggle —
which used to be copied in both screens (and the plumbing in all
four).
"""

import asyncio
import os
import threading
from tkinter import messagebox

import customtkinter as ctk

from i18n import t
from logic.ffmpeg_builder import build_cut_command, generate_clip_filename
from logic.ffmpeg_utils import run_ffmpeg
from logic.output_utils import ensure_output_dir_verbose, get_output_directory
from logic.time_utils import format_hhmmss


class GuiScreenBase(ctk.CTkFrame):
    """Status logging + worker-thread async runner for tool screens."""

    def _log(self, message):
        # Status goes to the on-screen label only (escoba ES3,
        # 25 Dec 2026): the old console print was invisible in the
        # packaged Windows GUI and noise on Linux.
        self.after(0, lambda: self.status_label.configure(text=message.strip()))

    def _run_async(self, coro) -> None:
        """Run ``coro`` on a daemon worker thread; finish on the UI thread."""
        threading.Thread(target=self._run_processing, args=(coro,), daemon=True).start()

    def _run_processing(self, coro):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            self._batch_result = loop.run_until_complete(coro)
        finally:
            loop.close()
            self.is_processing = False
            self.after(0, self._on_processing_finished)


class RangeExportGUI(GuiScreenBase):
    """The range-export flow shared by the GUI Clipper and Splitter."""

    OUTPUT_FOLDER = ""
    EMPTY_QUEUE_KEY = ""
    PROCESSING_KEY = ""

    def _action_buttons(self) -> list:
        """Buttons disabled while exporting and re-enabled afterwards."""
        raise NotImplementedError

    def _start_export(self):
        if self.is_processing:
            return

        video_path = self.shared_state.get("video_path")
        if not video_path or not os.path.exists(video_path):
            messagebox.showerror(t("common.error"), t("common.no_valid_video_hub"))
            return

        if not self.ranges:
            messagebox.showerror(t("common.error"), t(self.EMPTY_QUEUE_KEY))
            return

        export_root = self.shared_state.get("export_path")
        out_dir = get_output_directory(export_root, video_path, self.OUTPUT_FOLDER)

        success, err = ensure_output_dir_verbose(out_dir)
        if not success:
            messagebox.showerror(
                t("common.error"),
                t("common.could_not_create_output_dir", error=err),
            )
            return

        self.is_processing = True
        for button in self._action_buttons():
            button.configure(state="disabled")
        self.progress_bar.set(0)

        self._run_async(self._process_async(video_path, out_dir))

    async def _process_async(self, video_path, out_dir):
        total = len(self.ranges)
        completed = 0
        failed = 0
        reencode = self.precise_var.get()
        extension = os.path.splitext(video_path)[1] or ".mp4"

        for i, r in enumerate(self.ranges):
            filename = generate_clip_filename(
                r.idx,
                r.start,
                r.end,
                format_hhmmss(r.start).replace(":", "-"),
                format_hhmmss(r.end).replace(":", "-"),
                extension,
            )
            out_path = os.path.join(out_dir, filename)

            cmd = build_cut_command(
                video_path, r.start, r.duration(), out_path, reencode
            )

            message = t(self.PROCESSING_KEY, current=i + 1, total=total)
            self.after(0, lambda m=message: self._log(m))

            success = await run_ffmpeg(cmd, self._log, r.idx, out_path)
            if success:
                completed += 1
            else:
                failed += 1

            progress = (i + 1) / total
            self.after(0, lambda p=progress: self.progress_bar.set(p))

        self._export_result = (completed, failed, total, out_dir)
        if failed:
            self.after(
                0,
                lambda: self._log(
                    t(
                        "common.export_finished_with_errors",
                        completed=completed,
                        total=total,
                        failed=failed,
                        out_dir=out_dir,
                    )
                ),
            )
        else:
            self.after(0, lambda: self._log(t("common.export_finished")))

    def _on_processing_finished(self):
        for button in self._action_buttons():
            button.configure(state="normal")
        completed, failed, total, out_dir = getattr(
            self, "_export_result", (0, 0, 0, "")
        )
        if failed:
            messagebox.showwarning(
                t("common.completed_with_errors"),
                t(
                    "common.export_finished_with_errors",
                    completed=completed,
                    total=total,
                    failed=failed,
                    out_dir=out_dir,
                ),
            )
            self.status_label.configure(text=t("common.completed_with_errors"))
        else:
            messagebox.showinfo(t("common.success"), t("common.export_success"))
            self.status_label.configure(text=t("common.ready"))
        self.progress_bar.set(0)
