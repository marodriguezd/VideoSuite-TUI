# VideoSuite TUI v0.4.2

VideoSuite gets its own face. Every executable in this release ships
with the suite's new application icon — an editor timeline with a cut:
a dark-green bar with three segments in mint and light green, a white
playhead triangle over the cut point and an orange marker on the cut
line, on a slate background. Until now the downloads carried
PyInstaller's default icon; the Windows, macOS and Linux builds now
carry the timeline icon in the file manager, the dock and the taskbar,
so the suite is recognizable wherever it lands.

The icon is drawn from a vector master kept in the repository, and the
platform files (.ico, .icns and PNG) are generated from it, so the
three builds cannot drift apart.

Nothing else changes in this release: the four tools (Clipper,
Splitter, Merger, Compressor), the tabbed interface repaired in
v0.4.1 and the Linux build fixed for current LTS desktops all carry
over unchanged, in the TUI and the desktop GUI, in six languages.

Requirements: FFmpeg is NOT bundled: install ffmpeg and ffprobe with
your system package manager before running the suite.
