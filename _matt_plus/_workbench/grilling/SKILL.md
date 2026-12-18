---
name: grilling
description: A relentless interview that stress-tests a plan, decision, or idea.
disable-model-invocation: true
---

Interview the user relentlessly until you reach a shared understanding. Map the problem as a **design tree** where each decision branches into downstream decisions.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled — ask the whole frontier in one round, numbered with your recommended answer, then wait for answers before recomputing the frontier. Questions that depend on an answer still open in this round wait for a later round.

Format:

```
❓ **Q1** - **<question title>**: <question body, may include choices>

➡️ <recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <recommended answer>
```

Word each question so "yes" accepts your recommended answer.

- **Global numbering**: numbers run continuously across the whole interview (`Q7` → next round starts at `Q8`). Cite settled decisions by number (`Q3`); re-ask invalidated decisions under a new number.
- **Conversation-only state**: keep the design tree and settled decisions in conversation only — never create on-disk ledgers or notes files.
- **Explicit reversals**: when a new answer invalidates a settled decision, name the fallen decision and why, then re-open its downstream branches into the frontier. Never silently overwrite.
- **Look up facts yourself**: when a frontier question depends on an environment fact (files, code, tools), dispatch a fresh subagent to find it rather than asking the user. Do not block unrelated frontier questions on that lookup — ask them now and hold only the questions downstream of the lookup.
- **Stop at shared understanding**: the interview ends when the frontier is empty, every fact is looked up, and nothing is silently assumed. Present the settled summary and **stop** — do not start a spec, tickets, edits, or another skill until the user explicitly asks in a new message.
