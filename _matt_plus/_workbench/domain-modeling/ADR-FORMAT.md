# ADR Format

Reached from `skill://domain-modeling` when a decision is being recorded.

ADRs live in `docs/adr/`, sequential numbering `0001-slug.md`, `0002-slug.md`. Create the folder lazily, only when the first ADR is needed.

## The gate: default is no ADR

An ADR is a current-state reading surface, not a diary. Creation is rare. A feature, fix, or tuning change may add zero records.

Create a **new family** only when all three tests pass, and you can write each proof in one sentence:

1. **Hard to reverse** — name the cost of changing your mind later.
2. **Surprising without context** — name the wrong assumption a future reader will make from the code alone.
3. **Real trade-off** — name the rejected alternative and why it lost.

If any proof will not write, there is no ADR. The decision goes to the spec, the code, or the commit message. "We did the obvious thing" is not a record.

Before proposing a new family, search the active set (`grep` the candidate terms in `docs/adr/`). If an existing family shares the same future reader and the same rejected alternative, extend that family instead — a new file is forbidden for absorbable content. The proposal to the user states: the three proofs, the families searched, and why absorption fails.

**User confirmation creates the file.** An agent-initiated candidate stays a proposal in your reply until the user confirms it. The user's explicit instruction to record a specific named decision is that confirmation; a conditional "record it if it belongs" is not — the gate decides. Edits inside an existing family, within work the user already approved, need no separate confirmation.

### What qualifies

- Architectural shape; integration patterns between contexts.
- Platform, protocol, or datastore choices others depend on (lock-in at a seam).
- Boundary and scope decisions, including the explicit no-s.
- Deliberate deviations from the obvious path.
- Constraints not visible in the code (compliance, partner contracts, floors).
- A non-obvious rejection a future reader will plausibly re-propose.

### What never qualifies

- Feature behavior, UI/export formats, layout, sizes, copy of a surface.
- Thresholds, tuning values, list contents, cache sizes.
- Bug fixes, test procedures, refactors behind the same seam.
- Dependency bumps or library swaps behind the same seam (see the vendor rule below).
- Anything already stated in the spec, `DESIGN.md`, the lane doc, or the code.

## Size caps (hard, not targets)

- **One family ≤ 3,000 characters.** A family over the cap shrinks, splits, or merges before anything is added to it.
- **One decision paragraph ≤ 3 sentences and ≤ 600 characters.**
- **Active set ≤ 12k tokens (~48k characters) per reading surface.** The cap is a ceiling, not a target; there is no minimum.

Measure the numbered records only, never the README:

```sh
wc -c docs/adr/[0-9]*.md        # per family, then total
find docs/adr -maxdepth 1 -name '[0-9]*.md' -exec cat {} + | wc -m
```

```powershell
Get-ChildItem docs/adr -File | Where-Object Name -match '^\d' | Select-Object Name, Length
```

A big project gets more reading surfaces, not a bigger one: system-wide decisions stay in `docs/adr/`; context decisions go under `src/<context>/docs/adr/` (`GLOSSARY-MAP.md` routes to them). Keep root set plus the one context set a task reads under the same 12k. If a single context still exceeds it, split the context; do not raise the ceiling.

## Slop ban list: never in an ADR

- Version numbers, pins, hashes, byte/KB/MB sizes, dates.
- File inventories and paths beyond naming the seam once.
- Function, field, signature, enum, or step lists.
- Cache sizes/keys, counts, and threshold enumerations.
- License filenames, test procedures, commit references.

The rot test: **if a fact rots when a dependency bumps or a file moves, it does not belong.** Write the choice and why, in names, not inventory; the manifest, lockfile, code, and spec hold the rest.

Vendor rule: record the distribution constraint, never the inventory. A vendored library behind an unchanged seam is a manifest/code fact, not a decision. Write the choice once:

> Bad (real specimen, trimmed): "**Vendor text libraries in `3rdparty/`** `wink-nlp` 2.4.0 with `wink-eng-lite-web-model` 1.8.1 (`3rdparty/wink-nlp-2.4.0.mjs`, pos stage only) replaces `compromise` … copies both upstream MIT license texts beside it (`wink-nlp-2.4.0-LICENSE.txt`, …) … 11,313,858 B … 3,655,392-byte bundle … bounded 256-entry LRU keyed by `s:` …" — 600+ characters to say the next line.
>
> Good: "**Vendored locally, failures fatal.** All runtime libraries and weights ship in `3rdparty/`; remote load is disabled and a missing asset stops the operation. CDN/runtime-fetch was rejected: network failure must not become a silent degraded lane."

## Editing: rewrite, never append

- **No "Amendment (date):" paragraphs or changelog headings. Ever.** Dated accretion is a diary, and it only grows.
- An edit states the current decision. Every added sentence deletes or replaces the superseded sentence in the same edit. An edit that only adds is wrong.
- Match the caps, not neighboring density. Existing bloated ADRs are not a style guide; copy their size limits, not their paragraph length.
- Fix, tune, test, and refactor work does not touch an ADR in the same change unless it reverses a recorded decision. A reversal rewrites that paragraph (or the family, below) — it does not append a note under it.
- If a family is over cap, has dated amendments, or more than half its paragraphs need changes, rewrite it from scratch until it fits. Do not trim around the edges.

## Template

```md
# {Family title}

{1-2 sentences: the family's shared context and decision.}

**{Decision one}.** {1-3 sentences: what, why, and the rejected alternative only if non-obvious.}
**{Decision two}.** ...
```

No frontmatter, no status, no date — git history is the date. Each fact lives in exactly one family; if it lives elsewhere, cite that record instead of restating it. Default is no sections: `Considered Options` only when a future reader would plausibly re-propose the alternative (one line each, max three), `Consequences` only when the record does not already state the effect (one line each).

## Numbering and retirement

New families take the next number after the highest in use; numbers are never reused — except a whole-set compaction rewrite, in one commit, that renumbers sequentially and updates every citation. A minor change edits the family in place. A major change, or a change to half the family, writes a new family that restates the current state, deletes the old file, and lists the old number under Retired in the README; no `superseded by` stub stays in the active folder. If a family is too broad or changes often, split it; if two families are one decision, merge them.

The folder README maps the active families and retired numbers only; it is not a policy essay. The rules live here.
