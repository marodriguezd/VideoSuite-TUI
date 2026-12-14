"""Utilities for output path handling."""

import errno
import os

from i18n import t


def get_default_output_path(source_path: str | None, folder_name: str) -> str:
    """Get the default output directory path based on source file location."""
    if source_path:
        video_dir = os.path.dirname(source_path) or os.getcwd()
    else:
        video_dir = os.getcwd()
    return os.path.join(video_dir, folder_name)


def get_output_directory(
    custom_path: str | None, source_path: str | None, folder_name: str
) -> str:
    """Get the output directory, either custom or default."""
    if custom_path:
        return custom_path
    return get_default_output_path(source_path, folder_name)


def validate_output_path(path: str) -> tuple[bool, str]:
    """Validate that the output path (or its nearest existing parent) is writable.

    Relative paths are anchored at the current working directory first:
    without that, a not-yet-existing relative path ("clips_output",
    "foo/bar") walked its parents up to the empty string and was
    rejected as undeterminable even with a writable cwd.
    """
    check = os.path.abspath(path)
    while not os.path.exists(check):
        parent = os.path.dirname(check)
        if parent == check:
            break
        check = parent

    if os.path.exists(check):
        if not os.access(check, os.W_OK):
            return False, t("output.folder_not_writable", path=check)
        return True, ""
    return False, t("output.cannot_determine_writable", path=path)


def ensure_output_dir(path: str) -> bool:
    """Create output directory if needed. Returns True on success.

    For detailed error messages, use ensure_output_dir_verbose().
    """
    if os.path.exists(path):
        return os.access(path, os.W_OK)

    try:
        os.makedirs(path, exist_ok=True)
        return True
    except OSError:
        return False


def ensure_output_dir_verbose(path: str) -> tuple[bool, str]:
    """Create output directory if needed. Returns (success, error_message).

    Use this when you need detailed error information.
    For simple success/failure, use ensure_output_dir().
    """
    if os.path.exists(path):
        if not os.access(path, os.W_OK):
            return False, t("output.directory_not_writable", path=path)
        return True, ""

    try:
        os.makedirs(path, exist_ok=True)
        return True, ""
    except PermissionError:
        return False, t("output.permission_denied", path=path)
    except OSError as e:
        if e.errno == errno.ENOSPC:
            return False, t("output.disk_full")
        elif e.errno == errno.EROFS:
            return False, t("output.readonly_filesystem", path=path)
        else:
            return False, t("output.os_error", error=e)
