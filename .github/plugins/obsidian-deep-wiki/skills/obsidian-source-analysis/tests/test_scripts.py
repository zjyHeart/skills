#!/usr/bin/env python3
"""Unit tests for the Obsidian Deep Wiki helper scripts."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

import collect_repo_snapshot as snapshot  # noqa: E402
import validate_obsidian_output as validator  # noqa: E402


class SnapshotTests(unittest.TestCase):
    def test_classification_is_concise_and_structured(self) -> None:
        result = snapshot.classify_files(
            [
                "README.md",
                "package.json",
                "src/index.ts",
                "src/worker.ts",
                "tests/worker.test.ts",
                "vitest.config.ts",
                ".github/workflows/test.yml",
                "docs/architecture.md",
                "docs/logo.png",
            ]
        )

        self.assertEqual(result["languages"]["TypeScript"], 4)
        self.assertEqual(result["entrypoints"], ["src/index.ts"])
        self.assertEqual(result["test_configs"], ["vitest.config.ts"])
        self.assertEqual(result["test_roots"], ["tests"])
        self.assertEqual(result["test_file_count"], 1)
        self.assertEqual(result["ci_files"], [".github/workflows/test.yml"])
        self.assertNotIn("docs/logo.png", result["documentation"])


class ValidatorTests(unittest.TestCase):
    def test_accepts_pinned_github_link(self) -> None:
        text = (
            "https://github.com/example/repo/blob/"
            "0123456789abcdef0123456789abcdef01234567/src/main.ts#L1-L2"
        )
        self.assertEqual(validator.check_pinned_links(Path("note.md"), text), [])

    def test_rejects_moving_github_link(self) -> None:
        findings = validator.check_pinned_links(
            Path("note.md"),
            "https://github.com/example/repo/blob/main/src/main.ts#L1",
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].level, "ERROR")

    def test_detects_unclosed_fence(self) -> None:
        findings = validator.check_fences(
            Path("note.md"),
            "# Note\n\n" + "\x60\x60\x60python\nprint('x')\n",
        )
        self.assertEqual(len(findings), 1)

    def test_resolves_wikilink_by_stem(self) -> None:
        vault = Path("/vault")
        target = Path("/vault/topic.md")
        self.assertTrue(
            validator.resolve_wikilink(
                "topic#Section",
                Path("/vault/folder/source.md"),
                vault,
                {"topic": [target]},
                {target},
            )
        )


if __name__ == "__main__":
    unittest.main()
