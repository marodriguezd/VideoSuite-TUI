VideoSuite TUI v0.4.1 is a maintenance release. It restores the four tools in the terminal interface and rebuilds the Linux executable for ordinary desktop systems.

### Fixed

- The Clipper, Splitter, Merger and Compressor tabs are back in the TUI. A composition bug in the Hub nested the four tool panes inside the Hub pane itself, so only the Hub tab registered and `--tool` startup crashed with a `ValueError`. All five panes are now direct children of the tab container, and a new guardrail suite verifies that every tab registers, activates and opens via `--tool`.
- The Linux executable is built on Ubuntu 22.04 (glibc 2.35) instead of the newest runner image (glibc 2.42). The v0.4.0 binary refused to start on Ubuntu 24.04; this one runs on any system with glibc 2.35 or newer.
- Failed exports in Clipper, Splitter and Merger are counted and reported as partial failures instead of being announced as fully successful.
- Preferences are written atomically, and a corrupted preferences file is kept as a timestamped backup instead of being silently discarded.
- The folder picker closes with Escape, status messages no longer stack timers, relative output paths validate correctly, negative timestamps are rejected, and FFmpeg failures show its error tail.

### Downloads

Standalone executables for Windows, macOS (Apple Silicon) and Linux, each with the TUI, the GUI (`--gui`) and the CLI in one file. FFmpeg is NOT bundled: install the system `ffmpeg` and `ffprobe` and keep them on your `PATH`.
