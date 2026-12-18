---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones for testability and AI-navigability.

Built on shared vocabulary and domain context:
- Read `skill://codebase-design` for architecture terms (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**) and principles (deletion test, interface = test surface, one adapter = hypothetical seam). Use these terms strictly — avoid "component," "service," "API," or "boundary."
- Read `GLOSSARY.md` for domain names and `docs/adr/` for settled decisions not to re-litigate.

## Process

### 1. Scope and scan

**YAGNI**: focus where future changes will pay back.
- If the user named a module, subsystem, or pain point, scope to that.
- Otherwise inspect recent commit history (`git log --oneline`) for hot spots; widen the net only if changes are scattered.

Read `GLOSSARY.md` and ADRs covering the target area, then spawn a **fresh subagent** to explore those areas organically for friction:
- Concepts split across many tiny files/modules
- **Shallow** modules whose interface is nearly as complex as their implementation
- Pure functions extracted solely for testing while real bugs hide in callers (no **locality**)
- Tightly coupled modules leaking across seams
- Untested areas or code hard to test through its current interface

Apply the **deletion test** to each candidate: keep only candidates whose deletion/collapse concentrates complexity rather than merely moving it.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory (`$TMPDIR`, `/tmp`, or resolved `%TEMP%` on Windows) as `<tmpdir>/architecture-review-<timestamp>.html` — nothing in the repo.

**Do not try to open the file** (never shell out to `start`, `explorer`, `xdg-open`, or `open`). Print the resolved native absolute path in backticks plus its `file://` URL so the user can open it directly.

Read `skill://improve-codebase-architecture/HTML-REPORT.md` for the scaffold, Tailwind/Mermaid CDN setup, diagram patterns, and styling. Each candidate card includes:
- **Files** involved
- **Problem** (current friction)
- **Solution** (plain English)
- **Benefits** (locality, leverage, testability)
- **Before / After diagram** (side-by-side custom visual)
- **Recommendation strength** badge (`Strong`, `Worth exploring`, `Speculative`)

End with a **Top recommendation** section. Use `GLOSSARY.md` vocabulary for the domain and `skill://codebase-design` vocabulary for architecture. Surface an ADR conflict as a warning callout only when the friction genuinely justifies reopening it.

Do **not** propose interfaces yet. Ask: *"Which of these would you like to explore?"*

### 3. Grill the pick

Once the user picks a candidate, read `skill://grilling` and `skill://domain-modeling` and grill the design tree: constraints, dependencies, module shape, seam, and surviving tests.

Handle side effects inline as decisions land:
- **New or sharpened domain term?** Update `GLOSSARY.md` only if it passes `skill://domain-modeling/GLOSSARY-FORMAT.md`; most modules need no new term.
- **User rejects a candidate for a load-bearing reason?** Offer an ADR (*"Want me to record this as an ADR so future reviews don't re-suggest it?"*) — only if future explorers would otherwise re-propose it.
- **Explore alternative interfaces?** Read `skill://codebase-design/DESIGN-IT-TWICE.md` and run the parallel subagent pattern.
