---
name: research
description: Investigate a question against primary sources and capture the findings as a Markdown file in the repo.
disable-model-invocation: true
---

Spin up a **fresh background subagent** to do the research so you keep working while it reads.

Its job:

1. Investigate against **primary sources** (official docs, source code, specs, first-party APIs), never secondary write-ups. Trace every claim to its owning source.
2. Write findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps research notes (or a sensible location if none exists) and report the path to the user.
