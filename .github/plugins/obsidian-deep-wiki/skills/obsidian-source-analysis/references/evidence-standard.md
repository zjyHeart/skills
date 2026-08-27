# Evidence Standard

## Claim Classes

Every material statement must use one of these classes:

| Class | Meaning | Acceptable basis |
| --- | --- | --- |
| Source fact | Directly observed behavior or configuration | Implementation, configuration, tests, or commit history |
| Official documentation | Maintainer-authored explanation | Repository docs or dependency documentation |
| External claim | Third-party statement | Article, issue comment, benchmark, or talk |
| Inference | Reasoned conclusion | Explicitly linked supporting evidence |
| Unknown | Not established | Missing, contradictory, generated, or uninspected evidence |

Documentation does not override runtime behavior. Inference must never be phrased as implementation fact.

## Call-Path Packet

For each investigated behavior, record:

1. initiating entry point or public API;
2. ordered files, symbols, and calls;
3. data shape at each important boundary;
4. branch predicates and state mutations;
5. terminal effect or external boundary;
6. errors, cancellation, retry, cleanup, and persistence;
7. tests that execute the path;
8. commands actually run and their observed result;
9. unresolved branches and confidence.

## Citation Contract

For GitHub implementation evidence use:

```text
https://github.com/OWNER/REPOSITORY/blob/FULL_40_CHARACTER_COMMIT/path/to/file#L10-L24
```

- Use the exact analyzed commit, never a moving branch.
- Prefer the narrowest line range that supports the claim.
- Cite the runtime implementation, not only a declaration or README.
- If a generated file is cited, identify its generator when known.
- Local-only repositories use `path/to/file:line` and state that links are unavailable.
- Record the commit once in the MOC and source index, then keep every remote source link consistent.

## Test Language

Use precise status:

- **Observed pass** — the command was executed and its successful output was observed.
- **Observed fail** — the command was executed and failed; preserve the relevant failure.
- **Configured** — found in CI, a manifest, or documentation but not executed.
- **Inspected** — test code was read but not executed.
- **Not checked** — outside the current scope.

Never report a test suite as passing based only on the presence of test files or CI configuration.
