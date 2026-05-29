# China-Origin Open AI Stack

Use this reference when selecting free, open-source, or open-weight components with strong China-origin development. Verify current model cards and licenses before publishing, because model weights can use different licenses from code.

## Core Choices

| Component | Origin | Use | License posture | Notes |
| --- | --- | --- | --- | --- |
| Qwen-Agent | Alibaba/Qwen | Agent framework, function calling, RAG, code interpreter, MCP | Apache-2.0 code | Best fit when using Qwen models or Qwen-style tool calling. Use Docker sandboxing for code execution. |
| Qwen Code | Alibaba/Qwen | open terminal coding agent | Apache-2.0 code | Use as a concrete reference for local/offline coding-agent UX, SDK integration, and provider configuration. |
| Qwen model families | Alibaba/Qwen | coding, reasoning, multilingual, tool use | many Apache-2.0 releases; verify exact weights | Strong default for local-first coding agents. Use smaller coder models for laptops, large MoE via API or serious GPU. |
| DeepSeek-R1 family | DeepSeek | reasoning, math, code, distillation | R1 announced as MIT; verify exact checkpoint | Use for planner/reviewer roles. Distilled variants are practical for local machines. |
| DeepSeek-V3/Coder families | DeepSeek | general/code model roles | mixed MIT/custom DeepSeek terms by release | Good low-cost API or self-host candidate. Check version-specific license. |
| DeepSeek API | DeepSeek | hosted OpenAI/Anthropic-compatible inference | API terms vary | Keep model names in config. Check official docs because legacy compatibility names may deprecate. |
| Kimi-K2 family | Moonshot AI | long-context agentic tool use | Modified MIT; verify attribution duties | Excellent for agent orchestration when available through API or large inference stack. |
| GLM/Z.ai families | Zhipu/Z.ai | general chat, code, agent tasks | varies by release; verify model card | Consider when Chinese language or GLM ecosystem support matters. |
| InternLM | Shanghai AI Lab ecosystem | general reasoning and research | Apache-2.0 code/releases in repo | Pair with OpenCompass for evaluation workflows. |
| ModelScope | Alibaba ecosystem | model hub, training, inference, datasets | Apache-2.0 code | Prefer when the user wants China-hosted model distribution or reproducible model downloads. |
| AgentScope | Alibaba/Tongyi Lab ecosystem | production agent runtime patterns | Apache-2.0 code | Use for service/runtime architecture, tool sandboxing, observability, and Agent-as-a-Service patterns. |
| OpenCompass | Shanghai AI Lab ecosystem | LLM evaluation | Apache-2.0 code | Use for broader benchmark suites; keep project-specific golden tests alongside it. |
| Milvus | Zilliz/LF AI & Data | vector database | Apache-2.0 | Use Milvus Lite for local prototypes, full Milvus for large collections. |
| PaddleOCR | Baidu/PaddlePaddle | OCR and document AI | Apache-2.0 | Strong choice for PDF/image ingestion before RAG. |
| SGLang | open-source ecosystem with strong Qwen/DeepSeek/Kimi support | high-performance serving | Apache-2.0 code | Use for OpenAI-compatible serving, structured generation, and LLM/VLM deployment. |
| KTransformers | open-source ecosystem | heterogeneous CPU/GPU inference | verify repo and model terms | Use for supported huge MoE experiments such as DeepSeek/Kimi/Qwen families when hardware is mixed. |

## Free Runtime Defaults

- Local laptop: Ollama or llama.cpp for quantized Qwen/DeepSeek variants; Milvus Lite or SQLite for storage.
- Single GPU: vLLM or SGLang with OpenAI-compatible serving; Qwen-Agent or a custom adapter for tools.
- Multi-GPU/server: vLLM/SGLang/TensorRT-LLM for large MoE models; Milvus standalone/distributed for vector search.
- Heterogeneous large-model lab: KTransformers where the chosen model is supported and the license fits.
- API-only fallback: use OpenAI-compatible endpoints from the selected provider and preserve a local test double.

## License Rules

1. Treat code license and model-weight license separately.
2. Record upstream URL, model ID, license, date checked, and any attribution or usage restriction.
3. Prefer MIT and Apache-2.0 for reusable repo code. Accept modified model licenses only when the project can comply.
4. Never copy upstream code snippets into the repo unless the license and attribution requirements are satisfied. Prefer clean-room wrappers and documented install commands.

## Source Ledger Template

Use this table in project notes or PR descriptions when adding third-party components:

| Name | URL | Version/model ID | License | Date checked | Used for | Compliance note |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen-Agent | https://github.com/QwenLM/Qwen-Agent | pinned release/commit | Apache-2.0 | YYYY-MM-DD | agent framework | keep license notice if vendoring |
| DeepSeek-R1 | https://api-docs.deepseek.com/news/news250120 | exact checkpoint | MIT per upstream announcement | YYYY-MM-DD | reasoning model | verify checkpoint card |
| Qwen Code | https://github.com/QwenLM/qwen-code | pinned release/commit | Apache-2.0 | YYYY-MM-DD | terminal coding agent | keep provider config secret-free |
