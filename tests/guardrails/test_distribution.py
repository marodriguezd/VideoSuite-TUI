"""Guardrails: standalone-executable distribution.

The executables are built by PyInstaller from ``packaging/build.py`` and
published by ``.github/workflows/release.yml`` as pre-releases. FFmpeg is
a declared system requirement, never bundled — the release notes must
keep saying so, out loud.
"""

import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "release.yml"
BUILD_SCRIPT = REPO_ROOT / "packaging" / "build.py"
RELEASE_NOTES = REPO_ROOT / "packaging" / "RELEASE_NOTES.md"


def _workflow() -> str:
    return WORKFLOW.read_text(encoding="utf-8")


def test_release_workflow_and_build_script_exist():
    assert WORKFLOW.is_file()
    assert BUILD_SCRIPT.is_file()
    assert RELEASE_NOTES.is_file()


def test_build_script_uses_pyinstaller_on_the_real_entry_point():
    script = BUILD_SCRIPT.read_text(encoding="utf-8")
    assert "PyInstaller" in script
    assert '"main.py"' in script or "'main.py'" in script
    assert "--onefile" in script


def test_workflow_builds_on_all_three_desktop_oses():
    workflow = _workflow()
    for os_name in ("ubuntu-latest", "windows-latest", "macos-latest"):
        assert os_name in workflow, f"release workflow misses {os_name}"


def test_workflow_installs_the_package_extra_from_the_lock():
    with (REPO_ROOT / "pyproject.toml").open("rb") as fh:
        project = tomllib.load(fh)["project"]
    package_deps = project["optional-dependencies"]["package"]
    assert len(package_deps) == 1
    assert package_deps[0].startswith("pyinstaller==")
    assert "uv sync --locked --extra package" in _workflow(), (
        "the release workflow must install pyproject's [package] extra "
        "from uv.lock via `uv sync --locked` (the lock itself is pinned "
        "against pyproject by test_packaging.py)"
    )


def test_workflow_smoke_tests_the_built_executable():
    workflow = _workflow()
    assert "--help" in workflow, "no smoke step runs the built binary"
    build_at = workflow.index("packaging/build.py")
    smoke_at = workflow.index("--help")
    upload_at = workflow.index("upload-artifact")
    assert build_at < smoke_at < upload_at, (
        "the smoke step must run the built executable before upload"
    )


def test_releases_are_always_prereleases():
    assert "--prerelease" in _workflow()


def test_release_notes_declare_ffmpeg_as_an_external_requirement():
    notes = RELEASE_NOTES.read_text(encoding="utf-8")
    assert "NOT" in notes and "bundled" in notes
    assert "ffmpeg" in notes.lower()
