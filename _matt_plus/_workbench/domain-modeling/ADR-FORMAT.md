# ADR Format

Code says *what*; an ADR adds *why*. ADRs live in `docs/adr/` (`0001-slug.md`, `0002-slug.md`), created lazily when the first ADR is needed.

## Gate: default is no ADR

An ADR is a current-state reading surface, not a diary. Most features, fixes, and tuning changes add zero records.

Create a **new family** only when all three proofs write in one sentence each:

1. **Hard to reverse** — the cost of changing your mind later.
2. **Surprising without context** — the wrong assumption a future reader will make from code alone.
3. **Real trade-off** — the rejected alternative and why it lost.

If any proof fails, skip the ADR (put it in the spec, code, or commit message).

Before proposing a new family, `grep` candidate terms in `docs/adr/`. If an existing family shares the same future reader and rejected alternative, **extend it** — never create a sibling for absorbable content. State the three proofs, families searched, and why absorption fails when proposing a new family.

**User confirmation creates a new file.** Agent-initiated candidates stay proposals until confirmed (an explicit "record decision X" counts; conditional "record if it belongs" does not). Edits inside an existing family for approved work need no separate confirmation.

- **Qualifies**: architectural shape; inter-context integration; platform/protocol/datastore lock-in at a seam; boundary & scope decisions (including explicit no-s); deliberate deviations from the obvious path; constraints invisible in code (compliance, partner contracts, floors); non-obvious rejections likely to be re-proposed.
- **Never qualifies**: feature behaviour, UI/export formats, layout, copy; thresholds, tuning, cache sizes, list contents; bug fixes, test procedures, refactors or dependency/library swaps behind the same seam; anything already in the spec, `DESIGN.md`, lane doc, or code.

## Hard size caps (ceilings, not targets)

- **One family**: ≤ 3,000 characters (shrink, split, or merge before adding if over).
- **One decision paragraph**: ≤ 3 sentences and ≤ 600 characters.
- **Active set per reading surface**: ≤ 12k tokens (~48k characters). Measure numbered records only, never the README:

```sh
wc -c docs/adr/[0-9]*.md
find docs/adr -maxdepth 1 -name '[0-9]*.md' -exec cat {} + | wc -m
```
```powershell
Get-ChildItem docs/adr -File | Where-Object Name -match '^\d' | Select-Object Name, Length
```

Large repos add reading surfaces (`src/<context>/docs/adr/` routed by `GLOSSARY-MAP.md`) rather than raising the ceiling; keep root + active context combined under 12k tokens.

## Slop ban list

**Rot test**: if a fact rots when a dependency bumps or a file moves, omit it. Never include:
- Version numbers, pins, hashes, byte sizes, dates
- File inventories or paths beyond naming the seam once
- Function, field, signature, enum, or step lists
- Cache sizes/keys, counts, threshold tables, license filenames, test procedures, commit refs

**Vendor rule**: record the distribution constraint, never the library inventory:
> Bad: "`wink-nlp` 2.4.0 with `wink-eng-lite-web-model` 1.8.1 (`3rdparty/...`) replaces `compromise` … 11.3 MB … 256-entry LRU keyed by `s:` …"
>
> Good: "**Vendored locally, failures fatal.** All runtime libraries and weights ship in `3rdparty/`; remote load is disabled and a missing asset stops the operation. CDN/runtime-fetch was rejected: network failure must not become a silent degraded lane."

## Editing: rewrite, never append

- **No dated amendments or changelog headings.** Every edit states the current decision and deletes or replaces superseded text in the same edit.
- Match these caps, not neighbouring bloated ADRs.
- Fixes, tuning, tests, and refactors do not touch ADRs unless reversing a recorded decision (rewrite the paragraph or replace the family).
- If a family is over cap, has dated amendments, or >50% of its paragraphs changed, rewrite it from scratch.

## Template

```md
# {Family title}

{1–2 sentences: shared context and decision.}

**{Decision one}.** {1–3 sentences: what, why, and rejected alternative only if non-obvious.}
**{Decision two}.** ...
```

No frontmatter, status, or date (git holds dates). Each fact lives in one family; cite instead of restating. Default to no sections: `Considered Options` only for alternatives a reader would plausibly re-propose (1 line each, max 3); `Consequences` only for non-obvious effects not already stated (1 line each).

## Numbering and retirement

Increment from the highest existing number; never reuse numbers except during a single-commit whole-set compaction that updates all citations. Minor changes edit in place. Major changes (or >50% rewrite) write a new family restating current state, delete the old file (git keeps it), and list the old number under **Retired** in `docs/adr/README.md` — no `superseded by` stubs. Delete any ADR that no longer clears the gate.

`docs/adr/README.md` maps active families and retired numbers only; policy stays here.
