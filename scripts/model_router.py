#!/usr/bin/env python3
"""Route agent roles to free/open model and runtime candidates."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Iterable


ROLES = [
    "planner",
    "coder",
    "reviewer",
    "rag",
    "doc-ai",
    "security",
    "eval",
    "long-context",
    "local-chat",
]
HARDWARE = ["cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"]
PRIVACY = ["local", "hybrid", "api"]


@dataclass(frozen=True)
class Route:
    name: str
    provider: str
    runtime: str
    roles: tuple[str, ...]
    hardware: tuple[str, ...]
    privacy: tuple[str, ...]
    license_note: str
    strengths: tuple[str, ...]
    setup_hint: str
    source: str


ROUTES = [
    Route(
        "Qwen coder route",
        "Qwen / local Qwen checkpoint",
        "Ollama, llama.cpp, vLLM, SGLang, or Qwen Code",
        ("coder", "local-chat", "security"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "many releases use Apache-2.0; verify exact checkpoint",
        ("repo editing", "tool use", "multilingual", "low-cost local runs"),
        "start with Qwen Code or serve a Qwen Coder model behind an OpenAI-compatible endpoint",
        "https://github.com/QwenLM/qwen-code",
    ),
    Route(
        "DeepSeek reasoning route",
        "DeepSeek / local DeepSeek checkpoint",
        "OpenAI-compatible API, Ollama, vLLM, SGLang",
        ("planner", "reviewer", "security", "eval"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "R1 family is MIT in official release notes; verify checkpoint/API terms",
        ("planning", "reasoning", "review", "root-cause analysis"),
        "use newer DeepSeek model names from official docs; keep aliases configurable",
        "https://api-docs.deepseek.com/",
    ),
    Route(
        "Kimi long-context route",
        "Moonshot/Kimi",
        "Moonshot API, vLLM, SGLang, KTransformers where supported",
        ("long-context", "coder", "planner", "eval"),
        ("gpu-80gb", "multi-gpu", "api-only"),
        ("hybrid", "api"),
        "Modified MIT for referenced K2 releases; verify attribution requirements",
        ("long-horizon coding", "agentic tool use", "large context"),
        "use only when retrieval plus targeted reads are insufficient or task needs huge context",
        "https://moonshotai.github.io/Kimi-K2/",
    ),
    Route(
        "Qwen-Agent orchestration route",
        "Qwen-Agent",
        "Python framework with tools/RAG/code interpreter/MCP",
        ("coder", "rag", "doc-ai", "eval"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "Apache-2.0 code",
        ("function calling", "MCP", "code interpreter", "RAG"),
        'pip install -U "qwen-agent[gui,rag,code_interpreter,mcp]"',
        "https://github.com/QwenLM/Qwen-Agent",
    ),
    Route(
        "PaddleOCR document route",
        "PaddleOCR",
        "local OCR/document parser",
        ("doc-ai", "rag"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "Apache-2.0 code",
        ("OCR", "PDF/image ingestion", "structured document extraction"),
        "pip install paddleocr",
        "https://github.com/PaddlePaddle/PaddleOCR",
    ),
    Route(
        "Milvus retrieval route",
        "Milvus / Milvus Lite",
        "vector database",
        ("rag", "doc-ai", "coder"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "Apache-2.0 code",
        ("vector search", "hybrid RAG", "scale path from lite to distributed"),
        'pip install "pymilvus[milvus-lite]"',
        "https://github.com/milvus-io/milvus",
    ),
    Route(
        "OpenCompass evaluation route",
        "OpenCompass",
        "benchmark runner",
        ("eval", "planner", "coder"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "Apache-2.0 code",
        ("broad benchmarks", "model comparison", "regression tracking"),
        "pip install opencompass",
        "https://github.com/open-compass/opencompass",
    ),
    Route(
        "AgentScope runtime route",
        "AgentScope",
        "production agent framework",
        ("coder", "planner", "eval", "security"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "Apache-2.0 code",
        ("agent lifecycle", "runtime visibility", "multi-agent orchestration"),
        "pip install agentscope",
        "https://github.com/agentscope-ai/agentscope",
    ),
]


def route_score(route: Route, role: str, hardware: str, privacy: str) -> int:
    score = 0
    if role in route.roles:
        score += 8
    if hardware in route.hardware:
        score += 4
    if privacy in route.privacy:
        score += 4
    if "Apache" in route.license_note or "MIT" in route.license_note:
        score += 2
    if privacy == "local" and "API" not in route.runtime:
        score += 1
    return score


def recommend(role: str, hardware: str, privacy: str, limit: int) -> list[dict[str, object]]:
    ranked = sorted(
        ROUTES,
        key=lambda route: (route_score(route, role, hardware, privacy), route.name),
        reverse=True,
    )
    return [{**asdict(route), "score": route_score(route, role, hardware, privacy)} for route in ranked[:limit]]


def print_markdown(rows: Iterable[dict[str, object]], role: str, hardware: str, privacy: str) -> None:
    print(f"# Model Route\n\nRole: `{role}`  Hardware: `{hardware}`  Privacy: `{privacy}`\n")
    for index, row in enumerate(rows, start=1):
        print(f"## {index}. {row['name']}")
        print(f"- Provider: {row['provider']}")
        print(f"- Runtime: {row['runtime']}")
        print(f"- License note: {row['license_note']}")
        print(f"- Strengths: {', '.join(row['strengths'])}")
        print(f"- Setup: `{row['setup_hint']}`")
        print(f"- Source: {row['source']}")
        print(f"- Score: {row['score']}\n")
    print("Keep exact model IDs in config and verify current terms before release.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=ROLES, default="coder")
    parser.add_argument("--hardware", choices=HARDWARE, default="laptop")
    parser.add_argument("--privacy", choices=PRIVACY, default="local")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    rows = recommend(args.role, args.hardware, args.privacy, max(1, args.limit))
    if args.format == "json":
        print(json.dumps(rows, indent=2, sort_keys=True))
    else:
        print_markdown(rows, args.role, args.hardware, args.privacy)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
