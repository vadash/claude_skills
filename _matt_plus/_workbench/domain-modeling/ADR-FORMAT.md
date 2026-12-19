# ADR Format

Code says *what*; an ADR records only *why* — decisions that are hard to reverse and surprising without context. ADRs live in `docs/adr/` (`0001-slug.md`, `0002-slug.md`), created lazily on the first qualifying decision.

## Gate: default is zero ADR edits

An ADR is a current-state reading surface, not a PR summary or spec. Most features, fixes, tuning changes, and refactors touch **zero** ADRs. A plan or ticket saying "update ADR X" checks this gate; if nothing below passes, leave the ADR untouched.

Every **new family** and every **new paragraph inside an existing family** must clear all three proofs in one sentence each:

1. **Hard to reverse** — the cost of changing your mind later.
2. **Surprising without context** — the wrong assumption a future reader will make from code alone.
3. **Real trade-off** — the rejected alternative and why it lost.

Before creating a new family, `grep` candidate terms in `docs/adr/`. If an existing family shares the same future reader and trade-off space, **extend it** (rewriting in place to stay under cap). State the three proofs, families searched, and why absorption fails when proposing a new family.

**User confirmation creates a new file.** Agent-initiated new families stay proposals until confirmed (an explicit "record decision X" counts; conditional "record if it belongs" does not). Rewriting an existing family for approved work needs no separate confirmation, provided it clears the gate and caps below.

- **Qualifies**: architectural shape; inter-context seams; platform/protocol/datastore lock-in; explicit scope refusals ("we will not support X"); deliberate deviations from the obvious path; constraints invisible in code (legal/compliance, hardware floors, upstream bugs).
- **Skip (belongs in code, spec, `DESIGN.md`, lane doc, or commit message)**: feature walkthroughs, UI/export layouts, copy, defaults/thresholds/tuning, schema-migration compatibility notes, bug fixes, refactors, or library swaps behind the same seam.

## Writing dense, rot-proof prose

- **30-second lookup test**: delete any sentence or clause a reader can recover in 30 seconds by reading the owning file, config, or `--help`.
- **Why-only load**: every sentence must state a **decision**, a **rejected alternative**, or an **invariant invisible in code**. Cut narrative bridges, PR summaries, and step-by-step pipelines.
- **Rot test (record the class, never the parameters)**: omit anything that shifts on a tune, dependency bump, refactor, or schema increment — numbers, thresholds, timeouts, defaults, CLI flags, filter/query syntax, wire/format field lists, version pins, hashes, byte sizes, dates, migration footnotes, file inventories, and test procedures.

**Spec-water vs. ADR signal:**
> Bad (water + rot): "Normalize is two-pass linear `loudnorm` targeting -17 LUFS with `LRA=7` and `TP=-1.0`. Pass 1 runs FFmpeg to `-f null -` with `print_format=json`, reads `input_i`, `input_tp`, `input_lra`, `input_thresh`, and `target_offset` from stderr, and creates no intermediate file. Pass 2 applies them with `linear=true` inside libopus. Checkpoints written before the target existed read -20 LUFS and keep `/lufs--17` out of their identity."
>
> Good (why + trade-off): "**Two-pass linear mastering inside one lossy encode.** Loudness analysis runs to a null sink before the single Opus encode so chapters keep one lossy generation without single-pass dynamic pumping; non-finite measurements and live Settings previews fall back to single-pass."

**Vendor constraint vs. library inventory:**
> Bad: "`wink-nlp` 2.4.0 with `wink-eng-lite-web-model` 1.8.1 (`3rdparty/...`) replaces `compromise` … 11.3 MB … 256-entry LRU keyed by `s:` …"
>
> Good: "**Vendored locally, failures fatal.** Runtime libraries and weights ship offline under `3rdparty/`; missing assets fail fast instead of silently degrading over the network."

## Hard size caps (ceilings, not targets)

- **One family**: ≤ 3,000 characters. Shrink, split, or retire before adding if over.
- **One decision paragraph**: ≤ 3 sentences and ≤ 600 characters.
- **Active set per reading surface**: ≤ 10k tokens (~40k characters; repo may set lower). Measure numbered records only, never `README.md`:

```sh
python <skill-dir>/scripts/check_adrs.py .
```

Large repos add reading surfaces (`src/<context>/docs/adr/` routed by `GLOSSARY-MAP.md`) rather than raising the ceiling; keep root + active context combined under the cap.

## Editing: rewrite, never append

- **No dated amendments, changelog headings, or "formerly/no longer" history.** State only the current decision; git holds history.
- Match these caps, never neighbouring bloated ADRs.
- If a family exceeds cap, carries migration/history sediment, or >50% of its paragraphs changed, rewrite it from scratch.
- Delete any ADR whose rules moved to a lane doc, `DESIGN.md`, or code and no longer clear the gate.

## Template

```md
# {Family title}

{1–2 sentences: shared seam and core decision.}

**{Decision one}.** {Decision + why/rejected alternative. Optional second sentence for an invisible invariant.}
**{Decision two}.** ...
```

No frontmatter, status, or date. Each fact lives in one family; link instead of restating. Default to no subheadings: add `Considered Options` only for alternatives a future reader would plausibly re-propose (1 line each, max 3).

## Completion check (required before finishing any ADR edit)

1. **Cross-family check**: `grep` changed concepts across `docs/adr/` and update or delete any contradicting line in sibling families.
2. **Density check**: apply the 30-second lookup test and Rot test to every added or edited sentence; delete failures.
3. **Cap & link check**: run `scripts/check_adrs.py` against the repo root and fix any over-cap file, over-cap paragraph, or broken relative link.

## Numbering and retirement

Increment from the highest existing number; never reuse numbers except during a single-commit whole-set compaction updating all citations. Minor edits happen in place; major rewrites (>50%) replace with a new number, delete the old file, and list it under **Retired** in `docs/adr/README.md` (no stub files).

When initializing `docs/adr/README.md` in a repo, include the active/retired table plus a 3-line summary of the caps and Rot test so agents editing ADRs without loading this skill still hit the gate.
