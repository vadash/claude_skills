---
name: retro
description: Retrospective on a coding session, aimed at improving the agent's environment rather than the code.
disable-model-invocation: true
---

Conduct a **retrospective** suggesting improvements to the coding agent's **environment** for future runs. Present candidates only — do not edit files until the user confirms.

## Steps

1. Read `skill://writing-for-agents` for the style guide to steering files — every candidate you propose should follow its levers.
2. Read the primary sources for the specified session (default: current session; check session logs on this machine if needed). Ground every candidate in the actual transcript (tool calls, failures, stalls), never memory.
3. Evaluate every category below against the session using its *Use when* trigger:
   - **Navigation**: hard to find files or hidden dependencies? Add a **navigation pointer**. *Use when* the session spent significant time searching.
   - **Automated checks**: lint, typecheck, tests, or filesystem linters that would have caught an error? Check existing scripts/CI first (an unwired or broken check, or a repo with no guardrail at all, is itself a finding). *Use when* a deterministic check could have caught a mistake or no guardrail exists.
   - **Coding standards**: classify violations first — **mechanical** rules (syntax, banned APIs, imports, file locations) get a deterministic linter/hook/CI check, full stop. Reserve `CODING_STANDARDS.md` for genuine **judgement calls** (cross-file consistency, surrounding style). *Use when* the reviewer agent missed a mistake.
   - **Global `AGENTS.md`**: steering instructions that belong in coding standards or automated checks instead? *Use when* repo or global `AGENTS.md` is bloated.
   - **Tool economy**: expensive tool calls or token-heavy CLI/MCP workflows that could be streamlined? *Use when* the agent made costly tool calls.
   - **No-ops**: steering lines that do not change agent behaviour? *Use when* steering files are large or unwieldy.
   - **Information access**: missing visibility (e.g. teed dev-server logs, read-only third-party access)? *Use when* crucial runtime info was unavailable.
4. Present candidates in severity order, naming each candidate's category, *Use when* trigger, cited session moment, and concise proposed change.

## Reference

### Implementation vs Review

Implementation agents have the highest **context pressure** (exploration, coding, debugging). Review agents have the lowest (they receive a diff). Therefore **coding standards belong to review, not implementation**.

### Files

- `CLAUDE.md` / `AGENTS.md`: always in context — use sparingly, mostly **navigation pointers**.
- `CODING_STANDARDS.md`: read during review, not implementation; add navigation pointers if it exceeds ~1,000 lines.
- Docs: reference files reached via pointers; check existing docs before creating new ones.
- Skills: use for always-discoverable reference or user-invoked workflows (`skill://writing-for-agents`).
