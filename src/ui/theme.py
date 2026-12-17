"""Verdigris, the fleet's house theme, for the Textual interface.

Values sampled from the real Project Mountain render (the fleet's
reference build) on 17 Dec 2026: background #11131A, surface #1A1B23,
primary #A5D48B, secondary #85D7AE, tertiary #FFB86A and the
primaryContainer #295017 used for selections. The desktop GUI carries
the same palette in ``ui/gui/verdigris_theme.json``.
"""

from textual.theme import Theme

VERDIGRIS_THEME = Theme(
    name="verdigris",
    primary="#A5D48B",
    secondary="#85D7AE",
    accent="#FFB86A",
    foreground="#FFFFFF",
    background="#11131A",
    surface="#1A1B23",
    panel="#24282B",
    success="#A5D48B",
    warning="#FFB86A",
    error="#FFB4AB",
    dark=True,
    variables={
        "border": "#545560",
        "border-blur": "#33343C",
        "block-cursor-background": "#295017",
        "block-cursor-foreground": "#C0F0A5",
        "block-cursor-text-style": "none",
        "input-cursor-foreground": "#A5D48B",
        "input-selection-background": "#295017",
        "link-color": "#85D7AE",
        "link-hover-color": "#A5D48B",
        "scrollbar": "#33343C",
        "scrollbar-hover": "#545560",
        "scrollbar-active": "#A5D48B",
        "text-muted": "#C4C5D6",
        "text-disabled": "#545560",
    },
)
