#!/usr/bin/env python3
"""Validate generated Obsidian Markdown without modifying the vault."""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote


WIKILINK_RE = re.compile(r"!?(?:\[\[)([^\]]+)(?:\]\])")
GITHUB_BLOB_RE = re.compile(
    r"https://github\.com/[^/\s)]+/[^/\s)]+/blob/([^/\s)#]+)(?:/[^\s)#]+)?"
)
FENCE_RE = re.compile(r"^\s*((?:\x60){3,}|~{3,})(.*)$")
TOP_LEVEL_YAML_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:")
PLACEHOLDER_PATTERNS = (
    re.compile(r"\{\{[^{}]+\}\}"),
    re.compile(r"\[(?:TODO|TBD)\b", re.IGNORECASE),
    re.compile(r"\b(?:TODO|TBD|CHANGEME)\s*:", re.IGNORECASE),
)
HIDDEN_CHARACTERS = {
    "\ufeff": "byte-order mark",
    "\u200b": "zero-width space",
    "\u200c": "zero-width non-joiner",
    "\u200d": "zero-width joiner",
    "\u2060": "word joiner",
}


@dataclass(frozen=True)
class Finding:
    level: str
    path: Path
    message: str

    def render(self, base: Path) -> str:
        try:
            shown = self.path.relative_to(base)
        except ValueError:
            shown = self.path
        return f"{self.level}: {shown}: {self.message}"


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def markdown_files(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*.md") if path.is_file())


def read_utf8(path: Path) -> tuple[str | None, list[Finding]]:
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, [Finding("ERROR", path, f"not valid UTF-8: {exc}")]
    except OSError as exc:
        return None, [Finding("ERROR", path, f"cannot read file: {exc}")]

    findings = []
    for character, label in HIDDEN_CHARACTERS.items():
        if character in text:
            findings.append(Finding("ERROR", path, f"contains {label}"))
    return text, findings


def check_frontmatter(path: Path, text: str) -> list[Finding]:
    if not text.startswith("---\n"):
        return []
    lines = text.splitlines()
    try:
        closing = lines.index("---", 1)
    except ValueError:
        return [Finding("ERROR", path, "frontmatter is not closed with ---")]
    if closing == 1:
        return [Finding("ERROR", path, "frontmatter is empty")]

    findings = []
    top_level_keys = []
    for number, line in enumerate(lines[1:closing], start=2):
        if "\t" in line:
            findings.append(Finding("ERROR", path, f"frontmatter line {number} contains a tab"))
        if line and not line.startswith((" ", "-", "#")):
            if TOP_LEVEL_YAML_RE.match(line):
                top_level_keys.append(line.split(":", 1)[0])
            else:
                findings.append(
                    Finding("ERROR", path, f"frontmatter line {number} is not a YAML mapping entry")
                )
    duplicates = sorted({key for key in top_level_keys if top_level_keys.count(key) > 1})
    if duplicates:
        findings.append(
            Finding("ERROR", path, f"duplicate frontmatter keys: {', '.join(duplicates)}")
        )
    return findings


def check_fences(path: Path, text: str) -> list[Finding]:
    opened: tuple[str, int, int] | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE_RE.match(line)
        if not match:
            continue
        marker = match.group(1)
        character = marker[0]
        length = len(marker)
        if opened is None:
            opened = (character, length, number)
        elif character == opened[0] and length >= opened[1]:
            opened = None
    if opened:
        return [
            Finding(
                "ERROR",
                path,
                f"unclosed {opened[0] * opened[1]} fence opened on line {opened[2]}",
            )
        ]
    return []


def check_placeholders(path: Path, text: str) -> list[Finding]:
    findings = []
    for pattern in PLACEHOLDER_PATTERNS:
        match = pattern.search(text)
        if match:
            excerpt = match.group(0).replace("\n", " ")
            findings.append(Finding("ERROR", path, f"contains placeholder {excerpt!r}"))
    return findings


def first_h1(text: str) -> str:
    in_fence = False
    fence_character = ""
    fence_length = 0
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if not in_fence:
                in_fence = True
                fence_character = marker[0]
                fence_length = len(marker)
            elif marker[0] == fence_character and len(marker) >= fence_length:
                in_fence = False
            continue
        if not in_fence and line.startswith("# "):
            return line[2:].strip()
    return ""


def normalized_title(value: str) -> str:
    value = re.sub(r"^\d+[\s._-]+", "", value.strip())
    value = re.sub(r"\s+", " ", value)
    return value.casefold()


def check_title(path: Path, text: str) -> list[Finding]:
    if path.name.casefold() in {"readme.md", "index.md"} or "moc" in path.stem.casefold():
        return []
    heading = first_h1(text)
    if not heading:
        return [Finding("WARNING", path, "no H1 heading found")]
    if normalized_title(path.stem) != normalized_title(heading):
        return [
            Finding(
                "WARNING",
                path,
                f"filename/H1 differ ({path.stem!r} vs {heading!r})",
            )
        ]
    return []


def build_vault_index(vault_root: Path) -> tuple[dict[str, list[Path]], set[Path]]:
    by_stem: dict[str, list[Path]] = defaultdict(list)
    absolute_paths: set[Path] = set()
    for path in markdown_files(vault_root):
        resolved = path.resolve()
        absolute_paths.add(resolved)
        by_stem[path.stem.casefold()].append(resolved)
    return by_stem, absolute_paths


def resolve_wikilink(
    raw_target: str,
    source: Path,
    vault_root: Path,
    by_stem: dict[str, list[Path]],
    absolute_paths: set[Path],
) -> bool:
    target = unquote(raw_target.split("|", 1)[0].split("#", 1)[0]).strip()
    if not target:
        return True
    if re.match(r"^[a-z][a-z0-9+.-]*://", target, re.IGNORECASE):
        return True

    target_path = Path(target)
    candidates = []
    for base in (source.parent, vault_root):
        candidate = base / target_path
        if candidate.suffix.casefold() != ".md":
            candidate = candidate.with_suffix(".md")
        candidates.append(candidate.resolve())
    if any(candidate in absolute_paths for candidate in candidates):
        return True
    return bool(by_stem.get(target_path.stem.casefold()))


def check_wikilinks(
    path: Path,
    text: str,
    vault_root: Path,
    by_stem: dict[str, list[Path]],
    absolute_paths: set[Path],
) -> list[Finding]:
    findings = []
    for match in WIKILINK_RE.finditer(text):
        target = match.group(1)
        if not resolve_wikilink(target, path, vault_root, by_stem, absolute_paths):
            findings.append(Finding("ERROR", path, f"unresolved WikiLink [[{target}]]"))
    return findings


def check_pinned_links(path: Path, text: str) -> list[Finding]:
    findings = []
    for match in GITHUB_BLOB_RE.finditer(text):
        revision = match.group(1)
        if not re.fullmatch(r"[0-9a-fA-F]{40}", revision):
            findings.append(
                Finding(
                    "ERROR",
                    path,
                    f"GitHub blob link is not pinned to a 40-character commit: {revision}",
                )
            )
    return findings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="Generated note folder")
    parser.add_argument(
        "--vault-root",
        type=Path,
        help="Obsidian vault root; defaults to the output folder",
    )
    parser.add_argument(
        "--require-pinned-links",
        action="store_true",
        help="Require every GitHub /blob/ link to use a 40-character commit",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = args.output_dir.expanduser().resolve()
    vault_root = (args.vault_root or output_dir).expanduser().resolve()

    if not output_dir.is_dir():
        print(f"ERROR: output directory does not exist: {output_dir}", file=sys.stderr)
        return 2
    if not vault_root.is_dir():
        print(f"ERROR: vault root does not exist: {vault_root}", file=sys.stderr)
        return 2
    if not is_within(output_dir, vault_root):
        print(
            f"ERROR: output directory is outside vault root: {output_dir}",
            file=sys.stderr,
        )
        return 2

    files = markdown_files(output_dir)
    if not files:
        print(f"ERROR: no Markdown files found under {output_dir}", file=sys.stderr)
        return 2

    for path in files:
        if not is_within(path.resolve(), output_dir):
            print(f"ERROR: Markdown path escapes output folder: {path}", file=sys.stderr)
            return 2

    by_stem, absolute_paths = build_vault_index(vault_root)
    findings: list[Finding] = []
    for path in files:
        text, read_findings = read_utf8(path)
        findings.extend(read_findings)
        if text is None:
            continue
        findings.extend(check_frontmatter(path, text))
        findings.extend(check_fences(path, text))
        findings.extend(check_placeholders(path, text))
        findings.extend(check_title(path, text))
        findings.extend(check_wikilinks(path, text, vault_root, by_stem, absolute_paths))
        if args.require_pinned_links:
            findings.extend(check_pinned_links(path, text))

    for finding in findings:
        print(finding.render(output_dir))

    error_count = sum(finding.level == "ERROR" for finding in findings)
    warning_count = sum(finding.level == "WARNING" for finding in findings)
    print(
        f"Validated {len(files)} Markdown files: "
        f"{error_count} error(s), {warning_count} warning(s)."
    )
    return 1 if error_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
