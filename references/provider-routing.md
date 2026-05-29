# Provider Routing

Use this reference when choosing model backends, APIs, local runtimes, and fallback behavior.

## Routing Rules

Route by role, not by brand:

| Role | Primary local/open choices | API/open-compatible choices | Notes |
| --- | --- | --- | --- |
| planner | DeepSeek-R1 family, Qwen reasoning models | DeepSeek, Qwen-compatible gateway, Kimi | Favor reasoning quality over latency. |
| coder | Qwen Coder family, Qwen Code, DeepSeek coder variants | Qwen, DeepSeek, Kimi | Require repo reads, test commands, and patch verification. |
| reviewer | DeepSeek-R1 family, Qwen reasoning models | DeepSeek/Kimi reviewer role | Use independent prompt and no hidden expected answer. |
| RAG | Qwen embeddings, BGE-style embeddings, Milvus | provider embeddings when allowed | Keep source spans and reranking. |
| document AI | PaddleOCR, PaddleOCR-VL, native parsers | multimodal API if privacy allows | OCR first only when native text extraction fails. |
| long-context agent | Kimi-K2 family, Qwen long-context variants | Moonshot/Kimi API, Qwen API | Verify current license and context length. |
| eval | OpenCompass plus local golden tasks | any candidate provider | Gate upgrades with regression data. |

## Runtime Selection

- CPU/laptop: Ollama or llama.cpp with quantized Qwen/DeepSeek variants.
- GPU workstation: vLLM or SGLang with OpenAI-compatible serving.
- heterogeneous huge-model experiments: KTransformers when the chosen model is supported.
- production agent runtime: AgentScope, Qwen-Agent, or a thin custom adapter around OpenAI-compatible APIs.

## OpenAI-Compatible Adapter

Keep one adapter shape:

```text
base_url
api_key
model
messages
tools
timeout
temperature
max_tokens
```

Use `scripts/openai_compatible_smoke.py` before wiring a provider into an agent. For local servers that ignore auth, set `OPENAI_COMPAT_API_KEY=EMPTY`.

## Current Naming Cautions

Check official docs at implementation time. As of 2026-05-29, DeepSeek documents OpenAI/Anthropic-compatible APIs and lists newer `deepseek-v4-flash` and `deepseek-v4-pro` names while noting older `deepseek-chat` and `deepseek-reasoner` compatibility names are scheduled for deprecation on 2026-07-24.

Avoid hard-coding provider-specific model names in reusable code. Put them in config and include a compatibility alias table.

## Fallback Policy

Use ordered fallback:

1. local model when privacy is strict.
2. cheaper fast model for routine operations.
3. reasoning model for planning and review.
4. long-context model only when retrieval plus targeted reads are insufficient.
5. offline deterministic script when model output is not needed.

Do not silently fall back from local/private to API mode. Report the privacy change before sending data outside the machine.
