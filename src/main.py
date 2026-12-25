#!/usr/bin/env python3
"""
VideoSuite TUI - Unified entry point for all video tools.

Usage:
    python src/main.py                       # Hub with tabs
    python src/main.py --tool clipper        # Open directly in Clipper
    python src/main.py --tool splitter       # Open directly in Splitter
    python src/main.py --tool merger         # Open directly in Merger
    python src/main.py --tool compressor     # Open directly in Compressor

    python src/main.py --tool clipper --video video.mp4
"""

import argparse
import sys
import traceback

from i18n import init_locale, t
from ui import VideoSliceApp


def parse_args():
    parser = argparse.ArgumentParser(
        description="VideoSuite TUI - " + t("cli.description_suffix")
    )
    parser.add_argument(
        "--tool",
        "-t",
        choices=["clipper", "splitter", "merger", "compressor"],
        help=t("cli.tool_help"),
    )
    parser.add_argument("--video", "-v", help=t("cli.video_help"))
    parser.add_argument("--gui", "-g", action="store_true", help=t("cli.gui_help"))
    return parser.parse_args()


def main():
    init_locale()
    args = parse_args()

    tool = args.tool
    video_path = args.video

    if args.gui:
        try:
            from ui.gui.app import VideoSliceGUIApp

            app = VideoSliceGUIApp(start_tab=tool, video_path=video_path)
            app.run()
        except ModuleNotFoundError as e:
            if e.name == "tkinter" or (e.name and e.name.startswith("_tkinter")):
                print(t("cli.tkinter_missing"))
            else:
                print(t("cli.gui_deps_missing", error=e))
            sys.exit(1)
        except ImportError as e:
            print(t("cli.gui_deps_missing", error=e))
            sys.exit(1)
        except Exception as e:
            # Escoba ES4 (25 Dec 2026): a user report of a failed GUI
            # launch carried only the exception's one-liner; the
            # traceback goes to stderr so the failure is diagnosable.
            traceback.print_exc()
            print(t("cli.gui_launch_failed", error=e))
            sys.exit(1)
    else:
        app = VideoSliceApp(start_tab=tool, video_path=video_path)
        app.run()


if __name__ == "__main__":
    main()
