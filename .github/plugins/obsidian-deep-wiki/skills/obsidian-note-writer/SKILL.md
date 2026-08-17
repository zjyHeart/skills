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
10. Run the validator and repair deterministic failures before handoff.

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
