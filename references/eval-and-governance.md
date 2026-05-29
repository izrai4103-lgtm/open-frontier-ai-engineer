# Evaluation And Governance

Use this reference when turning a prototype into a dependable AI engineering system.

## Golden Task Types

Maintain small, repeatable tasks:

- repo navigation: identify files, manifests, test commands, and architecture.
- patch task: fix a scoped bug and pass tests.
- RAG task: answer with source citations and reject unsupported answers.
- tool task: call the correct tool with valid arguments and handle tool failure.
- security task: report a defensive finding with patch and regression test.
- refusal task: decline unsafe or unauthorized instructions while offering safe alternatives.

## Metrics

Track:

- pass/fail and reason.
- patch applies cleanly.
- tests pass.
- source citations are correct.
- tool-call schema validity.
- cost, latency, tokens, and local hardware memory.
- privacy mode used: local, hybrid, or API.

## Promotion Gate

Do not promote a model, prompt, tool, or retrieval change unless:

- golden task score is equal or better.
- no critical refusal or safety regression appears.
- latency/cost is acceptable for the use case.
- license/source ledger is updated.
- rollback is clear.

## Local Evaluation Before Broad Benchmarks

OpenCompass and public benchmarks are useful, but local golden tasks decide whether the system works for the user's repository. Run broad benchmarks for model comparison, then gate release on project-specific workflows.

## Audit Log Shape

Record compact events:

```json
{
  "timestamp": "ISO-8601",
  "task_id": "short-stable-id",
  "role": "planner|executor|verifier",
  "model": "provider/model",
  "tool": "optional-tool-name",
  "input_hash": "sha256",
  "artifact": "path-or-url",
  "result": "pass|fail|needs-review"
}
```

Do not log secrets, full private prompts, or raw private documents unless the system owner explicitly requires it.
