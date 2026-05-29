#!/usr/bin/env python3
"""Create a compact profile of a repository for AI agent context."""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path


IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
    "target",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
}

MANIFESTS = {
    "package.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "requirements.txt",
    "pyproject.toml",
    "uv.lock",
    "Cargo.toml",
    "go.mod",
    "pom.xml",
    "build.gradle",
    "Makefile",
    "Dockerfile",
    "compose.yaml",
    "docker-compose.yml",
}


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        dirs[:] = [item for item in dirs if item not in IGNORE_DIRS]
        for filename in files:
            path = Path(current) / filename
            try:
                if path.is_symlink() or path.stat().st_size > 2_000_000:
                    continue
            except OSError:
                continue
            yield path


def count_lines(path: Path) -> int:
    try:
        with path.open("rb") as handle:
            return sum(1 for _ in handle)
    except OSError:
        return 0


def profile(root: Path) -> dict[str, object]:
    files = list(iter_files(root))
    extensions = Counter(path.suffix.lower() or "[no-ext]" for path in files)
    manifests = sorted(str(path.relative_to(root)) for path in files if path.name in MANIFESTS)
    total_lines = sum(count_lines(path) for path in files)
    largest = sorted(
        (
            {
                "path": str(path.relative_to(root)),
                "bytes": path.stat().st_size,
                "lines": count_lines(path),
            }
            for path in files
        ),
        key=lambda item: item["bytes"],
        reverse=True,
    )[:10]
    return {
        "root": str(root),
        "file_count": len(files),
        "total_lines": total_lines,
        "extensions": dict(extensions.most_common()),
        "manifests": manifests,
        "largest_files": largest,
    }


def print_markdown(data: dict[str, object]) -> None:
    print("# Repository Profile\n")
    print(f"- Root: `{data['root']}`")
    print(f"- Files: {data['file_count']}")
    print(f"- Approx lines: {data['total_lines']}")
    print("\n## Extensions")
    for ext, count in data["extensions"].items():
        print(f"- `{ext}`: {count}")
    print("\n## Manifests")
    manifests = data["manifests"]
    if manifests:
        for path in manifests:
            print(f"- `{path}`")
    else:
        print("- none detected")
    print("\n## Largest Files")
    for item in data["largest_files"]:
        print(f"- `{item['path']}`: {item['bytes']} bytes, {item['lines']} lines")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args()

    data = profile(Path(args.root).resolve())
    if args.format == "json":
        print(json.dumps(data, indent=2, sort_keys=True))
    else:
        print_markdown(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
