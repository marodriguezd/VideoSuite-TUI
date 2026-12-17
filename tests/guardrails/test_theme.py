"""Guardrail: both interfaces carry Verdigris, the fleet's house theme.

The values are the ones sampled from the real Project Mountain render
on 17 Dec 2026 (background #11131A, surface #1A1B23, primary #A5D48B,
secondary #85D7AE, tertiary #FFB86A, primaryContainer #295017). If a
future change recolors either interface away from the sampled table,
this test is the mechanism that notices.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

DARK = 1  # CustomTkinter theme colors are [light, dark] pairs.


def test_gui_theme_file_carries_the_sampled_dark_values():
    theme = json.loads((SRC / "ui" / "gui" / "verdigris_theme.json").read_text())
    assert theme["CTk"]["fg_color"][DARK] == "#11131A"
    assert theme["CTkFrame"]["fg_color"][DARK] == "#1A1B23"
    assert theme["CTkButton"]["fg_color"][DARK] == "#A5D48B"
    assert theme["CTkButton"]["text_color"][DARK] == "#123802"
    assert theme["CTkEntry"]["fg_color"][DARK] == "#33343C"
    assert theme["CTkOptionMenu"]["fg_color"][DARK] == "#295017"
    assert theme["CTkOptionMenu"]["text_color"][DARK] == "#C0F0A5"


def test_gui_shell_loads_verdigris_not_the_stock_blue():
    app = (SRC / "ui" / "gui" / "app.py").read_text()
    assert "verdigris_theme.json" in app
    assert '"blue"' not in app
    assert "#8fc4ff" not in app  # the old stock-blue selection is gone


def test_tui_registers_the_verdigris_theme():
    from ui.theme import VERDIGRIS_THEME

    assert VERDIGRIS_THEME.name == "verdigris"
    assert VERDIGRIS_THEME.background == "#11131A"
    assert VERDIGRIS_THEME.surface == "#1A1B23"
    assert VERDIGRIS_THEME.primary == "#A5D48B"
    assert VERDIGRIS_THEME.secondary == "#85D7AE"
    assert VERDIGRIS_THEME.accent == "#FFB86A"
    app = (SRC / "ui" / "app.py").read_text()
    assert "register_theme(VERDIGRIS_THEME)" in app
    assert 'self.theme = "verdigris"' in app
