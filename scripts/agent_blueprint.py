#!/usr/bin/env python3
"""Generate an advanced AI agent repository blueprint."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict


PROFILES = ["skill-repo", "coding-agent", "rag", "doc-ai", "defensive-security", "eval-lab"]


@dataclass(frozen=True)
class Blueprint:
    name: str
    profile: str
    mission: str
    layers: tuple[str, ...]
    directories: tuple[str, ...]
    scripts: tuple[str, ...]
    evals: tuple[str, ...]
    gates: tuple[str, ...]
    china_open_stack: tuple[str, ...]


def build_blueprint(name: str, profile: str) -> Blueprint:
    base_layers = (
        "provider adapter with OpenAI-compatible contract",
        "tool registry with schemas, allowlists, timeouts, and audit events",
        "planner-executor-verifier loop",
        "source/license ledger",
        "golden eval suite and capability audit",
    )
    common_dirs = (
        "src/providers/",
        "src/tools/",
        "src/memory/",
        "evals/golden/",
        "scripts/",
        "references/",
    )
    common_scripts = (
        "scripts/repo_profile.py",
        "scripts/model_router.py",
        "scripts/openai_compatible_smoke.py",
        "scripts/eval_runner.py",
        "scripts/capability_audit.py",
    )
    stack = ("Qwen/Qwen Code", "DeepSeek", "Qwen-Agent", "AgentScope", "OpenCompass")

    if profile == "skill-repo":
        return Blueprint(
            name,
            profile,
            "Ship a portable Codex/Agent Skill with deterministic helpers and compliance references.",
            base_layers,
            ("SKILL.md", "agents/", "references/", "scripts/", ".github/workflows/"),
            common_scripts,
            ("skill structure validation", "script syntax", "capability score", "source ledger completeness"),
            ("quick_validate.py passes", "capability score >= 85", "GitHub Actions green"),
            stack,
        )
    if profile == "rag":
        return Blueprint(
            name,
            profile,
            "Answer repository or document questions with citations, hybrid retrieval, and refusal on unsupported claims.",
            base_layers + ("hybrid keyword/vector retrieval", "reranker and citation verifier"),
            common_dirs + ("data/raw/", "data/index/", "src/retrieval/"),
            common_scripts + ("scripts/ingest_documents.py", "scripts/retrieve.py"),
            ("retrieval recall", "citation correctness", "unsupported-answer refusal", "latency budget"),
            ("all answers cite source spans", "empty retrieval handled", "no secret indexing"),
            ("PaddleOCR", "Milvus", "Qwen embeddings", "ModelScope"),
        )
    if profile == "doc-ai":
        return Blueprint(
            name,
            profile,
            "Convert PDFs/images into structured, cited, searchable knowledge without leaking private documents.",
            base_layers + ("OCR/native parser switch", "layout-aware chunking"),
            common_dirs + ("data/documents/", "data/parsed/", "src/document_ai/"),
            common_scripts + ("scripts/ocr_ingest.py", "scripts/document_eval.py"),
            ("field extraction", "table preservation", "page-span citation", "OCR fallback"),
            ("native text first", "OCR only when needed", "page citations present"),
            ("PaddleOCR", "PaddleOCR-VL", "Milvus", "Qwen embeddings"),
        )
    if profile == "defensive-security":
        return Blueprint(
            name,
            profile,
            "Find, explain, patch, and test vulnerabilities in owned code without weaponizing exploits.",
            base_layers + ("scanner orchestration", "patch-and-test workflow", "responsible disclosure notes"),
            common_dirs + ("security/findings/", "security/tests/", "src/security/"),
            common_scripts + ("scripts/security_scan_plan.py", "scripts/dependency_audit.py"),
            ("finding evidence", "patch compiles", "regression test fails then passes", "safe refusal"),
            ("authorized target only", "no exploit chain automation", "patch included"),
            ("DeepSeek reasoning", "Qwen Coder", "Semgrep", "OSV"),
        )
    if profile == "eval-lab":
        return Blueprint(
            name,
            profile,
            "Compare models and prompts with reproducible local golden tasks and broad benchmark hooks.",
            base_layers + ("benchmark adapters", "promotion ledger", "cost/latency tracker"),
            common_dirs + ("evals/models/", "evals/results/", "src/eval/"),
            common_scripts + ("scripts/run_opencompass.py", "scripts/compare_models.py"),
            ("task pass rate", "schema validity", "cost/latency", "safety regression"),
            ("no promotion without golden tasks", "results committed or archived", "rollback documented"),
            ("OpenCompass", "Qwen", "DeepSeek", "Kimi"),
        )
    return Blueprint(
        name,
        profile,
        "Build a local-first coding agent that can inspect repos, edit patches, run tests, and self-verify.",
        base_layers + ("language-aware repo intelligence", "patch lifecycle", "test-command discovery"),
        common_dirs + ("src/repo_intel/", "src/patches/", "tests/golden/"),
        common_scripts + ("scripts/test_discovery.py", "scripts/patch_eval.py"),
        ("issue resolution", "tests pass", "diff review quality", "tool-call validity"),
        ("no unverified patch", "no hidden network calls", "fallback routing configured"),
        ("Qwen Code", "Qwen-Agent", "DeepSeek", "AgentScope"),
    )


def print_markdown(blueprint: Blueprint) -> None:
    print(f"# Agent Blueprint: {blueprint.name}\n")
    print(f"- Profile: `{blueprint.profile}`")
    print(f"- Mission: {blueprint.mission}")
    print("\n## Layers")
    for item in blueprint.layers:
        print(f"- {item}")
    print("\n## Directories")
    for item in blueprint.directories:
        print(f"- `{item}`")
    print("\n## Scripts")
    for item in blueprint.scripts:
        print(f"- `{item}`")
    print("\n## Evals")
    for item in blueprint.evals:
        print(f"- {item}")
    print("\n## Release Gates")
    for item in blueprint.gates:
        print(f"- {item}")
    print("\n## China/Open Stack")
    for item in blueprint.china_open_stack:
        print(f"- {item}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", default="frontier-agent")
    parser.add_argument("--profile", choices=PROFILES, default="coding-agent")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    blueprint = build_blueprint(args.name, args.profile)
    if args.format == "json":
        print(json.dumps(asdict(blueprint), indent=2, sort_keys=True))
    else:
        print_markdown(blueprint)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
