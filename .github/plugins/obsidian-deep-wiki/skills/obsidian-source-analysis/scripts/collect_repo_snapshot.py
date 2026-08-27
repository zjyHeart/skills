#!/usr/bin/env python3
"""Collect a deterministic, read-only snapshot of a local Git repository."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable


LANGUAGE_BY_SUFFIX = {
    ".c": "C",
    ".cc": "C++",
    ".cpp": "C++",
    ".cs": "C#",
    ".css": "CSS",
    ".dart": "Dart",
    ".ex": "Elixir",
    ".exs": "Elixir",
    ".go": "Go",
    ".h": "C/C++ Header",
    ".hpp": "C++ Header",
    ".html": "HTML",
    ".java": "Java",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".kt": "Kotlin",
    ".kts": "Kotlin",
    ".lua": "Lua",
    ".md": "Markdown",
    ".php": "PHP",
    ".py": "Python",
    ".rb": "Ruby",
    ".rs": "Rust",
    ".scala": "Scala",
    ".sh": "Shell",
    ".sql": "SQL",
    ".swift": "Swift",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".vue": "Vue",
    ".yaml": "YAML",
    ".yml": "YAML",
}
MANIFEST_NAMES = {
    "Cargo.toml",
    "Gemfile",
    "Package.swift",
    "build.gradle",
    "build.gradle.kts",
    "composer.json",
    "deno.json",
    "deno.jsonc",
    "go.mod",
    "mix.exs",
    "package.json",
    "pnpm-workspace.yaml",
    "pom.xml",
    "pyproject.toml",
    "requirements.txt",
    "setup.cfg",
}
TEST_CONFIG_NAMES = {
    "jest.config.js",
    "jest.config.ts",
    "playwright.config.js",
    "playwright.config.ts",
    "pytest.ini",
    "tox.ini",
    "vitest.config.js",
    "vitest.config.ts",
}
ENTRYPOINT_NAMES = {
    "__main__.py",
    "app.py",
    "cli.py",
    "index.js",
    "index.ts",
    "main.go",
    "main.js",
    "main.py",
    "main.rs",
    "main.ts",
    "server.js",
    "server.py",
    "server.ts",
}
DOC_NAMES = {
    "AGENTS.md",
    "ARCHITECTURE.md",
    "CHANGELOG.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "README.md",
    "SECURITY.md",
}


class GitError(RuntimeError):
    """Raised when a required local Git query fails."""


def run_git(root: Path, *args: str, required: bool = True) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )
    if completed.returncode != 0:
        if required:
            detail = completed.stderr.strip() or "unknown Git error"
            raise GitError(f"git {' '.join(args)} failed: {detail}")
        return ""
    return completed.stdout.strip()


def tracked_files(root: Path) -> list[str]:
    output = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if output.returncode != 0:
        detail = output.stderr.decode("utf-8", errors="replace").strip()
        raise GitError(f"git ls-files failed: {detail}")
    return sorted(
        item.decode("utf-8") for item in output.stdout.split(b"\0") if item
    )


def default_branch(root: Path, remotes: Iterable[str]) -> str:
    for remote in remotes:
        ref = run_git(
            root,
            "symbolic-ref",
            "--short",
            f"refs/remotes/{remote}/HEAD",
            required=False,
        )
        prefix = f"{remote}/"
        if ref.startswith(prefix):
            return ref[len(prefix) :]
    for candidate in ("main", "master"):
        exists = subprocess.run(
            ["git", "show-ref", "--verify", "--quiet", f"refs/heads/{candidate}"],
            cwd=root,
            check=False,
        ).returncode == 0
        if exists:
            return candidate
    return ""


def classify_files(files: list[str]) -> dict[str, object]:
    languages = Counter()
    entrypoints: list[str] = []
    manifests: list[str] = []
    test_configs: list[str] = []
    test_roots: set[str] = set()
    test_file_count = 0
    ci_files: list[str] = []
    documentation: list[str] = []

    for relative in files:
        path = Path(relative)
        suffix = path.suffix.lower()
        language = LANGUAGE_BY_SUFFIX.get(suffix)
        if language:
            languages[language] += 1

        name = path.name
        lower_parts = tuple(part.lower() for part in path.parts)
        if (
            name in ENTRYPOINT_NAMES
            or (len(path.parts) >= 2 and path.parts[-2].lower() in {"bin", "cmd"})
        ):
            entrypoints.append(relative)
        if name in MANIFEST_NAMES or suffix in {".csproj", ".sln"}:
            manifests.append(relative)
        if name in TEST_CONFIG_NAMES or name.startswith(
            ("jest.config.", "vitest.config.")
        ):
            test_configs.append(relative)
        is_test = (
            "test" in lower_parts
            or "tests" in lower_parts
            or "__tests__" in lower_parts
            or name.startswith("test_")
            or ".test." in name
            or ".spec." in name
        )
        if is_test:
            test_file_count += 1
            for marker in ("test", "tests", "__tests__"):
                if marker in lower_parts:
                    index = lower_parts.index(marker)
                    test_roots.add(Path(*path.parts[: index + 1]).as_posix())
                    break
            else:
                test_roots.add(path.parent.as_posix())
        if (
            relative.startswith(".github/workflows/")
            and suffix in {".yml", ".yaml"}
        ) or name in {
            "azure-pipelines.yml",
            "bitbucket-pipelines.yml",
        }:
            ci_files.append(relative)
        if (
            name in DOC_NAMES
            or (
                relative.startswith(("docs/", "documentation/"))
                and suffix in {".md", ".mdx", ".rst", ".txt"}
            )
            or name.lower().startswith("readme")
        ):
            documentation.append(relative)

    return {
        "languages": dict(sorted(languages.items())),
        "entrypoints": sorted(set(entrypoints)),
        "manifests": sorted(set(manifests)),
        "test_configs": sorted(set(test_configs)),
        "test_roots": sorted(test_roots),
        "test_file_count": test_file_count,
        "ci_files": sorted(set(ci_files)),
        "documentation": sorted(set(documentation)),
    }


def collect(repository: Path) -> dict[str, object]:
    requested = repository.expanduser().resolve()
    root_text = run_git(requested, "rev-parse", "--show-toplevel")
    root = Path(root_text).resolve()
    files = tracked_files(root)
    remotes_text = run_git(root, "remote", required=False)
    remotes = [line for line in remotes_text.splitlines() if line]

    remote_urls = {
        remote: run_git(root, "remote", "get-url", remote, required=False)
        for remote in remotes
    }
    remote = remote_urls.get("origin") or next(
        (url for url in remote_urls.values() if url), ""
    )

    branch = run_git(root, "branch", "--show-current", required=False)
    commit = run_git(root, "rev-parse", "HEAD")
    describe = run_git(root, "describe", "--always", "--dirty", "--tags", required=False)
    status = run_git(root, "status", "--porcelain", required=False)

    snapshot: dict[str, object] = {
        "root": str(root),
        "remote": remote,
        "remotes": remote_urls,
        "commit": commit,
        "branch": branch,
        "default_branch": default_branch(root, remotes),
        "describe": describe,
        "is_dirty": bool(status),
        "tracked_file_count": len(files),
    }
    snapshot.update(classify_files(files))
    return snapshot


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="Path inside a local Git repository")
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional UTF-8 JSON destination; stdout is always used when omitted",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        snapshot = collect(args.repository)
    except (GitError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    rendered = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        destination = args.output.expanduser().resolve()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(rendered, encoding="utf-8")
        print(destination)
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
