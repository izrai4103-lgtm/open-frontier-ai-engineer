#!/usr/bin/env python3
"""Validate this repository as a portable Agent Skill."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}[a-z0-9]$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter must close with ---")
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"Invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data, body


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skill = root / "SKILL.md"
    if not skill.exists():
        return ["Missing SKILL.md"]

    try:
        frontmatter, body = parse_frontmatter(skill.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report validation failure cleanly.
        return [str(exc)]

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not NAME_RE.fullmatch(name):
        errors.append("frontmatter.name must be lowercase hyphen-case and under 64 chars")
    if len(description) < 80:
        errors.append("frontmatter.description should explain what the skill does and when to use it")
    if "TODO" in body or "TODO" in description:
        errors.append("SKILL.md still contains TODO markers")
    if not (root / "agents" / "openai.yaml").exists():
        errors.append("Missing agents/openai.yaml")

    for folder in ("references", "scripts"):
        path = root / folder
        if not path.exists() or not any(path.iterdir()):
            errors.append(f"Missing non-empty {folder}/")

    for script in (root / "scripts").glob("*.py"):
        first = script.read_text(encoding="utf-8", errors="ignore").splitlines()[:1]
        if not first or not first[0].startswith("#!"):
            errors.append(f"{script.relative_to(root)} should start with a shebang")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors = validate(root)
    if errors:
        print("Skill validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Skill validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
