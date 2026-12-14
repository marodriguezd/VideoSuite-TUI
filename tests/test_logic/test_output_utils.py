"""Tests for output_utils module."""

import os

import pytest

from logic import (
    ensure_output_dir,
    ensure_output_dir_verbose,
    get_default_output_path,
    get_output_directory,
    validate_output_path,
)


class TestGetDefaultOutputPath:
    """Tests for get_default_output_path function."""

    def test_with_source_path(self, temp_dir):
        """Get output path based on source file location."""
        source = os.path.join(temp_dir, "subdir", "video.mp4")
        result = get_default_output_path(source, "output")
        expected = os.path.join(temp_dir, "subdir", "output")
        assert result == expected

    def test_with_source_path_absolute(self):
        """Get output path with absolute source path."""
        result = get_default_output_path("/home/user/videos/test.mp4", "clips")
        expected = os.path.join("/home/user/videos", "clips")
        assert result == expected or result == expected.replace("/", "\\")

    def test_custom_folder_name(self):
        """Test with custom folder name."""
        result = get_default_output_path("/path/to/video.mp4", "custom_output")
        expected = os.path.join("/path/to", "custom_output")
        assert result == expected or result == expected.replace("/", "\\")

    def test_windows_paths(self):
        """Test with Windows-style paths - on Linux this falls back to cwd."""
        # On Windows, os.path.dirname properly handles backslashes
        # On Linux, it treats the path as a relative path and uses cwd
        result = get_default_output_path(r"C:\Users\Videos\movie.mp4", "clips_output")
        # Either Windows result (on Windows) or fallback to cwd (on Linux)
        assert result.endswith("clips_output")


class TestGetOutputDirectory:
    """Tests for get_output_directory function."""

    def test_custom_path_preferred(self):
        """Custom path should be returned when provided."""
        result = get_output_directory("/custom/output", "/source/video.mp4", "default")
        assert result == "/custom/output"

    def test_fallback_to_default(self):
        """Should return default path when custom is None."""
        result = get_output_directory(None, "/source/video.mp4", "default")
        expected = os.path.join("/source", "default")
        assert result == expected or result == expected.replace("/", "\\")

    def test_both_none(self, tmp_path):
        """Should use current directory when both are None."""
        os.chdir(tmp_path)
        result = get_output_directory(None, None, "default")
        assert result == os.path.join(os.getcwd(), "default")


class TestValidateOutputPath:
    """Tests for validate_output_path function."""

    def test_existing_writable_path(self, temp_dir):
        """Validate existing writable directory."""
        valid, error = validate_output_path(temp_dir)
        assert valid is True
        assert error == ""

    def test_nonexistent_path(self, temp_dir):
        """Accept a non-existent directory whose nearest existing parent is writable.

        Contract (see validate_output_path docstring): validation checks the
        nearest existing ancestor; ensure_output_dir creates the folder at
        export time. The default output folders (clips_output/ and friends)
        normally do not exist before exporting, so rejecting a non-existent
        path would break the normal flow of every tool.
        """
        target = os.path.join(temp_dir, "does_not_exist_yet")
        valid, error = validate_output_path(target)
        assert valid is True
        assert error == ""

    def test_readonly_path(self, temp_dir):
        """Test with read-only directory (if possible on platform)."""
        valid, error = validate_output_path(temp_dir)
        assert valid is True

    def test_nested_nonexistent_path(self, temp_dir):
        """Accept a nested non-existent path under a writable ancestor.

        Same contract as test_nonexistent_path: ensure_output_dir creates
        the whole nested structure at export time, so validation only needs
        a writable existing ancestor. (The previous version of this test
        used an absolute path under /, whose result depends on the test
        runner's privileges — it fails when running as root.)
        """
        target = os.path.join(temp_dir, "a", "b", "c", "d")
        valid, error = validate_output_path(target)
        assert valid is True
        assert error == ""


class TestEnsureOutputDir:
    """Tests for ensure_output_dir function."""

    def test_create_new_directory(self, temp_dir):
        """Create new subdirectory."""
        new_path = os.path.join(temp_dir, "new_output")
        success = ensure_output_dir(new_path)
        assert success is True
        assert os.path.exists(new_path)

    def test_existing_directory(self, temp_dir):
        """Handle existing directory."""
        success = ensure_output_dir(temp_dir)
        assert success is True

    def test_nested_creation(self, temp_dir):
        """Create nested directory structure."""
        nested_path = os.path.join(temp_dir, "a", "b", "c")
        success = ensure_output_dir(nested_path)
        assert success is True
        assert os.path.exists(nested_path)

    def test_returns_bool(self, temp_dir):
        """ensure_output_dir returns bool, not tuple."""
        result = ensure_output_dir(temp_dir)
        assert isinstance(result, bool)

    def test_returns_true_on_success(self, temp_dir):
        """Returns True on success."""
        new_path = os.path.join(temp_dir, "test_dir")
        result = ensure_output_dir(new_path)
        assert result is True


class TestEnsureOutputDirVerbose:
    """Tests for ensure_output_dir_verbose function."""

    def test_returns_tuple(self, temp_dir):
        """ensure_output_dir_verbose returns tuple."""
        result = ensure_output_dir_verbose(temp_dir)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_returns_true_empty_error(self, temp_dir):
        """On success, returns (True, '')."""
        success, error = ensure_output_dir_verbose(temp_dir)
        assert success is True
        assert error == ""

    def test_creates_directory(self, temp_dir):
        """Creates directory and returns success."""
        new_path = os.path.join(temp_dir, "new_verbose_output")
        success, error = ensure_output_dir_verbose(new_path)
        assert success is True
        assert os.path.exists(new_path)


class TestValidateRelativePaths:
    """Audit high #3: a not-yet-existing relative path resolves against
    the cwd instead of being rejected as undeterminable."""

    def test_relative_folder_in_writable_cwd(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        ok, message = validate_output_path("clips_output")
        assert ok is True
        assert message == ""

    def test_nested_relative_path_in_writable_cwd(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        ok, _ = validate_output_path(os.path.join("foo", "bar"))
        assert ok is True

    @pytest.mark.skipif(os.geteuid() == 0, reason="root bypasses permission bits")
    def test_relative_path_under_unwritable_dir(self, tmp_path, monkeypatch):
        locked = tmp_path / "locked"
        locked.mkdir()
        locked.chmod(0o500)
        monkeypatch.chdir(locked)
        try:
            ok, message = validate_output_path("clips_output")
            assert ok is False
            assert message != ""
        finally:
            locked.chmod(0o700)
