# Frontier Agent Protocol

Use this reference for Level 4 agent builds: long-context coding agents, RAG/code intelligence systems, multi-agent assistants, and "Mythos-grade" requests that need concrete engineering capability rather than vague branding.

## Capability Contract

Every advanced agent must define:

- Mission: the work it can complete without hand-holding.
- Inputs: repos, documents, prompts, credentials, tools, and allowed network targets.
- Outputs: patches, reports, eval results, generated files, or deployment artifacts.
- Boundaries: security limits, privacy constraints, cost ceilings, and escalation triggers.
- Verification: commands, tests, rubrics, and acceptance criteria.

If the contract is missing, generate it before writing integration code.

## Planner-Executor-Verifier Loop

Use three roles even when implemented by one model:

1. Planner decomposes the task, picks tools, and defines measurable checks.
2. Executor edits files or calls tools in small batches.
3. Verifier runs tests, audits diffs, checks citations, and decides whether another pass is needed.

Keep the roles separated in prompts, logs, or state objects. This prevents a single completion from becoming the plan, patch, and self-approval at the same time.

## Context Protocol

Load context in this order:

1. User objective and constraints.
2. Repository profile from `scripts/repo_profile.py`.
3. Relevant manifests, tests, and ownership docs.
4. Targeted source files discovered by `rg`, language server, or import graph.
5. RAG snippets only after direct repo reads are insufficient.
6. Prior decisions and eval failures.

Preserve source paths, line spans, hashes, and timestamps in durable memory. Do not store secrets or raw private documents unless the project explicitly allows it.

## Tool Contract

Each tool needs:

- stable name and JSON schema.
- input validation and clear error messages.
- timeout and max output size.
- allowlist for filesystem, shell, network, and credential use.
- audit event with arguments hash, exit code, duration, and produced artifacts.

Prefer deterministic scripts for fragile operations. Keep LLM-generated shell commands inside a reviewable plan before execution.

## Memory And Retrieval

Use layered memory:

- working memory: short-lived task notes.
- repo memory: architecture decisions, commands, test behavior, generated profiles.
- retrieval memory: chunked documents with source metadata.
- evaluation memory: failures, regressions, and model promotion notes.

For RAG, combine keyword and vector retrieval, rerank, then answer with citations. If citations are weak or missing, say so and ask for the source or run another retrieval pass.

## Failure Handling

Handle failures as data:

- parse the error.
- map it to component, command, input, or assumption.
- change one variable at a time.
- record the failed command and next hypothesis.
- add a regression test when the issue is fixed.

Never hide flaky tests or model failures behind a successful summary.
