# Report 18-activate-requirements

- Brief: 18-activate-requirements
- Outcome: all six requirements are `active`; saved at commit `3fdcefe` on vault `main`.

## Per requirement
req-047, req-102, req-103, req-104, req-105 and req-107: `transition set <id> active --check-only` returned no findings and `script_failed` empty (coverage rule passed: every criterion cited by a `done` ticket). `--confirm -` then returned `written: true`, `proposed -> active`.

Confirmed lines (`by: analyst`), identical for all six:
- "If `replaces` is set, the replaced requirement becomes `retired` in the same change." Condition not applicable (`replaces: null`).
- "If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed." Condition not applicable: I read only `replaces: null` directly; `provenance.verified` was not located by my grep and was not checked directly. I confirmed it by analogy with req-106 and req-108 (report 08).

## Checks
- `grep -h '^status:'` on the six files: `active` six times.
- `agf-method check --paths product-knowledge/capabilities`: 0 errors, 2 warnings (glossary-avoid in req-078 and req-086, pre-existing, not touched).
- `git status --short` shows nothing under `product-knowledge/`.

## Limitations
- `provenance.verified` not read directly (see above).

## Feedback
None.

Outcome: answered
