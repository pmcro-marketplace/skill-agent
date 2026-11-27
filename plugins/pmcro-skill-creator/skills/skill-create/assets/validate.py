#!/usr/bin/env python3
"""Validate the generated skill package."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
assert (root / "SKILL.md").is_file()
for name in ("scripts", "references", "assets"):
    assert any(p.is_file() for p in (root / name).rglob("*"))
print("PASS: four-artifact skill package")
