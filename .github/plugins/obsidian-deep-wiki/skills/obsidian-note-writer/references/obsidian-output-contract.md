# Obsidian Output Contract

## Output Boundary

- Resolve both the vault root and approved output folder to absolute paths.
- Require the output folder to be equal to or contained by the vault root.
- Write Markdown and generated diagram assets only inside the approved output folder.
- Inventory existing filenames before writing.
- Default to no overwrite. If any target exists, stop, choose a non-conflicting folder, or obtain explicit direction.
- Treat clipping and raw-material folders as sources, not destinations, unless requested.

## Note Set

A complete repository analysis contains:

1. one MOC with the main reading path;
2. focused chapters built from evidence packets;
3. one source/reference index with commit and evidence-layer details.

Keep filenames, H1 headings, MOC labels, and note roles consistent.
Place optional diagram artifacts in an output-local `diagrams/` directory; do not write them into the analyzed repository.

## Markdown and Obsidian

- Encode every file as UTF-8 without a BOM.
- Use a short YAML mapping bounded by `---`.
- Suggested properties: `title`, `aliases`, `tags`, `source_repo`, `source_commit`, `status`.
- Use WikiLinks only for durable concepts or planned notes.
- Ensure each new WikiLink resolves by filename, relative path, or unique vault target.
- Pair code fences and include language identifiers when known.
- Use tables for exact mappings and diagrams for relationships that prose would obscure.
- Do not impose diagram counts.
- Keep placeholders such as `TODO`, `TBD`, `CHANGEME`, or template braces out of final notes.

## Diagram Integration

- Route by scope: use `$archify` for source-grounded system overviews, end-to-end data/request flows, cross-service/API main paths, and multi-unit lifecycles; use `$diagram-design` for focused chapter-level or inline-note diagrams.
- For Archify, store both the typed JSON specification and delivered standalone HTML under `diagrams/`; reference the HTML with a relative Markdown link. Its validation receipt and visual-review status must be recorded, and automated capture alone is not a visual-review pass.
- For Diagram Design, keep assets under `diagrams/` and follow its required checks. Embed SVG or PNG only when the user requested that format and the selected engine permits it.
- Use a fenced `mermaid` block only when the selected diagram engine is unavailable. Do not maintain duplicate Archify, Diagram Design, and Mermaid versions of the same topology by default.
- Record the engine, diagram type, evidence scope, repository style sources, confidence, and fallback/default status in the relevant note or source index.
- Keep content evidence separate from style evidence. Presentation choices must not change nodes, edges, direction, conditions, or evidence classification.

## Evidence Presentation

Use clear labels or callouts:

- `[!source]` for implementation evidence;
- `[!info]` for official documentation;
- `[!quote]` for external claims;
- `[!note]` for inference;
- `[!warning]` for unknowns, conflicts, or unexecuted checks.

A callout is optional when inline wording is already unambiguous. Do not relabel unsupported prose as a source fact.

## Validation Gate

Before handoff, check:

- UTF-8 and hidden characters;
- YAML/frontmatter shape;
- paired code fences;
- resolvable WikiLinks;
- filename/H1 consistency where applicable;
- no placeholders;
- GitHub `/blob/` source links pinned to a 40-character commit;
- all created paths are inside the approved output folder.
- every linked diagram asset exists; every Diagram Design artifact passed its required checks or has a disclosed failure; and every Archify artifact has a successful `validate` and `deliver` receipt plus a truthful `visual-check`/visual-review status.

Report the command and observed result. Rendering in Obsidian is not a substitute for deterministic checks.
