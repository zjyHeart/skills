---
name: obsidian-source-analysis
description: Generate a complete, commit-pinned Obsidian source-code wiki from a local or remote Git repository. Use when the user wants repository architecture, real call paths, state and failure analysis, repository-matched architecture or flow diagrams, an MOC with linked chapters, source-layer separation, and deterministic validation.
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
2. Use `$obsidian-source-architect` to define the MOC, source index, chapter questions, source targets, call paths, visualization plan, visual-style evidence, and completion criteria.
3. Use `$obsidian-source-researcher` for every chapter. Require implementation-level evidence, commit-pinned citations, and an evidence packet for every accepted diagram.
4. Apply the diagram policy below. Route source-grounded macro diagrams to `$archify` and focused note diagrams to `$diagram-design`; use Mermaid only when the selected engine is unavailable.
5. Use `$obsidian-note-writer` to create the MOC, chapters, source index, and approved diagram assets only inside the approved folder.
6. Run `scripts/validate_obsidian_output.py OUTPUT --vault-root VAULT --require-pinned-links` and the checks required by the selected diagram engine.
7. Repair validation failures, rerun checks, and report the exact commands and observed results.
8. Summarize files created, commit analyzed, diagram engine and style sources, validations performed, unexecuted tests, fallbacks, and remaining unknowns.

## Diagram Policy

- Draw only when a visual materially clarifies architecture, a multi-step call path, branching, state, hierarchy, or a data model.
- Define each diagram from a source-grounded evidence packet: node inventory, labeled edges, direction, grouping, boundary semantics, and unresolved uncertainty. Never let styling alter topology or promote an inference to a source fact.
- Derive presentation style from repository-owned visual evidence in this order: explicit design tokens or styles; official documentation/site and existing diagrams; logos or screenshots. Record the source and confidence for palette, typography, shape language, spacing/density, and light/dark tone.
- Route by reading scope, not merely diagram type. Use `$archify` for a source-grounded system overview, end-to-end request or data flow, cross-service/API main path, or lifecycle spanning multiple runtime units. Keep one obvious primary path and a bounded component set; split distinct concerns into separate macro diagrams instead of making one dense map. Use `$diagram-design` for focused chapter-level diagrams: a local module, function or Agent-loop detail, one data structure, or a diagram intended to appear directly in the note body.
- For an `$archify` diagram, write its typed JSON specification and self-contained HTML under the approved output folder's `diagrams/` directory. Run Archify `validate` and final `deliver` at the selected quality profile, then run `visual-check`; link the resulting HTML from the MOC or relevant chapter with a relative Markdown link. Record the diagram type, evidence scope, validation receipt, and truthful visual-review status. Do not claim visual review from automated capture alone.
- For a `$diagram-design` diagram, follow its style gate, selected type reference, complexity budget, accessibility contract, and self-check. Treat the approved Obsidian output folder as the diagram project; never write a marker or generated asset into the analyzed repository.
- Do not mutate a shared Diagram Design profile, installed style guide, or project marker without explicit user approval. If reliable repository style evidence is absent, use Diagram Design's default style and label it as default rather than claiming a brand match.
- Save generated diagram files under `diagrams/` inside the approved output folder and link them from the relevant note. Archify HTML is the canonical artifact for a macro diagram; export SVG or PNG only when the user requests an inline static view. Do not maintain duplicate Archify, Diagram Design, and Mermaid versions of the same topology by default.
- If the selected engine is unavailable, use a fenced Mermaid diagram with the same evidence-grounded nodes, edges, labels, and boundaries. Apply repository-derived Mermaid theme variables only when their evidence is reliable; otherwise use the Mermaid default.
- Do not fall back to Mermaid merely because an Archify or Diagram Design artifact fails validation. Repair it or report the failure transparently.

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
