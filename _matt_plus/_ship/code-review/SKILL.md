---
name: code-review
description: Two-axis review of a branch, PR, or WIP diff. Fire it whenever the user asks to review their changes since some point, asks for a review before shipping or merging, points at a branch or pull request they want checked, or hands over a diff they just wrote and wants it looked at. It splits the review into a Standards axis and a Spec axis, runs both as parallel reviewers so neither pollutes the other, then reports them side by side.
---

Two-axis review of the changes since a fixed point (`<base>`) the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards and the smell baseline?
- **Spec**: does the code faithfully implement the originating issue or spec?

`[YOU]` is this thread (orchestrator: pins base, locates spec & standards, dispatches, aggregates). `[AGENTS]` are fresh parallel `reviewer` subagents — folding an axis into this thread defeats the separation. Read-only: leave the working tree untouched.

## [YOU] 1. Pin the base

Whatever ref the user named is `<base>` (SHA, branch, tag, `main`, `HEAD~5`). If none was named, ask — never guess `main`.

The changes to review are:
- `git diff --merge-base <base>` (committed + WIP changes against merge-base)
- `git ls-files --others --exclude-standard` (untracked files)
- `git log <base>..HEAD --oneline` (commits)

Confirm `git rev-parse <base>` resolves and the diff (including untracked files) is non-empty before dispatching. Fail here once rather than inside two subagents.

## [YOU] 2. Find the spec

Hunt in order and stop at the first hit:

1. Issue references in commit messages (`#123`, `Closes #45`, GitLab `!67`), fetched via `docs/agents/issue-tracker.md` (missing → tell the user to run `/skill:setup-matt-pocock-skills`).
2. A path passed as an argument.
3. A spec under `docs/`, `specs/`, or `.scratch/` matching the branch or feature.
4. Ask the user. If there is no spec, skip the Spec axis and note the absence in the report — never invent one.

## [YOU] 3. Find the standards

Collect every repo doc describing how code is written (`CODING_STANDARDS.md`, `CONTRIBUTING.md`, `AGENTS.md`, lint configs expressing intent).

The smell baseline always applies on top and lives in `skill://code-review/references/smells.md`. Point the Standards reviewer at that URI instead of pasting the list.

## [AGENTS] 4. Dispatch both reviewers in parallel

Spawn both read-only `reviewer` subagents in one batch with fresh contexts.

- **Standards reviewer** — give both diff commands, the commit list, the standards file paths, and `skill://code-review/references/smells.md`:
  > Read `skill://code-review/references/smells.md` first. Report, per file/hunk: (a) every documented-standard breach (cite file + rule); (b) every baseline smell (name it, quote the hunk). Documented breaches can be hard; smells are judgement calls, and documented repo standards override the baseline. Skip anything tooling already enforces. If the diff touches `docs/adr/`, also check ADR hygiene: flag hunks failing the 30-second lookup test (tuning parameters, CLI flags, schema-migration notes, mechanism walkthroughs) or contradicting another active ADR.
- **Spec reviewer** (skip if no spec) — give both diff commands, the commit list, and the spec path or contents:
  > Report: (a) missing or partial spec requirements; (b) unrequested behaviour (scope creep); (c) requirements implemented incorrectly. Quote the spec line behind each finding.

## [YOU] 5. Aggregate

Present the reports under `## Standards` and `## Spec`, verbatim or lightly cleaned. Keep them separate — never merge, rerank, or pick a single winner across axes.

Close with one line per axis: total findings and the worst issue *within that axis* (if any).

## Why two axes

A change can pass one axis and fail the other:
- Follows every convention, implements the wrong thing → **Standards pass, Spec fail.**
- Matches the spec, breaks repo conventions → **Spec pass, Standards fail.**

Separate reports prevent one axis from masking the other.
