---
name: obsidian-source-architect
description: Plan an evidence-based, commit-pinned source-code analysis as an Obsidian MOC and chapter set. Use when mapping a repository, choosing chapter boundaries, or deciding which files, symbols, call paths, tests, and failure modes each note must cover.
---

# Obsidian Source Architect

Turn a repository into a bounded research plan before prose is written. The plan must mirror verified runtime boundaries and give every chapter an acceptance criterion.

## Workflow

1. Resolve the repository root, canonical remote, exact 40-character commit, current/default branch, and approved output folder.
2. Inspect the README, manifests, tracked tree, executable entry points, tests, CI, recent commits, architecture notes, and repository-owned visual evidence such as design tokens, documentation styles, diagrams, logos, or screenshots.
3. Identify runtime units: entry points, core/domain logic, adapters, persistence, interfaces, and extensions.
4. Build a chapter plan:
   - small repository: 4–6 chapters;
   - medium repository: 6–10 chapters;
   - large repository: split by subsystem, then plan each subsystem independently.
5. Plan one MOC and one source/reference index in addition to the chapters.
6. Give each chapter all of the following:
   - the question it answers;
   - concrete source files and symbols to inspect;
   - at least one call path or data path to trace;
   - state, failure, cancellation, persistence, and test evidence to check;
   - a visualization only when it clarifies a real relationship, including its evidence-grounded nodes and edges, selected engine and type, complexity budget, style sources and confidence, and Mermaid fallback status;
   - a completion criterion.
7. Stop and report unknowns when the plan cannot be grounded in inspected source.

## Planning Rules

- Cite fixed commits. Do not plan citations against a moving branch.
- When the working tree is dirty, separate committed `HEAD` evidence from local-only changes; never attach a `HEAD` link to uncommitted content.
- Treat README, roadmap, release, and issue statements as claims until the implementation confirms them.
- Do not infer architecture only from directory names.
- Label conceptual diagrams as conceptual; never present them as import direction.
- Keep diagram topology and labels source-grounded. Repository style evidence may change palette, typography, shapes, and density, but never relationships or evidence status.
- For a macro source-analysis view—system overview, end-to-end data/request flow, cross-service/API main path, or multi-unit lifecycle—plan `$archify` with the matching architecture, dataflow, workflow, sequence, or lifecycle type. For a focused chapter-level relationship or inline note figure, plan `$diagram-design`. Plan Mermaid only as an availability fallback, not as a parallel duplicate.
- Inventory an existing vault by title and path first. Read only a small related set needed to preserve conventions and avoid collisions.
- Do not create MOCs in clipping or raw-material folders unless explicitly requested.
- Keep every planned write inside the approved output folder.
- Do not overwrite existing notes; choose a new folder or ask for direction.

## Deliverable

Return a compact repository brief, the exact citation base, a repository visual-style brief, a chapter table, and an explicit list of unknown or uninspected areas. Use [references/chapter-planning.md](references/chapter-planning.md) as the acceptance checklist.
