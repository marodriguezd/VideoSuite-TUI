# VideoSuite TUI v0.4.3

VideoSuite puts on Verdigris, the fleet's house theme. Both interfaces
now wear the palette sampled from Project Mountain: a deep slate
background (#11131A), slate cards (#1A1B23), a light-green primary
(#A5D48B), mint secondary (#85D7AE) and a warm orange tertiary
(#FFB86A), with selections resting on the dark-green container
(#295017).

In the desktop GUI the stock blue CustomTkinter theme is gone: buttons,
fields, menus, checkboxes, sliders and progress bars all draw from a
registered Verdigris theme, the sidebar's selected entry sits on the
green container, and the small delete buttons trade their raw red for
the theme's error family. In the terminal interface the suite registers
the same palette as a Textual theme, so tabs, panels, inputs and
scrollbars match the GUI instead of Textual's default blue-grey.

The application icon introduced in v0.4.2 and the four tools (Clipper,
Splitter, Merger, Compressor) carry over unchanged, in six languages.

Requirements: FFmpeg is NOT bundled: install ffmpeg and ffprobe with
your system package manager before running the suite.
