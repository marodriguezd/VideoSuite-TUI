"""Tests for UI preferences persistence."""

from ui.preferences import (
    DEFAULT_SPLITTER_MODE,
    get_last_media_dir,
    get_splitter_mode,
    load_preferences,
    save_preferences,
    set_last_media_dir,
    set_splitter_mode,
)


def test_load_preferences_missing_file(tmp_path):
    pref_path = tmp_path / "missing.json"
    assert load_preferences(str(pref_path)) == {}


def test_save_and_load_preferences(tmp_path):
    pref_path = tmp_path / "prefs.json"
    data = {"splitter_mode": "count", "other": True}
    assert save_preferences(data, str(pref_path))
    assert load_preferences(str(pref_path)) == data


def test_get_splitter_mode_default_when_missing(tmp_path):
    pref_path = tmp_path / "missing.json"
    assert get_splitter_mode(str(pref_path)) == DEFAULT_SPLITTER_MODE


def test_get_splitter_mode_fallback_on_invalid_value(tmp_path):
    pref_path = tmp_path / "prefs.json"
    assert save_preferences({"splitter_mode": "invalid"}, str(pref_path))
    assert get_splitter_mode(str(pref_path)) == DEFAULT_SPLITTER_MODE


def test_set_splitter_mode_and_reload(tmp_path):
    pref_path = tmp_path / "prefs.json"
    assert set_splitter_mode("count", str(pref_path))
    assert get_splitter_mode(str(pref_path)) == "count"
    assert set_splitter_mode("time", str(pref_path))
    assert get_splitter_mode(str(pref_path)) == "time"


def test_set_splitter_mode_rejects_invalid_value(tmp_path):
    pref_path = tmp_path / "prefs.json"
    assert not set_splitter_mode("foo", str(pref_path))


def test_get_last_media_dir_returns_none_when_missing(tmp_path):
    pref_path = tmp_path / "prefs.json"
    assert get_last_media_dir(str(pref_path)) is None


def test_set_last_media_dir_and_reload(tmp_path):
    pref_path = tmp_path / "prefs.json"
    media_dir = tmp_path / "media"
    media_dir.mkdir()

    assert set_last_media_dir(str(media_dir), str(pref_path))
    assert get_last_media_dir(str(pref_path)) == str(media_dir)


def test_get_last_media_dir_returns_none_when_not_a_directory(tmp_path):
    pref_path = tmp_path / "prefs.json"
    file_path = tmp_path / "video.mp4"
    file_path.write_text("x", encoding="utf-8")

    assert save_preferences({"last_media_dir": str(file_path)}, str(pref_path))
    assert get_last_media_dir(str(pref_path)) is None


def test_get_last_media_dir_returns_none_when_directory_not_exists(tmp_path):
    pref_path = tmp_path / "prefs.json"
    missing_dir = tmp_path / "does-not-exist"

    assert save_preferences({"last_media_dir": str(missing_dir)}, str(pref_path))
    assert get_last_media_dir(str(pref_path)) is None


class TestCorruptionSafety:
    """Audit 2026-12-14, high #6: corrupt JSON is backed up, never
    silently swallowed and overwritten; saves are atomic."""

    def test_corrupt_json_is_backed_up_and_load_returns_empty(self, tmp_path):
        pref_path = tmp_path / "preferences.json"
        pref_path.write_text("{not valid json", encoding="utf-8")

        assert load_preferences(str(pref_path)) == {}

        backups = list(tmp_path.glob("preferences.json.corrupt-*"))
        assert len(backups) == 1
        assert backups[0].read_text(encoding="utf-8") == "{not valid json"
        assert not pref_path.exists()

    def test_save_after_corruption_keeps_the_backup(self, tmp_path):
        pref_path = tmp_path / "preferences.json"
        pref_path.write_text("garbage!!!", encoding="utf-8")
        load_preferences(str(pref_path))

        assert save_preferences({"language": "es"}, str(pref_path))
        assert load_preferences(str(pref_path)) == {"language": "es"}
        backups = list(tmp_path.glob("preferences.json.corrupt-*"))
        assert len(backups) == 1
        assert backups[0].read_text(encoding="utf-8") == "garbage!!!"

    def test_non_dict_json_is_not_treated_as_corruption(self, tmp_path):
        pref_path = tmp_path / "preferences.json"
        pref_path.write_text("[1, 2, 3]", encoding="utf-8")

        assert load_preferences(str(pref_path)) == {}
        assert pref_path.exists()
        assert not list(tmp_path.glob("*.corrupt-*"))

    def test_save_leaves_no_temp_files(self, tmp_path):
        pref_path = tmp_path / "preferences.json"
        assert save_preferences({"a": 1}, str(pref_path))
        assert [p.name for p in tmp_path.iterdir()] == ["preferences.json"]

    def test_save_with_bare_filename(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        assert save_preferences({"a": 1}, "prefs.json")
        assert load_preferences("prefs.json") == {"a": 1}


def test_load_preferences_falls_back_to_legacy_path(tmp_path, monkeypatch):
    """ES5: an empty idiomatic location reads the legacy file."""
    import ui.preferences as preferences

    new_path = tmp_path / "new" / "preferences.json"
    legacy_path = tmp_path / "legacy" / "preferences.json"
    legacy_path.parent.mkdir(parents=True)
    legacy_path.write_text('{"splitter_mode": "count"}', encoding="utf-8")
    monkeypatch.setattr(preferences, "get_preferences_path", lambda: str(new_path))
    monkeypatch.setattr(
        preferences, "_legacy_preferences_path", lambda: str(legacy_path)
    )
    assert preferences.load_preferences() == {"splitter_mode": "count"}


def test_load_preferences_prefers_the_idiomatic_path(tmp_path, monkeypatch):
    """ES5: when both exist, the idiomatic location wins."""
    import ui.preferences as preferences

    new_path = tmp_path / "new" / "preferences.json"
    legacy_path = tmp_path / "legacy" / "preferences.json"
    new_path.parent.mkdir(parents=True)
    legacy_path.parent.mkdir(parents=True)
    new_path.write_text('{"splitter_mode": "time"}', encoding="utf-8")
    legacy_path.write_text('{"splitter_mode": "count"}', encoding="utf-8")
    monkeypatch.setattr(preferences, "get_preferences_path", lambda: str(new_path))
    monkeypatch.setattr(
        preferences, "_legacy_preferences_path", lambda: str(legacy_path)
    )
    assert preferences.load_preferences() == {"splitter_mode": "time"}
