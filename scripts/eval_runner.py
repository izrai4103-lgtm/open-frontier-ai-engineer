#!/usr/bin/env python3
"""Run local deterministic evals for this AI skill repository."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass(frozen=True)
class EvalResult:
    task: str
    passed: bool
    detail: str


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def run_skill_suite(root: Path) -> list[EvalResult]:
    skill = read(root / "SKILL.md")
    workflow = read(root / ".github" / "workflows" / "validate.yml")
    references = "\n".join(read(path) for path in sorted((root / "references").glob("*.md")))
    scripts = {path.name for path in (root / "scripts").glob("*.py")}
    required_scripts = {
        "choose_stack.py",
        "model_router.py",
        "agent_blueprint.py",
        "capability_audit.py",
        "eval_runner.py",
        "openai_compatible_smoke.py",
        "repo_profile.py",
        "validate_skill.py",
    }
    required_references = {
        "architecture-playbook.md",
        "china-open-stack.md",
        "eval-and-governance.md",
        "frontier-agent-protocol.md",
        "provider-routing.md",
        "security-boundaries.md",
        "sources-and-licenses.md",
    }
    reference_names = {path.name for path in (root / "references").glob("*.md")}

    return [
        EvalResult("frontmatter", skill.startswith("---\n") and "description:" in skill, "SKILL.md has YAML trigger metadata"),
        EvalResult("no-todo", "TODO" not in skill and "TODO" not in references, "no TODO markers in loaded skill/reference text"),
        EvalResult("level-4-protocol", "Capability Ladder" in skill and "planner-executor-verifier" in references.lower(), "advanced orchestration is documented"),
        EvalResult("required-scripts", required_scripts.issubset(scripts), f"scripts present: {len(required_scripts & scripts)}/{len(required_scripts)}"),
        EvalResult("required-references", required_references.issubset(reference_names), f"references present: {len(required_references & reference_names)}/{len(required_references)}"),
        EvalResult("routing-and-smoke", "OpenAI-compatible" in references and "model_router.py" in scripts, "provider routing and smoke test are present"),
        EvalResult("security-boundary", "Do not" in references and "authorized" in references, "defensive security boundary is explicit"),
        EvalResult("ci-covers-advanced-checks", all(name in workflow for name in ("eval_runner.py", "capability_audit.py", "model_router.py")), "CI runs advanced scripts"),
    ]


def print_markdown(results: list[EvalResult]) -> None:
    passed = sum(1 for result in results if result.passed)
    print(f"# Eval Results\n\nPassed: `{passed}/{len(results)}`\n")
    for result in results:
        mark = "PASS" if result.passed else "FAIL"
        print(f"- {mark} `{result.task}`: {result.detail}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", choices=("skill",), default="skill")
    parser.add_argument("--target", default=".")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    results = run_skill_suite(root)
    if args.format == "json":
        print(json.dumps([asdict(result) for result in results], indent=2, sort_keys=True))
    else:
        print_markdown(results)
    failed = [result for result in results if not result.passed]
    if failed:
        print(f"{len(failed)} eval task(s) failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
