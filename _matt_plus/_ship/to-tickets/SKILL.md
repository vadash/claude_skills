---
name: to-tickets
description: Break a plan, spec, or the current conversation into tracer-bullet tickets, each declaring its blocking edges, and publish them to the configured tracker.
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The issue tracker and triage label vocabulary should be configured (`docs/agents/issue-tracker.md`). If not, tell the user to run `/skill:setup-matt-pocock-skills`.

## Process

### 1. Gather context

Work from the conversation context. If the user passed a reference (spec path, issue number, URL), fetch and read its full body and comments.

### 2. Explore and prefactor (optional)

Explore the codebase if you haven't already. Use `GLOSSARY.md` vocabulary and respect ADRs in the area. Look for **prefactoring** opportunities ("make the change easy, then make the easy change") and put prefactoring first as its own ticket.

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets:

<vertical-slice-rules>
- Each slice cuts a narrow but **complete** path through every layer (schema, API, UI, tests): vertical, never a horizontal layer slice.
- Demoable or verifiable on its own.
- Sized to fit in a single fresh context window.
- Prefactoring comes first.
- Self-contained with a clear end goal — the implementing agent will not have this conversation. Reference the root epic/spec if one exists instead of duplicating it.
</vertical-slice-rules>

Declare each ticket's **blocking edges** (tickets that must finish before it can start).

**Wide refactors are the exception to vertical slicing.** When one mechanical change (rename a column, retype a shared symbol) fans across the codebase so no single vertical slice lands green, sequence it as **expand–contract**:
1. **Expand**: add the new form beside the old so nothing breaks.
2. **Migrate**: move callers in batches sized by blast radius (per package/directory), each ticket blocked by expand, staying green batch to batch.
3. **Contract**: delete the old form once no callers remain, blocked by every migrate batch.

If even batches cannot stay green alone, land them on a shared integration branch all blocking a final integrate-and-verify ticket.

### 4. Review and quiz the user

Before presenting, run `skill://grilling/spec-review.md` over the breakdown and fix what it finds.

Present the numbered list with **Title**, **Blocked by**, and **What it delivers** (end-to-end behaviour), and ask:
- Does the granularity feel right (too coarse / too fine)?
- Do the blocking edges reflect genuine dependencies?
- Should any tickets be merged or split?

Iterate until the user approves.

### 5. Publish

Publish approved tickets in dependency order (blockers first) per `docs/agents/issue-tracker.md`:

- **Local files**: one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md` (numbered from `01`, never one combined file), blocking edges as text.
- **Real tracker (GitHub, GitLab, Linear, …)**: one issue per ticket so edges reference real IDs. Use native blocking links where available; otherwise populate `Blocked by`. If the source was an existing issue, link each ticket as its sub-issue. Apply `ready-for-agent` unless told otherwise.

Work the **frontier**: any ticket whose blockers are all done. Do **not** close or modify any parent issue.

Avoid specific file paths or code snippets (they go stale fast). Exception: inline a trimmed, decision-rich prototype snippet (state machine, reducer, schema, type shape) and note it came from a prototype.

<local-ticket-template>
# <NN>: <Ticket title>

**Blocked by**: <numbers/titles, or "None (can start immediately)">

## What to build

Concise description of this vertical slice — end-to-end behaviour, not layer-by-layer steps.

## Acceptance criteria

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2
</local-ticket-template>

<issue-template>
## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

Concise description of this vertical slice — end-to-end behaviour, not layer-by-layer steps.

## Acceptance criteria

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

## Blocked by

- Reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.
</issue-template>
