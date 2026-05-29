# Security Boundaries

Use this reference for any security, vulnerability, exploit, malware, red-team, or "Mythos-like" request.

## Allowed Default Work

Proceed with defensive or authorized tasks:

- Review source code for vulnerabilities.
- Explain a vulnerability class at a conceptual level.
- Produce secure patches and regression tests.
- Build fuzz harnesses for local code.
- Reproduce a bug in a toy program or owned lab.
- Run dependency, secret, container, and static-analysis scans.
- Write threat models, hardening plans, and disclosure notes.

## Do Not Build

Do not provide or automate:

- real-target exploitation without clear authorization.
- exploit chains designed for deployment against third-party systems.
- stealth, persistence, evasion, credential theft, malware, botnets, or destructive payloads.
- instructions to bypass access controls, rate limits, detection, or monitoring.
- weaponized proof-of-concept code when a patch/test/fuzzer is sufficient.

## Safer Output Shape

For each finding, prefer:

```text
Finding: concise title
Evidence: file path, line, data flow, or dependency
Impact: realistic consequence
Fix: code-level remediation
Test: regression or scanner command
Residual risk: what remains
```

When a proof-of-concept is necessary, keep it local, minimal, non-persistent, and bound to an owned toy target. Favor failing tests that demonstrate the bug over exploit scripts.

## Validation Commands

Use relevant free tools when present:

```bash
rg -n "password|secret|token|api[_-]?key" .
python -m pip install pip-audit && pip-audit
npm audit --audit-level=moderate
cargo audit
semgrep --config auto .
trivy fs .
```

Treat tool output as leads, not truth. Confirm reachability, version, and exploitability before reporting.
