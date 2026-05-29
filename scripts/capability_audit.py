#!/usr/bin/env python3
"""Score an AI skill repository against advanced capability gates."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass(frozen=True)
class Check:
    name: str
    points: int
    passed: bool
    detail: str


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def exists(root: Path, relative: str) -> bool:
    return (root / relative).exists()


def audit(root: Path) -> tuple[int, list[Check]]:
    skill_text = read(root / "SKILL.md")
    reference_files = sorted((root / "references").glob("*.md")) if (root / "references").exists() else []
    script_files = sorted((root / "scripts").glob("*.py")) if (root / "scripts").exists() else []
    all_reference_text = "\n".join(read(path) for path in reference_files)
    all_script_names = {path.name for path in script_files}

    checks = [
        Check("skill-frontmatter", 8, skill_text.startswith("---\n") and "description:" in skill_text, "SKILL.md has trigger metadata"),
        Check("advanced-workflow", 8, "Capability Ladder" in skill_text and "Release Gates" in skill_text, "SKILL.md defines maturity and gates"),
        Check("reference-depth", 10, len(reference_files) >= 7, f"{len(reference_files)} reference files"),
        Check("script-depth", 10, len(script_files) >= 8, f"{len(script_files)} Python helper scripts"),
        Check("model-routing", 9, "model_router.py" in all_script_names and exists(root, "references/provider-routing.md"), "model router and provider routing reference"),
        Check("blueprint-generation", 8, "agent_blueprint.py" in all_script_names, "architecture blueprint generator present"),
        Check("evaluation-harness", 10, "eval_runner.py" in all_script_names and exists(root, "references/eval-and-governance.md"), "local eval runner and governance reference"),
        Check("capability-audit", 8, "capability_audit.py" in all_script_names, "self-audit script present"),
        Check("security-boundaries", 8, "Do not" in read(root / "references/security-boundaries.md"), "defensive security boundaries present"),
        Check("source-ledger", 8, "Date checked" in read(root / "references/sources-and-licenses.md"), "source/license ledger present"),
        Check("china-open-stack", 6, all(term in all_reference_text for term in ("Qwen", "DeepSeek", "PaddleOCR", "OpenCompass")), "China-origin stack coverage"),
        Check("ci-validation", 7, exists(root, ".github/workflows/validate.yml") and "eval_runner.py" in read(root / ".github/workflows/validate.yml"), "CI runs advanced checks"),
    ]
    return sum(check.points for check in checks if check.passed), checks


def print_markdown(score: int, checks: list[Check]) -> None:
    print(f"# Capability Audit\n\nScore: `{score}/100`\n")
    for check in checks:
        mark = "PASS" if check.passed else "FAIL"
        print(f"- {mark} `{check.name}` ({check.points} pts): {check.detail}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--min-score", type=int, default=0)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    score, checks = audit(root)
    if args.format == "json":
        print(json.dumps({"score": score, "checks": [asdict(check) for check in checks]}, indent=2, sort_keys=True))
    else:
        print_markdown(score, checks)
    if score < args.min_score:
        print(f"Capability score {score} is below required minimum {args.min_score}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
