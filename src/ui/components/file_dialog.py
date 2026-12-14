"""Native file selectors shared by the Textual and desktop interfaces."""

import contextlib
import os
import threading
from collections.abc import Callable

from i18n import t


def open_native_dialog(
    app,
    callback: Callable[[str | list[str]], None],
    *,
    mode: str,
    title: str,
    initialdir: str | None = None,
    fallback: Callable[[], None],
    on_error: Callable[[str], None],
) -> None:
    """Open a native Tk chooser without blocking Textual's event loop.

    If Tk cannot create a native window, switch to the in-app path prompt.
    """

    def run_dialog() -> None:
        root = None
        try:
            import tkinter as tk
            from tkinter import filedialog

            start_dir = (
                initialdir
                if initialdir and os.path.isdir(initialdir)
                else os.path.expanduser("~")
            )
            root = tk.Tk()
            root.withdraw()
            with contextlib.suppress(tk.TclError):
                root.attributes("-topmost", True)
            root.update_idletasks()
            root.lift()
            root.focus_force()

            if mode == "folder":
                selection = filedialog.askdirectory(
                    parent=root,
                    initialdir=start_dir,
                    title=title,
                )
                result = os.path.abspath(selection) if selection else None
            else:
                options = {
                    "parent": root,
                    "initialdir": start_dir,
                    "title": title,
                    "filetypes": [
                        (
                            t("dialog.video_and_audio"),
                            "*.mp4 *.mkv *.avi *.mov *.m4v *.mp3 *.wav "
                            "*.flac *.m4a *.ogg",
                        ),
                        (t("dialog.all_files"), "*.*"),
                    ],
                }
                if mode == "files":
                    selections = filedialog.askopenfilenames(**options)
                    result = [os.path.abspath(path) for path in selections] or None
                else:
                    selection = filedialog.askopenfilename(**options)
                    result = os.path.abspath(selection) if selection else None

            if result:
                if mode != "folder":
                    from ui.preferences import set_last_media_dir

                    first_path = result[0] if isinstance(result, list) else result
                    set_last_media_dir(os.path.dirname(first_path))
                app.call_from_thread(callback, result)
        except Exception as error:
            message = t("dialog.native_unavailable", error=error)
            try:
                app.call_from_thread(on_error, message)
                app.call_from_thread(fallback)
            except RuntimeError:
                pass
        finally:
            if root is not None:
                with contextlib.suppress(Exception):
                    root.destroy()

    threading.Thread(target=run_dialog, name="native-file-dialog", daemon=True).start()
