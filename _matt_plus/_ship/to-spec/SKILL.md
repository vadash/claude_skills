---
name: to-spec
description: Turn the current conversation into a spec and publish it to the project issue tracker — no interview, just synthesis of what you already discussed.
disable-model-invocation: true
---

Synthesize the current conversation and codebase understanding into a spec and publish it to the project issue tracker. Do **not** interview the user; synthesize what you already know. If there is no discussion to synthesize, say so and stop.

The issue tracker and triage label vocabulary should be configured (`docs/agents/issue-tracker.md`). If not, tell the user to run `/skill:setup-matt-pocock-skills`.

## Process

1. **Explore**: understand the touched codebase areas if you haven't already. Use `GLOSSARY.md` vocabulary and respect ADRs in the area. The spec owns feature behaviour — do not copy it into an ADR (ADRs are gated by `skill://domain-modeling`).
2. **Sketch seams**: propose the seams where the feature will be tested. Prefer existing seams and the highest seam possible; fewer seams is better (ideal: one). Confirm the seam list with the user before writing.
3. **Write and publish**: write the spec with the template below, publish it per `docs/agents/issue-tracker.md`, and apply the `ready-for-agent` label (no extra triage needed).

<spec-template>

## Problem Statement

The problem the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

An extensive numbered list covering all aspects of the feature:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

## Implementation Decisions

Decisions made, such as:
- Modules built or modified, and their interface changes
- Technical clarifications and architectural decisions
- Schema changes, API contracts, specific interactions

Do **not** include specific file paths or code snippets (they rot fast). Exception: if a prototype produced a snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape), inline the decision-rich excerpt and note it came from a prototype.

## Testing Decisions

- What makes a good test here (external behaviour only, not implementation details)
- Which modules/seams will be tested
- Prior art in the codebase (similar test patterns)

## Out of Scope

What is explicitly excluded from this spec.

## Further Notes

Any remaining context.

</spec-template>
