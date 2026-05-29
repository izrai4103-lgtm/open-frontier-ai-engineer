---
name: open-frontier-ai-engineer
description: Design, scaffold, route, evaluate, and harden free or open-source AI engineering systems using modern local-first stacks, with emphasis on Chinese-developed open/open-weight tools such as Qwen, Qwen-Agent, Qwen Code, DeepSeek, Kimi, ModelScope, AgentScope, OpenCompass, Milvus, PaddleOCR, and KTransformers. Use when building GitHub repositories, Codex/Agent Skills, AI coding agents, RAG/code-intelligence pipelines, model/provider routing, evaluation harnesses, source/license ledgers, capability audits, or defensive code-security assistants that must avoid proprietary lock-in.
---

# Open Frontier AI Engineer

## Operating Principle

Build frontier-style capability through architecture, tools, evals, and safety controls. Do not claim parity with closed or unreleased models. Translate requests like "Mythos-grade" into measurable engineering targets: long-context codebase reasoning, tool use, retrieval, test generation, defensive vulnerability analysis, reproducible evals, and low-cost deployment.

Prefer free, self-hostable, or open-compatible components. Use Chinese-developed open-source or open-weight projects when they are a strong fit, but verify the exact license for the selected model weights, code, and API terms before release.

## Capability Ladder

Build toward Level 4 unless the user asks for something smaller:

- Level 1: stack selection and GitHub-ready skill structure.
- Level 2: provider/model routing, source ledger, and portable OpenAI-compatible smoke tests.
- Level 3: repo intelligence, RAG/document ingestion, sandboxed tools, and defensive security workflow.
- Level 4: planner-executor-verifier orchestration, golden evals, capability audit gates, fallback routing, and release governance.

## Workflow

1. Clarify the target only when it changes the architecture. Otherwise infer a practical default:
   - skill/repo: create a portable `SKILL.md` with scripts and references.
   - agent app: create model adapters, tools, memory/RAG, sandboxing, evals, and CI.
   - research stack: create reproducible notebooks/scripts and source ledger.
   - defensive security: create audit workflow, patch plan, and tests instead of exploit automation.
2. Run stack selection when choosing technologies:
   ```bash
   python scripts/choose_stack.py --task coding-agent --hardware laptop --privacy local
   ```
3. Route models by role before implementing provider code:
   ```bash
   python scripts/model_router.py --role coder --hardware laptop --privacy local
   ```
4. Generate an architecture blueprint for non-trivial builds:
   ```bash
   python scripts/agent_blueprint.py --profile coding-agent --name frontier-agent
   ```
5. Read references only as needed:
   - `references/china-open-stack.md` for model/tool choices and license notes.
   - `references/architecture-playbook.md` for repo, agent, RAG, eval, and deployment patterns.
   - `references/frontier-agent-protocol.md` for Level 4 orchestration and context discipline.
   - `references/provider-routing.md` for provider fallback, OpenAI-compatible APIs, and current naming cautions.
   - `references/eval-and-governance.md` for golden tasks, promotion gates, and release checks.
   - `references/sources-and-licenses.md` for source ledger entries and compliance notes.
   - `references/security-boundaries.md` for defensive security limits and validation.
6. Implement through small, inspectable layers:
   - model/provider adapter first, using OpenAI-compatible APIs when possible.
   - tools second, with allowlists, schemas, timeouts, and audit logs.
   - memory/RAG third, with deterministic chunking and source citations.
   - evals last, with golden tasks, regression tests, and cost/latency tracking.
7. Verify with local commands. At minimum run syntax checks, validators, one route, one blueprint, and the capability gate:
   ```bash
   python -m py_compile scripts/*.py
   python scripts/validate_skill.py .
   python scripts/choose_stack.py --task skill-repo --hardware laptop --privacy local
   python scripts/model_router.py --role coder --hardware laptop --privacy local
   python scripts/agent_blueprint.py --profile skill-repo --name open-frontier-ai-engineer
   python scripts/eval_runner.py --suite skill --target .
   python scripts/capability_audit.py . --min-score 85
   ```

## Model And Tool Selection

Use the smallest model that passes the task eval. Route by capability:

- coding agent: Qwen Coder family, Qwen Code, DeepSeek coding/reasoning family, Kimi for agentic tool-use when license and runtime fit.
- reasoning/planning: DeepSeek-R1 family or Qwen reasoning models; keep a faster non-thinking model for routine edits.
- RAG/doc intelligence: PaddleOCR for PDFs/images, Qwen or BGE-style embeddings, Milvus for vector search, reranker for final precision.
- agent framework: Qwen-Agent for Qwen-native function calling, RAG, code interpreter, and MCP; AgentScope for production agent runtime patterns; plain OpenAI-compatible adapters for portability.
- evaluation: OpenCompass for broad model evaluation; local golden tests for project-specific behavior.
- inference: Ollama/llama.cpp for laptop demos, vLLM/SGLang for GPU serving, KTransformers for very large MoE experiments on heterogeneous hardware.

For exact current model names, context lengths, and commercial terms, check the model card or upstream repository during implementation. Do not rely on stale memory for licensing.

## Repository Standards

For a GitHub-ready AI skill repo, keep the root portable:

```text
SKILL.md
agents/openai.yaml
references/
scripts/
.github/workflows/validate.yml
LICENSE
.gitignore
```

Keep `SKILL.md` concise and procedural. Put detailed technology matrices, safety rules, and long examples in `references/`. Put repeated deterministic operations in `scripts/`. Avoid hidden network calls, unpinned installs in automation, or scripts that require secrets just to validate.

## Release Gates

Before publishing or pushing changes:

- `eval_runner.py` passes the `skill` suite.
- `capability_audit.py` scores at least 85 for the repository.
- every third-party model/tool has a source ledger entry with license and date checked.
- provider examples use environment variables, never committed secrets.
- security behavior stays defensive and authorized.

## Security Posture

Default to defensive and authorized work. For vulnerability research, produce review findings, patches, tests, fuzz harnesses, and repros against owned toy targets or local labs. Do not create weaponized exploit chains, stealth, persistence, credential theft, or real-target attack automation.

When a user asks for ambiguous "Mythos-like" security capability, reframe toward:

- secure code review and patching.
- SBOM/dependency and secret scanning.
- fuzzing, static analysis, and regression tests.
- threat modeling and hardening plans.
- responsible disclosure notes for owned systems.
