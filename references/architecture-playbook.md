# Architecture Playbook

Use this when building a repo, skill, agent app, or RAG/code-intelligence pipeline.

## Skill Repo Blueprint

Create a small root with:

- `SKILL.md`: triggers, core workflow, resource map, validation commands.
- `agents/openai.yaml`: user-facing display metadata.
- `references/`: technology matrix, architecture details, safety rules.
- `scripts/`: deterministic helpers for stack selection, smoke tests, repo profiling, and validation.
- `.github/workflows/validate.yml`: CI that runs the local validator and Python syntax checks.
- `LICENSE` and `.gitignore`.

Keep examples executable and low-dependency. If a script requires credentials, it must fail with clear setup instructions instead of making hidden calls.

## Agent Layers

1. Provider adapter:
   - Start with OpenAI-compatible `/chat/completions` because Qwen, Kimi, DeepSeek-compatible gateways, vLLM, SGLang, Ollama bridges, and many routers can expose this shape.
   - Keep provider-specific quirks behind a small adapter.
   - Support timeouts, retries, streaming only after non-streaming works, and structured JSON output for tools.
2. Tool layer:
   - Define JSON schemas or typed functions.
   - Add allowlists for filesystem, shell commands, network targets, and document roots.
   - Use Docker or equivalent sandboxing for code execution.
   - Log tool name, arguments hash, duration, exit code, and artifact paths.
3. Memory/RAG:
   - Separate short-term working notes from durable knowledge.
   - Chunk deterministically with file path, section title, line span/page span, hash, and timestamp metadata.
   - Use reranking before final answer when precision matters.
4. Evaluation:
   - Use golden prompts for project workflows.
   - Add latency/cost measurements.
   - Add failure-mode tests: missing keys, invalid tool args, empty retrieval, poisoned docs, large repo, and offline mode.

## Common Builds

### Local Coding Agent

- Model: quantized Qwen Coder or DeepSeek coder/reasoning model.
- Runtime: Ollama/llama.cpp for laptop, vLLM/SGLang for GPU.
- Tools: git, ripgrep, language server, test runner, static analyzer.
- Memory: repo profile plus targeted file reads before broad RAG.
- Eval: issue-fix golden tasks with build/test verification.

### RAG And Document AI

- OCR/parse: PaddleOCR for scanned docs; native parsers for text-first PDFs and office files.
- Embeddings: Qwen or BGE-style embeddings; record exact model ID.
- Store: Milvus Lite for local, Milvus standalone/distributed for scale.
- Retrieval: hybrid keyword + vector search, rerank, then cite source spans.
- Eval: answerability, citation correctness, retrieval recall, and hallucination checks.

### Defensive Security Assistant

- Inputs: source repo, SBOM, dependency manifests, CI logs, advisories, threat model.
- Tools: Semgrep, CodeQL where available, osv-scanner, pip-audit, npm audit, cargo audit, trivy, fuzz harnesses.
- Outputs: finding, impact, affected path/line, patch, regression test, residual risk.
- Avoid: offensive exploit chain generation or real-target attack instructions.

### Model Evaluation Lab

- Broad eval: OpenCompass for benchmark suites.
- Project eval: local golden tasks and reviewer rubric.
- Compare: accuracy, tool-call validity, patch success rate, refusal quality, latency, memory, cost.
- Gate: no model upgrade without regression results.

## Implementation Defaults

- Prefer Python for scripts that must run everywhere.
- Use environment variables for secrets and `.env.example` only when an app needs it.
- Keep network optional in validation.
- Pin versions once the prototype works.
- Create adapters and tests before adding UI.
- Add a source ledger for third-party code, models, and datasets.
