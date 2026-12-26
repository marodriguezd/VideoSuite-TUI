"""User preferences persistence for UI features."""

from __future__ import annotations

import contextlib
import json
import os
import sys
import tempfile
from datetime import datetime
from typing import Any

from i18n import SUPPORTED_LOCALES

DEFAULT_SPLITTER_MODE = "time"
VALID_SPLITTER_MODES = {"time", "count"}
# One source of truth for the closed language set (escoba P2):
# i18n owns SUPPORTED_LOCALES; preferences only validates against it.
VALID_LANGUAGES = set(SUPPORTED_LOCALES)


def _legacy_preferences_path() -> str:
    """The pre-ES5 location: ``~/.config`` on every platform."""
    return os.path.expanduser("~/.config/video-slice-tui/preferences.json")


def get_preferences_path() -> str:
    """Return the preferences file path, idiomatic per platform.

    Escoba ES5 (Miguel's verdict, 25 Dec 2026): Windows keeps its
    settings under %APPDATA%, macOS under ~/Library/Application
    Support, Linux under $XDG_CONFIG_HOME or ~/.config — which is
    exactly the legacy path, so Linux users see no change. Loads
    fall back to the legacy location when the idiomatic one has
    no file yet (see load_preferences), so nobody loses settings.
    """
    if sys.platform == "win32":
        base = os.environ.get("APPDATA") or os.path.expanduser("~/AppData/Roaming")
    elif sys.platform == "darwin":
        base = os.path.expanduser("~/Library/Application Support")
    else:
        base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(base, "video-slice-tui", "preferences.json")


def _backup_corrupt_file(pref_path: str) -> None:
    """Move an unparseable preferences file aside instead of losing it.

    The backup keeps the original bytes next to the preferences file so
    a corrupt JSON never gets silently swallowed and then overwritten
    by the next save.
    """
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    with contextlib.suppress(OSError):
        os.replace(pref_path, f"{pref_path}.corrupt-{stamp}")


def load_preferences(path: str | None = None) -> dict[str, Any]:
    """Load preferences from disk.

    A missing file yields ``{}``. A file that does not parse is first
    backed up (see ``_backup_corrupt_file``) and then yields ``{}``, so
    the app keeps running without destroying the stored settings.
    """
    pref_path = path or get_preferences_path()
    if path is None and not os.path.exists(pref_path):
        # ES5 migration: the idiomatic location is empty but the
        # legacy one still holds the user's settings — read those.
        legacy = _legacy_preferences_path()
        if legacy != pref_path and os.path.exists(legacy):
            pref_path = legacy
    try:
        with open(pref_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError, UnicodeDecodeError:
        _backup_corrupt_file(pref_path)
        return {}
    except OSError:
        return {}
    return data if isinstance(data, dict) else {}


def save_preferences(preferences: dict[str, Any], path: str | None = None) -> bool:
    """Save preferences to disk, atomically.

    The JSON goes to a temporary file in the same directory and is
    moved over the real one with ``os.replace``, so a crash mid-write
    can never leave a half-written (corrupt) preferences file behind.
    """
    pref_path = path or get_preferences_path()
    directory = os.path.dirname(pref_path) or "."
    tmp_path: str | None = None
    try:
        os.makedirs(directory, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            dir=directory,
            prefix=".preferences-",
            suffix=".tmp",
            delete=False,
        ) as f:
            tmp_path = f.name
            json.dump(preferences, f, indent=2, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, pref_path)
        return True
    except Exception:
        if tmp_path and os.path.exists(tmp_path):
            with contextlib.suppress(OSError):
                os.remove(tmp_path)
        return False


def get_splitter_mode(path: str | None = None) -> str:
    """Get persisted splitter mode."""
    prefs = load_preferences(path)
    mode = prefs.get("splitter_mode", DEFAULT_SPLITTER_MODE)
    return mode if mode in VALID_SPLITTER_MODES else DEFAULT_SPLITTER_MODE


def set_splitter_mode(mode: str, path: str | None = None) -> bool:
    """Persist splitter mode."""
    if mode not in VALID_SPLITTER_MODES:
        return False

    prefs = load_preferences(path)
    prefs["splitter_mode"] = mode
    return save_preferences(prefs, path)


def get_language(path: str | None = None) -> str | None:
    """Get the persisted UI language, or None if unset/invalid."""
    prefs = load_preferences(path)
    language = prefs.get("language")
    return language if language in VALID_LANGUAGES else None


def set_language(language: str, path: str | None = None) -> bool:
    """Persist the UI language."""
    if language not in VALID_LANGUAGES:
        return False

    prefs = load_preferences(path)
    prefs["language"] = language
    return save_preferences(prefs, path)


def clear_language(path: str | None = None) -> bool:
    """Remove the persisted UI language (back to system resolution)."""
    prefs = load_preferences(path)
    prefs.pop("language", None)
    return save_preferences(prefs, path)


def get_last_media_dir(path: str | None = None) -> str | None:
    """Get the last used media directory if it is still valid."""
    prefs = load_preferences(path)
    media_dir = prefs.get("last_media_dir")
    if not isinstance(media_dir, str):
        return None
    if os.path.isdir(media_dir):
        return media_dir
    return None


def set_last_media_dir(directory: str, path: str | None = None) -> bool:
    """Persist the last used media directory."""
    if not directory or not isinstance(directory, str):
        return False

    if not os.path.isdir(directory):
        return False

    prefs = load_preferences(path)
    prefs["last_media_dir"] = directory
    return save_preferences(prefs, path)
