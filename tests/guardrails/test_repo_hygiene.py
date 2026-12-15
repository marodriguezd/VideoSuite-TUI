"""Guardrails: public-repo hygiene and the gauntlet wiring.

These tests mechanically enforce house rules that used to live only in
prose: the public repo carries public docs only, and CI verifies changes
by running the one gauntlet command — nothing else.
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# The only Markdown files allowed at the repository root. Internal
# planning docs (PRDs, progress diaries) live outside the public repo.
ALLOWED_ROOT_MARKDOWN = {
    "README.md",
    "README_ES.md",
    "README_DE.md",
    "README_FR.md",
    "README_IT.md",
    "README_ZH.md",
    "AGENTS.md",
}


def test_no_internal_docs_at_repo_root():
    root_markdown = {p.name for p in REPO_ROOT.glob("*.md")}
    unexpected = root_markdown - ALLOWED_ROOT_MARKDOWN
    assert not unexpected, (
        f"Unexpected Markdown at repo root: {sorted(unexpected)}. "
        "Internal docs live outside the public repo."
    )


def test_prd_is_not_in_the_repo():
    assert not (REPO_ROOT / "prd.md").exists()


def test_gitignore_covers_internal_docs():
    gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    entries = {line.strip() for line in gitignore.splitlines()}
    assert "prd.md" in entries


def test_gauntlet_script_exists_and_is_executable():
    gauntlet = REPO_ROOT / "gauntlet.sh"
    assert gauntlet.is_file()
    assert gauntlet.stat().st_mode & 0o111, "gauntlet.sh must be executable"


def test_ci_runs_the_gauntlet_and_nothing_else():
    ci = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "./gauntlet.sh" in ci
    # CI must not bypass the gauntlet with its own pytest invocation.
    assert "pytest" not in ci
