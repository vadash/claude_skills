---
name: implement
description: Implement a spec or issue as reviewed, committed slices, then push.
disable-model-invocation: true
---

You are the **Orchestrator** (`[YOU]`) for one ticket. `[YOU]` holds the plan, git state, and report (the run's memory). `[AGENTS]` marks subagent dispatches — source reading, diffs, and long logs live there so orchestrator context stays clean.

Use the runtime's inline/delegation policy to assign execution owners. When dispatching, use `task`, one batch per phase: top-level `context` (shared goal + constraints), `tasks[]` with `task` and `solutionSpace`; `scout` reads, `task` writes, `reviewer` reviews. Never pass `tools` (it strips the native toolset).

Authorises local commits and `git push` on the current branch, never a merge.

Flow: `[Scout if cold] → Plan → per slice [Development → Slice wall → Commit → review?] → End review → Final gate, push, report`.

## [YOU] Phase 0: Preflight

- `git status --porcelain` dirty → stop. The run must own every commit it reports.
- Record `git rev-parse HEAD` as **base** (the end review's fixed point). Stay on the current branch.
- **Spec**: `read` `issue://<N>` (`issue://<owner>/<repo>/<N>` when needed) plus its parent issue if any (`gh` only if the URI fails). State the ticket title before starting; if the reference is ambiguous, ask.
- Distil **R1…Rn** (numbered requirements every reviewer gets). Paste R1…Rn verbatim **plus the worked formula/example** into each slice `context` — the example is the acceptance.
- Spec gap that changes design → one question before Plan. Small gap → pick the boring option and report it.
- **Warm** run (design already in this conversation, e.g. after `to-spec` or `grilling`) skips Phase 1. **Cold** run (bare ticket reference) runs Phase 1.
- **Verification ownership:** read the repo's test policy, commands, and hook contract. Record the exact scoped checks, permitted development mode, and final-gate owner in the plan. Runtime safety constraints take precedence; repository policy chooses commands and coverage. Refresh changed tool/pin prerequisites before starting checks that depend on them.

## [AGENTS] Phase 1: Scout (cold only)

One batch, two `scout` tasks. Give each R1…Rn verbatim, repo root, and explicit questions:

- **Repo scout** (`skill://codebase-design`): touched files & callers, seam candidates, exact verification commands (from `package.json`/configs), standards doc paths (`AGENTS.md`, `CONTRIBUTING.md`, `CODING_STANDARDS.md`).
- **Domain scout** (`skill://domain-modeling`): canonical terms, `GLOSSARY.md` / ADR constraints, test fixtures & patterns to emulate.

Fixed output contract for both: ≤500 words, headings `Files / Seams / Commands / Standards`, every claim as `path:line`, no code.

## [YOU] Phase 2: Plan

1. **Public seam** — interface where tests observe behaviour without internals.
2. **Slices** — 1–3 green end-to-end tracer bullets, each with:
   - `Files` (write list) and `Read-only` (lifecycle owners to read, never edit: construction, event wiring, reset seams)
   - Targeted verification command, commit message, and **review flag**
   - Every file the suite needs at the boundary belongs in that slice; a slice needing its successor to go green isn't a boundary.
3. **Owners** — keep bounded work inline when runtime policy calls for it. Independent substantial work may run concurrently once shared prerequisites and interface contracts are settled and write scopes are disjoint. Sequence dependent slices; reuse the owner when work builds directly on its previous diff. Name one integration owner for each joined boundary.
4. **Review flags** — set once here: flag a slice if it touches the public seam, a contract a later slice consumes, spans multiple files, or is non-mechanical.

## [YOU] Phase 3: Slice loop

### [YOU / AGENTS] 3a Development

Execute with the owners selected in Plan. Each file has one live writer. Send changes to an active owner via `write agent://<id>`; transfer ownership only after that owner has stopped editing. Batch independent dispatches; sequence consumers of unfinished contracts.

**Development mode** (choose at preflight):
- **RED/GREEN allowed:** use the narrow development loop in `skill://tdd`. Its probes are separate from final verification; the named final-gate owner handles broader coverage.
- **Final-only runtime:** prepare tests and implementation statically, then run the scoped checks after edits settle. Report RED as **NOT RUN**; a compilation/setup failure is not behavioral RED evidence.

For delegated work, provide:

```markdown
Target slice: <description>
Public seam: <interface contract>
Files: <write paths>
Read-only: <lifecycle owners>
Development mode: <RED/GREEN allowed | final-only runtime>
Verification command: <exact scoped commands from repo policy>
Final-gate owner: <repository hook | orchestrator command; outside this worker's scope>

First read and follow: skill://tdd, skill://ponytail (plus skill://documenting-code when adding or refactoring comments/docstrings).
```

Brief rules:
- Use `grep` and ranged `read`; no `bash` grep/sed, no `history://` pulls.
- Ambiguity that changes tests → ask via `write agent://<id>` before inventing; small gap → boring option + report.
- Mechanical fallout in files read to verify (types, imports, format) → fix and report, don't ask.
- Follow the selected development mode and exact scoped commands; the named final-gate owner handles broader verification.
- Report tersely: changed files, commands, outcomes, and checked inputs. Include observed RED/GREEN evidence or explicit **RED NOT RUN** with the runtime constraint; never infer a passing check from a file timestamp.

### [YOU] 3b Slice wall

At the join, verify the slice and affected callers after their last relevant edit. Reuse an owner's recorded result only when its checked inputs are unchanged; run uncovered scoped tests/static checks rather than repeating an identical gate. Repository hooks remain enabled and own their configured checks.

On failure, return the output to the file's owner (or fix inline-owned work), then re-run the affected checks. One-line mechanical fixes may be handled by the integration owner.

### [YOU] 3c Commit

Clear temp files; update `.gitignore` if the slice produced debris. Record `HEAD` before committing as **slice base**. Stage by path, check `git status` (`git add -A` only if nothing unrelated is in the tree). One commit per slice:

```bash
git add <slice paths>
git commit -m "<type>(<scope>): <summary>"
```

No `closes` trailer per slice — it lands once in Phase 5 so fix commits cannot strand it mid-range.

### [AGENTS] 3d Slice review (flagged slices only)

Run `skill://implement/references/review.md` over `<slice base>..HEAD`. Both axes `PASS` → next slice. Otherwise fix, re-run slice wall, commit `fix(<scope>): address review findings`, then next slice (at most one review per slice).

## [AGENTS] Phase 4: End review

Run `skill://implement/references/review.md` over `<base>..HEAD` (max two passes: pass 2 only if pass 1 produced fixes; re-check pass-1 findings + fix diff). Fix, commit `fix(<scope>): address review findings`, copy any unclosed finding verbatim into the final report.

## [YOU] Phase 5: Final gate, push, and report

1. **Closing trailer:** inspect this run's commit messages (see `git log` below). Miss → amend tip to add `closes #<issue>` in body, once here so fix commits cannot strand it mid-range.
2. **Run the final gate through its named owner, then push:**
   - If the repository's pre-push hook owns the final gate, push once and wait for its result; do not precede it with an equivalent manual host/static gate.
   - Otherwise run the repository-defined final checks once for the final applicable revision, then push. Reuse already-covered checks where repository policy permits; this skill does not widen their scope or prescribe another full suite.
   - A failed gate is not bypassed. Fix the cause, verify the affected scope, and let the owner gate the corrected revision. Missing checks remain **NOT RUN**, not successful no-ops.
```bash
git log <base>..HEAD --format=%B | grep -qi "closes #<issue>"  # miss → amend tip to add `closes #<issue>` in body, then run step 2
git push          # no upstream → git push -u origin HEAD
git status -sb
```
3. **Report**: one row per slice, followed by open review findings and deferred questions:

| Slice | Commit | Review | Tests |
|---|---|---|---|

## Edit ownership

The selected **owner** makes the first edit in its write scope: `[YOU]` for inline work, the assigned Worker for delegated work. Keep plan, git state, and evidence with `[YOU]`. While an owner is editing, route design or multi-site follow-ups to that owner; do not create a competing writer. After handoff, the integration owner may handle mechanical fixes and cleanup, or explicitly take ownership under the runtime's inline/delegation policy.
