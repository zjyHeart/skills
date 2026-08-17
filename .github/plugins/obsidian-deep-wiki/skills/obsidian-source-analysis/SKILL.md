---
name: obsidian-source-analysis
description: Generate a complete, commit-pinned Obsidian source-code wiki from a local or remote Git repository. Use when the user wants repository architecture, real call paths, state and failure analysis, an MOC with linked chapters, source-layer separation, and deterministic validation.
---

# Obsidian Source Analysis

Orchestrate an evidence-first pipeline:

`architect → researcher → writer → validator`

This skill is the full workflow. Use the three focused skills independently only when the user asks for planning, investigation, or one note.

## Required Inputs

Resolve before writing:

- local repository root;
- canonical Git remote, if available;
- exact 40-character commit;
- approved Obsidian output folder;
- overwrite policy, defaulting to never overwrite.

If a remote repository is supplied but no local checkout exists, clone or otherwise obtain a readable checkout in a user-approved workspace before analysis.

## Workflow

1. Run `scripts/collect_repo_snapshot.py REPOSITORY --output SNAPSHOT.json` or inspect its JSON on stdout.
   - If `is_dirty` is true, analyze committed `HEAD` for pinned citations or label working-tree-only evidence as local and unpinned. Never cite dirty content as if it existed at `HEAD`.
2. Use `$obsidian-source-architect` to define the MOC, source index, chapter questions, source targets, call paths, and completion criteria.
3. Use `$obsidian-source-researcher` for every chapter. Require implementation-level evidence and commit-pinned citations.
4. Use `$obsidian-note-writer` to create the MOC, chapters, and source index only inside the approved folder.
5. Run `scripts/validate_obsidian_output.py OUTPUT --vault-root VAULT --require-pinned-links`.
6. Repair validation failures, rerun checks, and report the exact commands and observed results.
7. Summarize files created, commit analyzed, validations performed, unexecuted tests, and remaining unknowns.

## Safety Boundaries

- Treat the analyzed repository as read-only.
- Never write outside the approved output folder.
- Never silently overwrite existing notes.
- Inventory by path/title before opening a small related set of vault notes.
- Do not expose credentials, local secrets, or private file content in generated notes.
- Fixed-commit citations are mandatory for GitHub source links.
- A configured test command is not proof that tests pass.
- Keep the original repository's wording separate from organizer additions and inference.

## Resources

Read only what the current phase needs:

- [references/workflow.md](references/workflow.md) — phase gates and handoff contract.
- [references/evidence-standard.md](references/evidence-standard.md) — evidence labels and pinned citations.
- [references/obsidian-output-contract.md](references/obsidian-output-contract.md) — note and validation contract.
- `assets/MOC.md`, `assets/chapter.md`, `assets/source-index.md` — output templates.
- `scripts/collect_repo_snapshot.py` — read-only repository inventory.
- `scripts/validate_obsidian_output.py` — deterministic Obsidian checks.

Do not skip validation because the notes render successfully in one Obsidian session.
