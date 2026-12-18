---
name: issue-chain
description: Run a queue of issues through implement one at a time, gating each ticket on git state.
disable-model-invocation: true
---

# Issue Chain

A thin sequential queue with a git gate. `[YOU]` is this thread (orchestrator); `[AGENTS]` is a subagent dispatch. Authorises one `implement` worker per ticket and pushing their commits — the chain itself implements, edits, stages, and commits nothing.

Tickets run strictly one at a time, in queue order: no dependency analysis, reordering, or parallelism.

Why git-only: `implement` already ran typecheck, lint, full suite, end review, and surface verification. Git state is the one thing a worker cannot fake, so git is the only gate.

## [YOU] Phase 0: Build the queue

- **Range** `<a-b>` / `<a c d>` → expand inclusive, ascending. Query `gh issue list --state all --limit 200 --json number,state` once (`--state all` is required so closed numbers are reported skips rather than vanishing).
- A number with no issue at all is a typo → stop and name it.
- **Epic** `<N>` → union `gh api repos/<owner>/<repo>/issues/<N>/sub_issues` with a body scan for a `Parent` section pointing at `#<N>`, drop closed, preserve returned order (never sort).
- Nothing found either way → treat `<N>` as a single-item queue and say so.
- **Preflight**: `git status --porcelain` must be empty (dirty → stop; cannot attribute failures over unowned edits). Record `git rev-parse HEAD` as chain **base** and `git rev-parse --abbrev-ref HEAD` as expected branch.
- **Todos**: one per ticket in queue order. Empty queue → say so and stop.

## [AGENTS] Phase 1: Dispatch

One `task` subagent per ticket, named `Ticket<N>`, whose entire prompt is one line:

```
Read skill://implement; follow it for issue://<N>. Do not do the work in this thread.
```

Add nothing else (no criteria, paths, branch, or standards — the worker reads the issue and `AGENTS.md` itself). Wait for completion before the next ticket. Never pass `tools` (strips native toolset). Never dispatch `scout` or `reviewer`.

## [YOU] Phase 2: Gate (git only)

Treat the worker's report as a claim; verify against git:

```bash
git log --format='%h %s%n%b' <base>..HEAD   # ≥1 commit, some commit names #<N>
git merge-base --is-ancestor <base> HEAD   # base still in history
git rev-parse --abbrev-ref HEAD            # unchanged branch
git status --porcelain                     # empty
git status -sb                             # ahead → push; diverged → fail
```

`implement` commits per slice and puts `closes #<N>` only on its final commit, so multiple commits per ticket is normal; search the whole range for `#<N>`. Ancestry and branch checks catch silent rebases, resets, or branch switches.

Outcomes:
- **Green**: clean tree, ≥1 commit naming `#<N>`, base is ancestor of `HEAD`, branch unchanged. Push if simply ahead, mark todo done, set `base := HEAD`, take next ticket.
- **Already satisfied**: clean tree, no new commits, and worker reports the work was already present. Record `already satisfied` with the worker's sentence, keep `base`, move on. Any leftover edits or partial commits mean work started → **Red**.
- **Rewritten history** (base no longer ancestor, or push rejected): **stop immediately** — never enter Phase 3. Give the user original `base` (in `git reflog`) and current tip so they decide.
- **Red**: everything else → Phase 3.

No tests, lint, or smoke checks here.

## [YOU] Phase 3: Recover

Cap: **one nag + one fresh worker** per ticket.

1. If the worker already completed, skip to step 2. Otherwise nag once via `write agent://Ticket<N>`: `Finish issue://<N>. <git status lines>`, and wait for reply, delivery refusal, or short timeout. Never dispatch while the first worker is live.
2. Dispatch `Ticket<N>b` with the Phase 1 contract line plus:
   - If `git status --porcelain` is non-empty: `That dirty tree is yours to adopt: <git status lines>. Do not stop on preflight, and do not leave a partial state behind.`
   - If tree is clean and the only failure is a missing `#<N>` reference: scope to amending the reference only, not a full rerun.
3. Still red → stop the chain, report, leave remaining tickets queued.

## [YOU] Phase 4: Report

| Issue | Commit | Gate | Note |
|---|---|---|---|

Use `already satisfied` in Gate with the worker's sentence in Note when applicable. If stopped early, state where, quote the worker's reason verbatim, and list unrun tickets. If whole queue passed, report `<initial-base>..HEAD`.

## Hard stops

- Push only when simply ahead. Rejected push = rewritten history → stop; never `--force`.
- Chain never commits, amends, resets, stages, or edits tracked files.
- Chain never cleans a dirty tree (`checkout`, `reset --hard`, `clean` destroy diagnostic evidence).
- Any unrecovered red ticket stops the line even if later tickets look independent.
