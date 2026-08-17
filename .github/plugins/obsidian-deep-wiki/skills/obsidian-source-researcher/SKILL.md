---
name: obsidian-source-researcher
description: Investigate a repository by tracing real entrypoint-to-terminal code paths and collecting commit-pinned evidence for Obsidian source notes. Use for architecture research, call-flow analysis, state and failure contracts, dependency boundaries, tests, CI, and claim verification.
---

# Obsidian Source Researcher

Produce an evidence packet, not a file-name summary. Read implementations and follow actual calls until the requested behavior terminates or crosses a clearly named external boundary.

## Investigation Workflow

1. Start from the architect's question, files, symbols, and exact commit.
2. Locate the executable entry point or public API that initiates the behavior.
3. Trace calls through dispatch, orchestration, domain logic, adapters, persistence, and output.
4. Record branch conditions, state mutations, data contracts, error translation, cancellation, retry, cleanup, and persistence behavior.
5. Inspect tests that execute the path. Distinguish unit, integration, end-to-end, fixture-only, and unexecuted test evidence.
6. Inspect CI to learn which commands are configured; do not claim CI or tests passed unless they were actually run and their output was observed.
7. Verify schema and type declarations against runtime producers and consumers.
8. Build pinned GitHub citations with the exact 40-character commit and narrow line ranges.
9. For every planned diagram, build a diagram evidence packet that maps each node, edge, label, group, and boundary to source evidence. Separately record repository-owned visual-style evidence and confidence; do not use branding evidence to infer runtime structure.
10. Report confidence, contradictions, unexplored areas, and remaining questions.

## Evidence Classes

Classify every material claim as one of:

- **Source fact** — observed in implementation, configuration, tests, or commit history.
- **Official documentation** — from the repository owner or dependency maintainer.
- **External claim** — from an article, issue comment, benchmark, or third party.
- **Inference** — reasoned from evidence but not explicitly implemented or stated.
- **Unknown** — evidence is missing, contradictory, generated, or not inspected.

Never promote an inference or documentation claim to a source fact.

## Depth Standard

For each important behavior, capture:

- initiator and terminal effect;
- ordered functions, methods, or handlers;
- inputs and outputs at boundaries;
- ownership of mutable state;
- expected and exceptional exits;
- external systems crossed;
- test coverage and observed execution status.

Use [references/evidence-standard.md](references/evidence-standard.md) for citation and evidence requirements.

## Diagram Evidence

Keep diagram content and presentation evidence separate:

- **Content packet** — node names, ordered edges, direction, conditions, state boundaries, external systems, and citations.
- **Style packet** — source paths or URLs for design tokens, documentation styles, existing diagrams, logos, or screenshots; extracted palette, typography, shape/density cues; and confidence.
- **Unknowns** — relationships or style choices that the repository does not establish.

Do not include an edge merely to make the layout symmetrical. Do not turn directory adjacency, visual proximity, or a README claim into a runtime connection.
