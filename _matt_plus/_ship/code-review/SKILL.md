---
name: code-review
description: Two-axis review of a branch, PR, or WIP diff. Fire it whenever the user asks to review their changes since some point, asks for a review before shipping or merging, points at a branch or pull request they want checked, or hands over a diff they just wrote and wants it looked at. It splits the review into a Standards axis and a Spec axis, runs both as parallel reviewers so neither pollutes the other, then reports them side by side.
---

Two-axis review of the changes since a fixed point (`<base>`) the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards and the smell baseline?
- **Spec**: does the code faithfully implement the originating issue or spec?

`[YOU]` is this thread (orchestrator: pins base, locates spec & standards, dispatches, aggregates). `[AGENTS]` are fresh parallel `reviewer` subagents — folding an axis into this thread defeats the separation. Read-only: leave the working tree untouched.

Each axis returns one canonical result artifact, validated before aggregation. The schema, CLI, exit codes, artifact handling, and no-filesystem-artifact fallback live in `skill://code-review/references/result-contract.md`.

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

Assign each reviewer its own result-artifact path outside the tracked tree before dispatch. Spawn both read-only `reviewer` subagents in one batch with fresh contexts. Each follows `skill://code-review/references/result-contract.md`: write the strict result JSON to its assigned artifact, validate it with the bundled CLI, and return only the validator's compact stdout. Never hand-write `PASS`.

- **Standards reviewer** — give both diff commands, the commit list, the standards file paths, `skill://code-review/references/smells.md`, and the artifact path:
  > Read `skill://code-review/references/smells.md` and `skill://code-review/references/result-contract.md` first. Record in the result JSON: (a) every documented-standard breach (cite file:line, verbatim offending quote, verbatim standard quote, reason); (b) every baseline smell (name it, quote the hunk, quote the baseline rule or name, give reason). Documented repo standards override the baseline. Skip anything tooling already enforces. Keep standards and security findings on this axis; never move spec deviations here. If the diff touches `docs/adr/`, also check ADR hygiene: flag hunks failing the 30-second lookup test (tuning parameters, CLI flags, schema-migration notes, mechanism walkthroughs) or contradicting another active ADR. A clean axis is `{"verdict":"PASS","findings":[]}`; any finding makes the verdict `FAIL`.
- **Spec reviewer** (skip if no spec) — give both diff commands, the commit list, the spec path or contents, and the artifact path:
  > Read `skill://code-review/references/result-contract.md` first. Record in the result JSON: (a) missing or partial spec requirements; (b) unrequested behaviour (scope creep); (c) requirements implemented incorrectly. For each finding cite file:line, verbatim offending quote, verbatim spec line, and reason. Keep spec deviations on this axis; never move standards or security findings here. A clean axis is `{"verdict":"PASS","findings":[]}`; any finding makes the verdict `FAIL`.

### Conditional lifecycle probe (review-only)

When the diff changes lifecycle transitions across service/controller/native or other asynchronous/language boundaries, include this probe in both review briefs. Each reviewer stays within its assigned axis.

- **Initiation:** follow the public request through the boundary calls; locate when an in-flight operation becomes visible to cancellation, not just when native work starts.
- **Cancellation and acknowledgement:** distinguish requesting Stop/cancel from completed teardown. Trace cancellation before entry, during work, and after failure; identify the acknowledgement that permits restart or replacement.
- **Ownership and recovery:** track who acquires, transfers, and releases resources on success, failure, and cancellation. Follow the resulting states into the next Start/profile-replacement path; check sockets, streams, jobs, native handles, and wake locks where present.
- **Ordering evidence:** work through at least one concrete adverse ordering with file:line anchors, for example Start accepted → Stop before native entry → late native entry/completion → restart or replacement. State the resulting controller/native state and resource ownership, including what rejects or waits for stale work. Per-function locks or “thread-safe” labels are not ordering evidence.

If an ordering violates the assigned standard/spec, include that sequence and its observable consequence in the finding's `reason`. Keep the existing result schema; this probe adds review reasoning, not a new automated gate or mandatory finding.

## [YOU] 5. Validate, then aggregate

Before aggregating, run the validator yourself on every axis artifact: `python <skill-dir>/scripts/review_result.py <artifact>`. Exit `0` is a clean `PASS`; exit `1` is `FAIL` with compact findings; exit `2`, a missing artifact, empty output, or unavailable validator is invalid. Fail closed: never treat invalid output as `PASS`, and do not aggregate it. Use the validator's output as the axis result; re-render from the artifact if the reviewer returned different text.

Present the validated results under `## Standards` and `## Spec`, keeping axes separate — never merge, rerank, or pick a single winner across axes. For each `FAIL`, include its cited findings. For a clean axis, write `PASS`.

Close with one line per axis: total findings and the worst issue *within that axis* (if any).

## Why two axes

A change can pass one axis and fail the other:
- Follows every convention, implements the wrong thing → **Standards pass, Spec fail.**
- Matches the spec, breaks repo conventions or security requirements → **Spec pass, Standards fail.**

Separate artifacts and reports prevent one axis from masking the other.
