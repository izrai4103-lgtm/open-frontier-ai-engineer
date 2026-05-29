# Sources And Licenses

Use this ledger when adding model, tool, or framework recommendations. Verify current terms before publishing because model-weight licenses and API terms change more often than code licenses.

| Name | Source | License posture | Date checked | Use |
| --- | --- | --- | --- | --- |
| Qwen-Agent | https://github.com/QwenLM/Qwen-Agent | Apache-2.0 code | 2026-05-29 | Qwen-native function calling, RAG, code interpreter, MCP. |
| Qwen Code | https://github.com/QwenLM/qwen-code | Apache-2.0 code | 2026-05-29 | Open-source terminal coding agent patterns. |
| DeepSeek API | https://api-docs.deepseek.com/ | API terms/model names vary | 2026-05-29 | OpenAI/Anthropic-compatible hosted backend. |
| ModelScope | https://github.com/modelscope/modelscope | Apache-2.0 code | 2026-05-29 | China-hosted model hub and pipelines. |
| AgentScope | https://github.com/agentscope-ai/agentscope | Apache-2.0 code | 2026-05-29 | Production agent runtime patterns. |
| OpenCompass | https://github.com/open-compass/opencompass | Apache-2.0 code | 2026-05-29 | Broad LLM benchmark and evaluation platform. |
| PaddleOCR | https://github.com/PaddlePaddle/PaddleOCR | Apache-2.0 code | 2026-05-29 | OCR and document AI ingestion. |
| SGLang | https://github.com/sgl-project/sglang | Apache-2.0 code | 2026-05-29 | High-performance serving for LLMs/VLMs. |
| vLLM | https://docs.vllm.ai/en/latest/serving/openai_compatible_server.html | Apache-2.0 project; verify version | 2026-05-29 | GPU inference with OpenAI-compatible server. |
| KTransformers | https://ktransformers.net/en | verify repository license and model support | 2026-05-29 | heterogeneous CPU/GPU inference for large MoE models. |
| Kimi-K2 family | https://moonshotai.github.io/Kimi-K2/ | Modified MIT for referenced releases; verify checkpoint | 2026-05-29 | long-context agentic model option. |
| Milvus | https://github.com/milvus-io/milvus | Apache-2.0 code | 2026-05-29 | vector database for RAG. |

## Compliance Checklist

Before vendoring or copying any code:

- confirm the repository license file.
- preserve copyright and license notices.
- record exact commit/tag/model ID.
- separate model-weight license from framework code license.
- avoid copying examples when a clean wrapper or documented install command is enough.
