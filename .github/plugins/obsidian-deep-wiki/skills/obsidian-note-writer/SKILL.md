---
name: obsidian-note-writer
description: Write source-grounded Obsidian Markdown from an approved evidence packet. Use when producing an MOC, architecture chapters, call-path notes, or a source index with UTF-8, YAML frontmatter, sparse WikiLinks, useful diagrams, and explicit source-versus-inference labels.
---

# Obsidian Note Writer

Convert approved research into navigable Obsidian notes without weakening evidence quality or vault safety.

## Writing Workflow

1. Confirm the approved output folder and inventory existing filenames before writing.
2. Copy the appropriate template from `assets/`: MOC, chapter, or source index.
3. Write UTF-8 Markdown with concise YAML containing only useful properties.
4. Keep filename, H1, note role, and MOC label consistent.
5. Explain the main runtime path before secondary features.
6. Attach pinned source citations to material implementation claims.
7. Separate source facts, official documentation, external material, inference, and unknowns.
8. Add sparse WikiLinks only when the target exists in the planned note set or vault.
9. Add tables for exact mappings and diagrams for multi-step flows, branching, state, or hierarchy. Do not satisfy diagram quotas.
10. For every accepted diagram, use its content and style evidence packets and apply the diagram rules below.
11. Run the Markdown validator and the selected diagram engine's checks; repair deterministic failures before handoff.

## Diagram Rules

- Choose the engine from reading scope. Use `$archify` for a source-grounded system overview, end-to-end data/request flow, cross-service/API main path, or lifecycle spanning multiple runtime units. Use `$diagram-design` for a focused chapter-level relationship, local module or function path, Agent-loop detail, data structure, or an inline note figure. Do not create diagrams that merely repeat prose.
- For `$archify`, choose the matching architecture, workflow, sequence, dataflow, or lifecycle type; keep a bounded main path, place the typed JSON specification and delivered self-contained HTML in `diagrams/`, then link the HTML relatively from the note. Run Archify `validate`, final `deliver`, and `visual-check`; record the receipt and truthful visual-review status. Automated screenshots are evidence, not a visual-review pass.
- For `$diagram-design`, select the semantic pattern and visual type from the evidenced relationship, then follow the matching reference, complexity budget, accessibility contract, and self-check.
- Match repository style only from recorded evidence. Preserve exact architecture and call-flow semantics even when adapting palette, typography, shapes, spacing, density, or light/dark treatment.
- Use Diagram Design's default style and label it as default when style evidence is weak or absent. Do not claim a repository or brand match from a logo color alone.
- Write diagram assets only to `diagrams/` inside the approved output folder. Link standalone Archify HTML with a relative Markdown link. Embed SVG or PNG only when it was explicitly requested and exported under the selected engine's rules; do not maintain duplicate diagram engines for the same topology by default.
- Do not create or change `.diagram-design`, shared profiles, or the installed Diagram Design style guide without explicit user approval.
- If the selected engine is unavailable, use a fenced `mermaid` block in the note. Preserve the same source-grounded topology and use reliable repository-derived theme variables when supported; otherwise keep Mermaid defaults.
- Do not use Mermaid as a silent fallback for a failed Archify or Diagram Design validation. Repair the artifact or disclose the unresolved failure.
- State the diagram engine, style source, and whether the result is exact, approximate, default, or fallback in the note or source index.

## Obsidian Rules

- Produce one MOC, focused chapter notes, and one source/reference index.
- Prefer readable note titles over numeric prefixes unless the vault convention requires ordering.
- Use callouts when they convey evidence status, risk, or an important boundary.
- Keep code fences paired and specify a language when known.
- Do not add dense reciprocal links merely to create a graph.
- Do not write into clipping or raw-source folders unless requested.
- Do not change files outside the approved output folder.
- Never silently overwrite an existing note.
- Never claim a test, benchmark, or command passed without observed output.

Follow [references/obsidian-output-contract.md](references/obsidian-output-contract.md) and preserve unresolved gaps in the final note rather than filling them with plausible prose.
