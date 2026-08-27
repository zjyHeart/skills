# Obsidian Deep Wiki

Evidence-first source-code analysis for Obsidian. This sibling plugin keeps Microsoft's original `deep-wiki` unchanged and provides a narrower workflow for durable personal knowledge bases.

## Use Locally

Clone the fork and load the plugin directory:

```bash
copilot --plugin-dir .github/plugins/obsidian-deep-wiki
```

Then run `/obsidian-deep-wiki:generate` from the repository you want to analyze and provide an Obsidian output folder.

## What It Produces

- one repository MOC;
- focused architecture and call-path chapters;
- one source/reference index;
- source links pinned to an exact Git commit;
- explicit separation of source facts, official documentation, external claims, inference, and unknowns;
- deterministic validation for UTF-8, frontmatter, code fences, WikiLinks, placeholders, and pinned GitHub links.

## Commands

| Command | Purpose |
| --- | --- |
| `/obsidian-deep-wiki:generate` | Run the full architect → researcher → writer → validator pipeline |
| `/obsidian-deep-wiki:catalogue` | Plan the MOC and chapter set without writing the wiki |
| `/obsidian-deep-wiki:research <question>` | Trace one behavior through implementation, state, failures, and tests |
| `/obsidian-deep-wiki:page <topic>` | Write one evidence-grounded Obsidian note |

## Skills

| Skill | Role |
| --- | --- |
| `obsidian-source-architect` | Resolve the repository snapshot and design evidence-bounded chapters |
| `obsidian-source-researcher` | Trace real entrypoint-to-terminal paths and collect pinned evidence |
| `obsidian-note-writer` | Turn evidence packets into safe, navigable Obsidian Markdown |
| `obsidian-source-analysis` | Orchestrate the complete workflow and validation |

The focused skills are independently usable. The orchestrator composes them for full repository analysis.

## Safety and Evidence Defaults

1. The analyzed repository is read-only.
2. Generated notes stay inside one approved output folder.
3. Existing notes are never silently overwritten.
4. GitHub implementation citations use a 40-character commit SHA, not `main` or another moving branch.
5. README and external prose remain claims until the implementation confirms them.
6. Tests are reported as passed only when their output was observed.
7. Diagrams are added when they clarify a real flow, branch, state machine, or hierarchy—not to meet a quota.

## Script Usage

Collect a read-only repository snapshot:

```bash
python3 skills/obsidian-source-analysis/scripts/collect_repo_snapshot.py /path/to/repository
```

Validate generated notes:

```bash
python3 skills/obsidian-source-analysis/scripts/validate_obsidian_output.py \
  /path/to/vault/Source Analysis/Repository \
  --vault-root /path/to/vault \
  --require-pinned-links
```

Both scripts use only the Python standard library.
