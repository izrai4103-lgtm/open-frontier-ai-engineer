#!/usr/bin/env python3
"""Smoke-test an OpenAI-compatible chat completions endpoint."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def env_or_arg(value: str | None, env_name: str) -> str | None:
    return value if value is not None else os.environ.get(env_name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", help="Base URL such as http://localhost:8000/v1")
    parser.add_argument("--api-key", help="API key. Use EMPTY for local servers that ignore auth.")
    parser.add_argument("--model", help="Model name served by the endpoint.")
    parser.add_argument("--prompt", default="Reply with a compact JSON object containing ok=true and stack='open'.")
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--max-tokens", type=int, default=128)
    parser.add_argument("--temperature", type=float, default=0.0)
    args = parser.parse_args()

    base_url = env_or_arg(args.base_url, "OPENAI_COMPAT_BASE_URL")
    api_key = env_or_arg(args.api_key, "OPENAI_COMPAT_API_KEY")
    model = env_or_arg(args.model, "OPENAI_COMPAT_MODEL")

    missing = [
        name
        for name, value in {
            "OPENAI_COMPAT_BASE_URL or --base-url": base_url,
            "OPENAI_COMPAT_API_KEY or --api-key": api_key,
            "OPENAI_COMPAT_MODEL or --model": model,
        }.items()
        if not value
    ]
    if missing:
        print("Missing required configuration:", file=sys.stderr)
        for item in missing:
            print(f"- {item}", file=sys.stderr)
        print("\nExample:", file=sys.stderr)
        print(
            "OPENAI_COMPAT_BASE_URL=http://localhost:8000/v1 "
            "OPENAI_COMPAT_API_KEY=EMPTY OPENAI_COMPAT_MODEL=qwen "
            "python scripts/openai_compatible_smoke.py",
            file=sys.stderr,
        )
        return 2

    endpoint = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": args.prompt}],
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        "stream": False,
    }
    headers = {"Content-Type": "application/json"}
    if api_key != "EMPTY":
        headers["Authorization"] = f"Bearer {api_key}"

    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=args.timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code} from {endpoint}\n{body}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - CLI should report any connection failure cleanly.
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    choice = (data.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    print(json.dumps({
        "endpoint": endpoint,
        "model": model,
        "finish_reason": choice.get("finish_reason"),
        "content": message.get("content", ""),
        "usage": data.get("usage", {}),
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
