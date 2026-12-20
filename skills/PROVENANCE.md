# Provenance

Vendored 2026-12-20 by the maintainer's order: this set is part of
the project (AGENTS.md, section "The project's skill set"), not an
external extra. Licences were verified against each source
repository's own licence file at vendoring time, each source is
pinned at its newest current revision, and every vendored file is
byte-identical to that revision.

| Skills | Source | Revision | Licence |
|---|---|---|---|
| uv-package-manager, python-testing-patterns, python-code-style, python-anti-patterns, python-error-handling, python-design-patterns, architecture-decision-records, changelog-automation, code-review-excellence, git-advanced-workflows, avoid-ai-writing | https://github.com/wshobson/agents | ec7a90c03fcb6a453bf79e14de611b23d04c1c53 | MIT (LICENSE.wshobson-agents) |
| textual-tui | https://github.com/aperepel/textual-tui-skill | aea315117689ca321073532a148549fd8f42d334 | MIT (LICENSE.aperepel-textual-tui) |
| ffmpeg-video-editor | https://github.com/bryanwhl/ffmpeg-video-editor | d5c3ee6e9896fdabccd4e8b5d68149252bbb682c | MIT (LICENSE.bryanwhl-ffmpeg-video-editor) |

Why these sources carry the set:

- The wshobson Python layer matches this project's real work: uv
  (the house package manager), pytest patterns for the suite, code
  style under the ruff gate, error handling for the FFmpeg runner,
  and design patterns for the logic/UI split this codebase already
  follows. Its five stack-agnostic skills map onto the repo's
  recurring non-code work: ADRs, the `RELEASE_NOTES.md` changelog
  practice, PR review, the git-over-SSH merge protocol, and the
  no-AI-slop rule for the six READMEs and the release notes.
- `textual-tui` is the production-shaped Textual reference —
  widgets, layouts, TCSS, reactives, thread workers for long
  operations and Pilot testing — which is the TUI's whole surface.
- `ffmpeg-video-editor` covers exactly the four operations this
  suite performs (probe, trim, concatenate, compress) plus the
  codec and filter references behind them, as command-construction
  knowledge the logic layer can be checked against.

Notes on what is deliberately not in this set:

- **CustomTkinter has no vendored skill.** The one dedicated skill
  found (kenvindev/customtkinter-skill) publishes **no licence file
  at all** in its repository, so it cannot be vendored under the
  licence-verification rule. It is the first candidate to re-vendor
  if a licence appears; re-check on every skills pass. GUI work
  meanwhile follows AGENTS.md and the codebase's own patterns.
- **PyInstaller has no vendored skill either.** No dedicated skill
  exists in the audited sources; the closest packaging skill
  (affaan-m/ECC's `generating-python-installer`) targets Nuitka and
  Inno Setup, a different packager. Packaging knowledge for this
  project lives in `packaging/build.py` and AGENTS.md.
- **FFmpeg alternatives were rejected on shape, not licence:**
  n0an/ffmpeg-skill's repository is archived, so it has no current
  revision to pin; kajisho5/ffmpeg-skill is a tool suite with its
  own scripts and MCP server — a competing engine, not guidance —
  and this app builds its commands in its own logic layer;
  calesthio/openmontage's ffmpeg skill is Remotion-specific.
- **Textual alternatives:** johnlarkin1's `textual` skill sits in a
  repository with no licence; ypares' `textual-builder` is a
  scaffolding guide pinned to an old Textual version, where
  aperepel's covers the production patterns this app uses.
- **The rest of wshobson's python-development plugin** targets web
  services (async APIs, background jobs, configuration,
  observability, resilience, performance profiling) or PyPI
  publishing (`python-packaging`); this app is a desktop program
  that ships PyInstaller binaries. `python-project-structure`
  would compete with the layout AGENTS.md already fixes, and
  `python-type-safety` prescribes a mypy/pyright gate this project
  does not run — it becomes a candidate if a type checker is
  adopted. From github/awesome-copilot, `pytest-coverage` (no
  coverage gate in the gauntlet) and `ruff-recursive-fix` (a
  fix-on-loop workflow at odds with the zero-findings discipline)
  were considered and not taken; its other Python skills are
  cloud-shaped.

Update by re-vendoring from upstream and bumping the revision here;
do not edit a vendored skill in place — local adaptations belong in
AGENTS.md or in a project-owned skill under a different name.
