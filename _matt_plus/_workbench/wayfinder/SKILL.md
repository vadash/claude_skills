---
name: wayfinder
description: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.
disable-model-invocation: true
---

A loose idea is too big for one session and wrapped in fog: the route to the **destination** isn't visible yet. Wayfinder charts the route as a **shared map** on the issue tracker, then resolves its **decision tickets** one at a time until the way is clear.

The destination varies per effort (a spec to iterate on, a locked decision, an in-place migration) and is domain-agnostic. Naming it first fixes the scope.

## Core rules

- **Plan, don't do.** Tickets resolve decisions, not implementation deliverables (unless `## Notes` explicitly overrides this). The urge to start building signals the edge of the map.
- **Refer by name.** In everything the human reads (narration, `## Decisions so far`), refer to maps and tickets by **title** wrapping their link — never bare `#42` or slugs.
- **Map is an index, not a store.** Each decision lives once on its ticket; the map holds only a one-line gist + link.
- **Tracker operations** live in `docs/agents/issue-tracker.md` (**Wayfinding operations**; if missing, mention `/skill:setup-matt-pocock-skills`). **No tracker configured? Don't block** — default to `skill://setup-matt-pocock-skills/issue-tracker-local.md` (`.scratch/<effort>/map.md` + one child file per ticket), note the fallback once in `## Notes`, and continue.

## The Map

One issue labelled `wayfinder:map` with child issues as tickets. Open tickets are **not** listed in the map body — query them from the tracker.

```markdown
## Destination

<1–2 lines: what reaching the end of this map looks like. Every session orients here first.>

## Notes

<domain; skills every session should consult; standing preferences>

## Decisions so far

<!-- index: one line per closed ticket; zoom the link for detail -->

- [<closed ticket title>](link): <one-line gist of the answer>

## Not yet specified

<!-- in-scope fog you cannot ticket sharply yet; graduates as the frontier advances -->

## Out of scope

<!-- ruled beyond the destination; closed, never graduates -->
```

### Tickets

Each ticket is a child issue sized to one 100K-token session:

```markdown
## Question

<the decision or investigation this ticket resolves>
```

- **Labels**: exactly one `wayfinder:<type>` (`research`, `prototype`, `grilling`, `task`) — never triage labels like `ready-for-agent`.
- **Claim**: assign the ticket to yourself **before any work** so concurrent sessions skip it.
- **Blocking**: use native tracker dependencies (falls back to a body line only if unsupported). **Unblocked** = all blockers closed; **frontier** = open, unblocked, unclaimed children.
- **Resolution**: answers go in a resolution comment on close (never in the ticket body). Link assets rather than pasting them.

## Ticket types

Each ticket is **HITL** (worked live with the human — the agent never answers for the human) or **AFK** (agent-driven):

- **Research** (AFK): read docs, APIs, or external sources via a fresh subagent reading `skill://research`. **Always blocks a grilling ticket** where findings are discussed.
- **Prototype** (HITL): read `skill://prototype`, build a cheap concrete artifact to react to, link it as an asset.
- **Grilling** (HITL): default type; read `skill://grilling` and `skill://domain-modeling`.
- **Task** (HITL or AFK): manual prerequisite blocking a decision (signup, provisioning, data sample). AFK where the agent can do it; otherwise hand the human a precise checklist. Resolution records what was done and resulting facts.

## Fog of war & out of scope

- **Ticket vs fog**: test whether the question can be stated *sharply* now (not whether it's unblocked). Sharp → create a ticket (even if blocked). Still fuzzy → sketch in **Not yet specified** (don't pre-slice fog; exclude decided items, live tickets, and out-of-scope items).
- **Out of scope**: anything beyond the destination. If an existing ticket turns out out of scope, **close it** and add one line (gist + why + link) to **Out of scope** — not **Decisions so far**.

## Invocation

Two modes. **Never resolve more than one ticket per session**, except `research` tickets resolved by subagents.

### Chart the map (given a loose idea)

1. **Name the destination**: read `skill://grilling` and `skill://domain-modeling` to pin down the destination in 1–2 lines.
2. **Map the frontier**: grill **breadth-first** across the whole space to surface open decisions and takeable first steps. If no fog surfaces (small enough for one session), stop and ask how the user wants to proceed instead of forcing a map.
3. **Create the map** (`wayfinder:map`): fill Destination, Notes, and Not yet specified; leave Decisions so far empty.
4. **Create sharp tickets** as child issues, then wire blocking edges and real cross-reference IDs in a **second pass** (never use placeholder `#<n>`). Leave unspecifiable fog in **Not yet specified**.
5. **Dispatch research subagents**: for each `research` ticket created, spawn a fresh subagent reading `skill://research` in parallel, pushing findings to a throwaway `research/<name>` branch (no PR) with a context pointer on the ticket.
6. **Stop**: charting is one session's work and hand-resolves nothing.

### Work through the map (given a map URL/number, optional ticket)

1. **Load the map** (low-res index only, not every ticket body).
2. **Choose and claim**: use the named ticket, or take the first frontier ticket in order. If the frontier is empty, ask the user how to turn **Not yet specified** into tickets — the map isn't done until it's empty. **Claim it** (assign to yourself) before doing work.
3. **Resolve by type**: check the `wayfinder:<type>` label (not the body). Fetch related/closed tickets on demand and read skills named in `## Notes` (default: `skill://grilling` + `skill://domain-modeling`).
4. **Record resolution**: post the answer as a resolution comment, **close** the ticket, and add a context pointer under `## Decisions so far` on the map.
5. **Update the map**: add newly surfaced tickets (create-then-wire), graduate cleared fog out of **Not yet specified**, close and list out-of-scope tickets under **Out of scope**, and update/delete tickets invalidated by the decision.

Expect other sessions to edit the tracker concurrently when parallel frontier tickets run.
