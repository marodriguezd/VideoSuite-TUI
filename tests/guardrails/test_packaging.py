"""Guardrails: dependency pinning and version coherence.

House standard: dependencies are pinned to exact, fully stable versions,
and the release tag is the pyproject version with a ``v`` prefix.
"""

import re
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

EXACT_PIN = re.compile(r"^[A-Za-z0-9_.\-]+==\S+$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


def _pyproject() -> dict:
    with (REPO_ROOT / "pyproject.toml").open("rb") as fh:
        return tomllib.load(fh)


def test_runtime_dependencies_are_exactly_pinned():
    deps = _pyproject()["project"]["dependencies"]
    unpinned = [d for d in deps if not EXACT_PIN.match(d)]
    assert not unpinned, f"Dependencies without an exact == pin: {unpinned}"


def test_test_dependencies_are_exactly_pinned():
    deps = _pyproject()["project"]["optional-dependencies"]["test"]
    unpinned = [d for d in deps if not EXACT_PIN.match(d)]
    assert not unpinned, f"Test dependencies without an exact == pin: {unpinned}"


def test_uv_lock_matches_the_pins():
    """CI installs with `uv sync --locked`; the lock must carry the pins."""
    with (REPO_ROOT / "uv.lock").open("rb") as fh:
        lock = tomllib.load(fh)
    locked = {
        pkg["name"].lower().replace("-", "_"): pkg["version"] for pkg in lock["package"]
    }
    project = _pyproject()["project"]
    declared = (
        list(project["dependencies"])
        + list(project["optional-dependencies"]["test"])
        + list(project["optional-dependencies"]["package"])
    )
    mismatched = []
    for dep in declared:
        name, _, version = dep.partition("==")
        if locked.get(name.lower().replace("-", "_")) != version:
            mismatched.append(dep)
    assert not mismatched, f"Declared pins not locked at that version: {mismatched}"


def test_version_is_semver():
    version = _pyproject()["project"]["version"]
    assert SEMVER.match(version), f"Version is not plain semver: {version}"


def test_agents_md_documents_the_tag_convention():
    agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "`v<major>.<minor>.<patch>`" in agents
