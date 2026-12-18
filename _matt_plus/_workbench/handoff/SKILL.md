---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to the OS temporary directory (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) — never inside the workspace — and report the full path to the user.

- Start with the date and time written, and warn the next agent that claims were true then but may have drifted: verify live state (branches, PRs, issues) before acting.
- Include a **Suggested skills** section listing each skill the next agent should read as `read skill://<name>`.
- Reference existing artifacts (specs, plans, ADRs, issues, commits, diffs) by path or URL instead of duplicating them.
- Include only what a fresh agent needs to continue with zero context loss.
- If the user passed arguments, tailor the document to that next-session goal.
