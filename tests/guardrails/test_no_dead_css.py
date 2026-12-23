"""No dead TCSS: Textual only reads ``CSS`` from App and Screen classes.

Textual 8 warns that ``'<Class>.CSS' will be ignored`` for any other
widget (textual/widget.py) — widget styling goes through
``DEFAULT_CSS``. This project carried a full custom TCSS layer on
its Container screens for a long time without any of it ever
rendering; Miguel's decision (fineness D4, 23 Dec 2026) was to
delete it and keep the look the registered Verdigris theme and the
widgets' own defaults produce. This guardrail keeps the layer from
growing back unnoticed.
"""

import ast
from pathlib import Path

UI_ROOT = Path(__file__).resolve().parents[2] / "src" / "ui"
CSS_HOSTS = {"App", "Screen", "ModalScreen"}


def _base_name(base: ast.expr) -> str:
    while isinstance(base, ast.Subscript):  # e.g. ModalScreen[str | None]
        base = base.value
    if isinstance(base, ast.Name):
        return base.id
    if isinstance(base, ast.Attribute):
        return base.attr
    return ""


def _css_assignments(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if not isinstance(node, ast.ClassDef):
            continue
        bases = {_base_name(base) for base in node.bases}
        for stmt in node.body:
            if isinstance(stmt, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "CSS"
                for target in stmt.targets
            ):
                yield node.name, bases


def test_css_lives_only_on_app_and_screen_classes():
    offenders = []
    for path in sorted(UI_ROOT.rglob("*.py")):
        for class_name, bases in _css_assignments(path):
            if not bases & CSS_HOSTS:
                offenders.append(f"{path.name}:{class_name}")
    assert not offenders, (
        "CSS on a non-App/Screen class is silently ignored by Textual; "
        f"use DEFAULT_CSS or move it to the App: {offenders}"
    )
