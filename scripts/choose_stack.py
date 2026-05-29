#!/usr/bin/env python3
"""Recommend a free/open AI stack for a task and deployment constraint."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from typing import Iterable


TASKS = [
    "skill-repo",
    "coding-agent",
    "rag",
    "doc-ai",
    "eval",
    "defensive-security",
    "multimodal",
    "local-chat",
    "agent-runtime",
    "long-context",
]

HARDWARE = ["cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"]
PRIVACY = ["local", "hybrid", "api"]


@dataclass(frozen=True)
class Component:
    name: str
    kind: str
    origin: str
    license: str
    tasks: tuple[str, ...]
    hardware: tuple[str, ...]
    privacy: tuple[str, ...]
    setup: str
    note: str


COMPONENTS = [
    Component(
        "Qwen-Agent",
        "agent-framework",
        "Alibaba/Qwen",
        "Apache-2.0 code",
        ("skill-repo", "coding-agent", "rag", "doc-ai", "multimodal", "agent-runtime"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        'pip install -U "qwen-agent[rag,code_interpreter,mcp]"',
        "Use for Qwen-native agents, tool calling, RAG, MCP, and Docker-backed code interpreter.",
    ),
    Component(
        "Qwen Code",
        "terminal-agent",
        "Alibaba/Qwen",
        "Apache-2.0 code",
        ("coding-agent", "skill-repo", "defensive-security", "agent-runtime"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "install from the official Qwen Code repository and configure provider endpoints",
        "Use as a concrete open terminal-agent reference for repo editing, SDK patterns, and local/offline workflows.",
    ),
    Component(
        "Qwen Coder / Qwen reasoning families",
        "model",
        "Alibaba/Qwen",
        "varies; many Apache-2.0 releases",
        ("coding-agent", "local-chat", "skill-repo"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "ollama pull qwen2.5-coder || serve selected Qwen model with vLLM/SGLang",
        "Strong default for local coding agents. Verify the exact checkpoint license.",
    ),
    Component(
        "DeepSeek-R1 family",
        "model",
        "DeepSeek",
        "MIT for R1 per upstream announcement; verify checkpoint",
        ("coding-agent", "defensive-security", "local-chat", "eval"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "ollama pull deepseek-r1 || use an OpenAI-compatible DeepSeek endpoint",
        "Use for planner/reviewer reasoning and regression analysis.",
    ),
    Component(
        "DeepSeek API compatibility route",
        "provider-api",
        "DeepSeek",
        "API terms vary; verify current docs",
        ("coding-agent", "defensive-security", "local-chat", "eval", "agent-runtime"),
        ("api-only", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("api", "hybrid"),
        "set base_url=https://api.deepseek.com and keep model names configurable",
        "Use for OpenAI/Anthropic-compatible hosted inference; watch deprecation of legacy names.",
    ),
    Component(
        "Kimi-K2 family",
        "model",
        "Moonshot AI",
        "Modified MIT; verify attribution duties",
        ("coding-agent", "multimodal", "eval"),
        ("gpu-80gb", "multi-gpu", "api-only"),
        ("hybrid", "api"),
        "Use Moonshot API or deploy with vLLM/SGLang/KTransformers when hardware fits",
        "Use for long-context agentic tool-use when licensing and runtime are acceptable.",
    ),
    Component(
        "Kimi long-context route",
        "long-context-model",
        "Moonshot AI",
        "Modified MIT for referenced open-weight releases; verify checkpoint",
        ("long-context", "coding-agent", "eval", "agent-runtime"),
        ("gpu-80gb", "multi-gpu", "api-only"),
        ("hybrid", "api"),
        "use Moonshot/Kimi API or supported local serving stack",
        "Use when targeted reads plus RAG cannot cover the required context window.",
    ),
    Component(
        "ModelScope",
        "model-hub",
        "Alibaba ecosystem",
        "Apache-2.0 code",
        ("skill-repo", "rag", "doc-ai", "eval", "local-chat"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "pip install modelscope",
        "Use for China-hosted model discovery, downloads, and reproducible model references.",
    ),
    Component(
        "AgentScope",
        "agent-runtime",
        "Alibaba/Tongyi Lab ecosystem",
        "Apache-2.0 code",
        ("coding-agent", "skill-repo", "eval", "agent-runtime"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "pip install agentscope",
        "Use for production agent runtime, observability, sandboxing patterns, and service APIs.",
    ),
    Component(
        "OpenCompass",
        "evaluation",
        "Shanghai AI Lab ecosystem",
        "Apache-2.0 code",
        ("eval", "coding-agent", "local-chat"),
        ("laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu", "api-only"),
        ("local", "hybrid", "api"),
        "pip install opencompass",
        "Use for broad model benchmark runs; keep project golden tests beside it.",
    ),
    Component(
        "Milvus / Milvus Lite",
        "vector-db",
        "Zilliz / LF AI & Data",
        "Apache-2.0",
        ("rag", "doc-ai", "coding-agent"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        'pip install "pymilvus[milvus-lite]"',
        "Use Lite for local prototypes and full Milvus for large or distributed collections.",
    ),
    Component(
        "PaddleOCR",
        "document-ai",
        "Baidu/PaddlePaddle",
        "Apache-2.0",
        ("doc-ai", "rag", "multimodal"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "pip install paddleocr",
        "Use for OCR and document parsing before retrieval.",
    ),
    Component(
        "vLLM or SGLang",
        "inference-server",
        "open-source ecosystem",
        "open-source; verify selected project",
        ("coding-agent", "local-chat", "eval", "rag"),
        ("gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "serve selected model behind an OpenAI-compatible endpoint",
        "Use for high-throughput local serving and tool-call capable model endpoints.",
    ),
    Component(
        "SGLang",
        "inference-server",
        "open-source ecosystem",
        "Apache-2.0 code",
        ("coding-agent", "local-chat", "eval", "rag", "long-context"),
        ("gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "serve selected Qwen/DeepSeek/Kimi model with an OpenAI-compatible endpoint",
        "Use for high-performance LLM/VLM serving, structured generation, and broad model support.",
    ),
    Component(
        "KTransformers",
        "heterogeneous-inference",
        "open-source ecosystem",
        "verify repository license and model-specific terms",
        ("long-context", "local-chat", "eval"),
        ("gpu-24gb", "gpu-80gb", "multi-gpu"),
        ("local", "hybrid"),
        "use for supported DeepSeek, Kimi, GLM, Qwen, or MiniMax large-model experiments",
        "Use when huge MoE inference needs CPU/GPU heterogeneous execution instead of ordinary serving.",
    ),
    Component(
        "Ollama or llama.cpp",
        "local-runtime",
        "open-source ecosystem",
        "open-source; verify selected project/model",
        ("coding-agent", "local-chat", "skill-repo"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb"),
        ("local",),
        "ollama serve",
        "Use for simple laptop demos and offline validation with quantized models.",
    ),
    Component(
        "Semgrep / OSV / language audits",
        "security-tools",
        "open-source ecosystem",
        "varies by tool",
        ("defensive-security", "coding-agent", "skill-repo"),
        ("cpu", "laptop", "gpu-8gb", "gpu-24gb", "api-only"),
        ("local", "hybrid"),
        "semgrep --config auto . && osv-scanner -r .",
        "Use for defensive scanning, then confirm findings manually.",
    ),
]


def score(component: Component, task: str, hardware: str, privacy: str) -> int:
    value = 0
    if task in component.tasks:
        value += 5
    if hardware in component.hardware:
        value += 3
    if privacy in component.privacy:
        value += 3
    if component.origin not in {"open-source ecosystem"}:
        value += 1
    if "Apache" in component.license or "MIT" in component.license:
        value += 1
    return value


def recommend(task: str, hardware: str, privacy: str, limit: int) -> list[dict[str, object]]:
    ranked = sorted(
        COMPONENTS,
        key=lambda item: (score(item, task, hardware, privacy), item.name.lower()),
        reverse=True,
    )
    return [
        {
            **asdict(component),
            "score": score(component, task, hardware, privacy),
        }
        for component in ranked[:limit]
    ]


def print_markdown(rows: Iterable[dict[str, object]], task: str, hardware: str, privacy: str) -> None:
    print(f"# Stack Recommendation\n\nTask: `{task}`  Hardware: `{hardware}`  Privacy: `{privacy}`\n")
    for index, row in enumerate(rows, start=1):
        print(f"## {index}. {row['name']} ({row['kind']})")
        print(f"- Origin: {row['origin']}")
        print(f"- License: {row['license']}")
        print(f"- Setup: `{row['setup']}`")
        print(f"- Why: {row['note']}")
        print(f"- Score: {row['score']}\n")
    print("Always verify exact model-weight licenses and provider terms before release.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=TASKS, default="coding-agent")
    parser.add_argument("--hardware", choices=HARDWARE, default="laptop")
    parser.add_argument("--privacy", choices=PRIVACY, default="local")
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    rows = recommend(args.task, args.hardware, args.privacy, max(1, args.limit))
    if args.format == "json":
        print(json.dumps(rows, indent=2, sort_keys=True))
    else:
        print_markdown(rows, args.task, args.hardware, args.privacy)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
