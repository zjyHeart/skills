# Full Workflow

## Phase 1 — Snapshot

Resolve the repository and output boundary. Run the read-only snapshot script. If the tree is dirty, choose committed `HEAD` as the pinned evidence surface or label local-only evidence separately. Gate: repository root, remote, exact commit, branch, dirty status, manifests, entry points, tests, CI, and documentation are recorded.

## Phase 2 — Architecture Plan

Build the MOC, source index, chapter plan, and repository visual-style brief. Gate: every chapter has a concrete question, source targets, call/data path, failure/state/test evidence, useful visualization decision, diagram type and complexity budget when applicable, style sources and confidence, and completion criterion.

## Phase 3 — Research

Create one evidence packet per chapter and separate content/style packets for every accepted diagram. Gate: the primary behavior is traced from initiator to terminal effect; diagram nodes and edges map to evidence; branding evidence is not used to infer runtime structure; claim classes, citations, test status, confidence, and unknowns are explicit.

## Phase 4 — Writing

Inventory the destination, select templates, and create notes and diagram assets only within the approved folder. Prefer `$diagram-design`; use Mermaid only when that Skill is unavailable. Gate: the MOC provides a main reading path, every material implementation claim is source-grounded, each diagram reports its engine and style source, and all Diagram Design checks pass or unresolved failures are explicit.

## Phase 5 — Validation

Run the bundled validator with the vault root and pinned-link requirement. Repair deterministic errors and rerun. Gate: zero validation errors, or a transparent handoff that names each unresolved error.

## Handoff Record

Report:

- local root, canonical remote, and commit analyzed;
- output folder;
- files created, skipped, or left unchanged;
- diagram files, engine, style sources, confidence, and any Mermaid fallback;
- validation commands and observed results;
- test commands and observed results;
- configured or inspected but unexecuted tests;
- unknowns and intentionally uninspected areas.
