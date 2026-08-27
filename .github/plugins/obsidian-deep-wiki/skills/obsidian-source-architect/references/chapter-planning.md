# Chapter Planning Checklist

## Repository Brief

Record:

- repository purpose as claimed by README;
- implementation-confirmed purpose;
- language and package/build manifests;
- executable entry points and public APIs;
- core/domain modules;
- adapters, persistence, interfaces, and extensions;
- test layouts and CI commands;
- recent commits likely to affect architecture;
- exact commit and canonical remote.

## Chapter Record

Each chapter plan must answer:

| Field | Required content |
| --- | --- |
| Question | One behavior or architectural decision the reader will understand |
| Sources | Concrete files and symbols, not directories alone |
| Path | One entrypoint-to-effect call path or producer-to-consumer data path |
| Contracts | Inputs, outputs, state owner, mutations, and external boundaries |
| Failure | Errors, cancellation, retry, cleanup, persistence, and recovery |
| Tests | Specific tests and honest execution status to establish |
| Visualization | Diagram/table only when it improves comprehension; for a diagram record content evidence, selected engine and type, scope (macro or focused), complexity budget, style sources/confidence, and Mermaid availability fallback |
| Completion | Observable evidence required before the chapter is considered grounded |

## Sizing

- Small: 4–6 chapters.
- Medium: 6–10 chapters.
- Large: split by subsystem before planning detailed chapters.

Always add one MOC and one source/reference index. Prefer fewer grounded chapters to broad, shallow coverage.
