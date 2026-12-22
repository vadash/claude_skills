---
name: prefactor-review
description: Manually invoked, read-only architecture and technical-debt assessment before the next milestone, remaining epic tickets, or release. Inspect implementation, tests, history, and upcoming consumers to decide whether refactoring now pays off. Produce an evidence-backed verdict, hotspot table, surgical plan, and leave-alone list directly in the conversation; not a generic review checklist or a code-editing task.
disable-model-invocation: true
---

# Prefactor Review

Determine what is worth refactoring **before the next work lands**, and what should stay untouched. Investigate the repository now; do not merely recommend conducting a review later.

The goal is cheaper, safer remaining work, not an idealized architecture. A valid outcome is **no prefactor**. Let the evidence determine the number of hotspots and the size of the recommendation.

## Contract

- Work read-only. Do not edit code, tests, docs, configuration, tickets, or repository state.
- Deliver the report directly in the current conversation/console. Do not save Markdown reports, JSON findings, plans, or other report artifacts. If delegating research, request inline evidence rather than files.
- Inspect source, callers, existing tests, relevant history, and upcoming requirements. Specifications and commit summaries alone are not enough.
- Use read-only searches and measurements. Do not run builds, test suites, benchmarks, or live services for this assessment. Inspect existing checks to recommend focused verification; distinguish that recommendation from checks actually run.
- This is a forward-looking structural assessment, not an exhaustive security audit, a diff approval, or authorization to implement the recommendations.

## 1. Establish the decision boundary

Extract from the request and conversation:

- Completed scope: milestone, epic tickets, subsystem, branch, or revision range.
- Upcoming work: which concrete requirements will consume the existing code.
- Constraints: public API compatibility, platform boundaries, testing policy, release gates, and the project's tolerance for complexity.
- The role of cited commits: examples of successful simplification are not automatically the review baseline.

Read current repository guidance and authoritative requirements. Resolve accessible issue links and remaining-ticket dependencies. Respect documented supersession of older requirements.

Use the current implementation as the assessment subject unless the user specifies otherwise. Do not invent a history baseline: locate a documented milestone boundary, or use an explicitly labeled bounded history sample. Keep uncommitted code separate from historical churn measurements. If upcoming work is unavailable, identify that limitation and make the payback judgment conditional rather than inventing a roadmap. Ask only for information unavailable through the tools that materially changes the assessment.

## 2. Locate and measure candidate hotspots

Map upcoming requirements to existing owners and callers first. Then inspect the relevant implementation and history to find where complexity and repeated changes coincide.

### Use read-only scouts for reconnaissance

After an initial source/search pass establishes scope, use read-only `scout` subagents to explore still-unmapped areas. They provide inexpensive starting points while keeping broad discovery out of the main context. Use them when at least two independent research slices each require substantial exploration; keep a small or already-understood scope inline. Do not delegate the overall verdict or manufacture extra slices just to spawn agents.

- Dispatch independent slices together, typically by subsystem or ownership boundary. Give each scout its scope, relevant upcoming requirements, history window if applicable, and the read-only/no-artifact contract. Do not ask every scout to survey the entire repository.
- Ask for a compact inline handoff: candidate hotspot; `file:line` anchors and short evidence excerpts; relevant callers/tests; upcoming consumer; counterevidence or uncertainty. For metrics, require the measurement method and scope. Request only the strongest leads, not raw file dumps or a finished report.
- While scouts explore, investigate the known central boundary or another non-overlapping question yourself. Avoid duplicate discovery work.
- Treat every scout result as an **unverified lead**, including confident claims, counts, and claims that an area is clean. Scouts can miss callers, misread synchronization, cite stale lines, or confuse a test's name with its actual coverage.
- Before using a scout claim in the report, personally inspect its source anchors and relevant caller/test context. Independently verify metrics that materially support the verdict. Trace claimed failure orderings end to end; agreement between scouts is not verification.
- Drop disproven leads. Label unresolved ones as limitations, not findings or reasons to refactor. The main agent owns the evidence, prioritization, and final recommendation.

If scouts are unavailable, do the same scoped discovery inline and retain the same evidence standard. Scout reconnaissance supplements source inspection; it never substitutes for it.

### Measure the candidates

Useful signals include:

- Production size versus test/generated/vendor code.
- Per-file or per-subsystem change frequency within the stated history window.
- Review-fix churn, repeated regressions, or changes that repeatedly span the same boundaries.
- Mutable state, locks, conditions, cancellation tokens, generations, timers, and persistence callbacks.
- Responsibilities sharing an owner despite different lifetimes or reset rules.
- Duplicated policy decisions, error mapping, state derivation, or resource accounting.

Use inexpensive, scoped measurements; do not build an analysis framework. Report how important numbers were obtained: revision window, production/test exclusions, and the definition of a counted lock, field, or review-fix commit. Label textual searches and commit-message classifications as proxies. Account for renames or state their limitation when relevant. Do not present a recent-history sample as the whole epic.

Metrics nominate candidates; they do not prove debt. A large protocol adapter may be cohesive. A small coordinator may contain the dangerous ownership split. Read a representative apparently healthy area before declaring the debt localized; do not certify untouched subsystems as clean.

## 3. Trace the actual structural risk

For each serious candidate, follow a representative operation through its callers, state changes, resource ownership, and tests. Concentrate on boundaries the upcoming work will extend.

For concurrent or asynchronous code, trace:

- Who starts work, publishes it as in-flight, cancels it, and acknowledges teardown.
- Who owns resources during success, failure, cancellation, and replacement.
- Lock ordering and callbacks across unlocked or cross-language boundaries.
- How stale completions are rejected and how restart becomes safe.
- Where state resets, activity accounting, persistence, and diagnostics become authoritative.

For other code, trace the equivalent dependency problem: duplicated business decisions, change amplification, transactional ownership, or unstable contracts.

Read the tests protecting the behavior. Name what they actually observe; test LOC, test names, and prior green status do not establish coverage of an adverse ordering.

Classify each finding explicitly:

- **Confirmed defect:** source evidence shows a concrete failure path and observable consequence. State whether it was reproduced; static evidence is not a test result.
- **Structural risk:** ownership or coupling makes a named upcoming change fragile, but no current failure is established.
- **Maintainability cost:** a demonstrated repeated change burden, not merely an aesthetic preference.

Give `file:line` anchors and a concrete sequence or example. Do not claim that lock counts prove races, that all churn is avoidable, or that a refactor guarantees fewer review rounds.

## 4. Decide whether changing it now pays off

For each candidate, compare:

1. Which upcoming tickets or requirements would benefit, and how soon?
2. What duplicated reasoning, ownership ambiguity, or change amplification would disappear?
3. What is the smallest change that achieves that benefit?
4. What contracts, concurrency orderings, or compatibility guarantees could it disturb?
5. Can existing focused checks protect the change, and what important gap remains?
6. Would the upcoming feature naturally replace this code, making prefactoring it double work?

Assign an action: **prefactor now**, **fix defect now**, **extract within the consuming ticket**, **defer**, or **leave alone**.

Prefer deletion, consolidation, and clear ownership over new frameworks. Moving methods or grouping fields only counts as an improvement if it clarifies an invariant, owner, reset boundary, or dependency; fewer lines in one file is not sufficient.

Keep behavior-preserving extraction separate from bug fixes and new behavior. Clock fixes, accounting hooks, hard-stop admission, and diagnostic changes may alter behavior even when bundled with a structural cleanup. Do not prescribe speculative hooks when an existing authoritative transition already provides the seam.

Avoid defaulting to actors/event loops, new abstraction layers, public API redesign, or per-package mock infrastructure. Recommend a broader redesign only when concrete evidence shows that a smaller repair cannot support the required work. Never force exactly two hotspots or a predetermined target file size.

## 5. Report in the conversation

Lead with a decision, not a description of the review process. Use the following structure, omitting empty sections rather than padding the report.

### Verdict

One or two sentences: continue as-is, surgical prefactor, or broader change; identify the relevant timing and boundary. State material confidence limits here.

### Evidence: debt versus upcoming work

Briefly state the inspected scope and history/measurement basis, then give one comparison table:

| Area | Measured size / churn | Ownership or state evidence | Upcoming consumers | Action |
|---|---|---|---|---|

Use verified numbers where useful and concrete descriptions elsewhere. Mark unavailable measurements rather than inventing precision. Keep detailed counts in this table instead of repeating them throughout the report.

### Why the selected hotspots matter

For each hotspot, give its classification, source anchors, the concrete problem, and how the next work would encounter it. Distinguish current bugs from prospective difficulty. Include relevant counterevidence, such as a cohesive boundary or a strong existing behavior test.

If the user cites earlier successful cleanups, explain what made those changes valuable and whether that mechanism transfers here. Do not treat a large deletion count as proof that another rewrite will help.

### Surgical plan

Order the smallest justified passes. For each, specify:

- Exact responsibility or decision to consolidate and its owner.
- Files/symbols and directly affected callers.
- Invariants and public contracts to preserve.
- Whether it is a pure extraction or a separate behavior fix.
- The existing focused verification command or test scope, and any genuine coverage gap.
- An observable stopping condition and connection to the next consuming requirement.

Bound the plan by scope and exit criteria. Use a calendar time box only if the user provides one or explicitly label it an estimate; do not invent precise savings or guaranteed review-pass reductions. Do not turn the assessment into a second epic.

### Leave alone / defer

Name the areas not worth changing now and why: isolated and cohesive, no imminent consumer, protected high-risk machinery, or about to be replaced by planned work. Distinguish **not worth changing** from **not inspected**.

### Bottom line and limits

State what should happen before the next ticket and what can wait. Name any material inaccessible evidence or unverified assumptions. Say that this was a read-only assessment and tests were not run; do not imply runtime correctness or release readiness.

## Calibration

- Weak: "This class is huge; split it into managers."
- Strong: "Both stop and profile replacement release the same resource through different paths. The next accounting feature would need to observe both. Consolidate teardown ownership first, preserving the public API and the existing restart behavior checks."
- Valid no-change conclusion: "This adapter is large but owns one protocol lifecycle; the remaining tickets do not extend it. Extracting it now would add regression risk without a named consumer."

These examples illustrate reasoning, not findings to reuse. Ground every repository-specific claim in the inspected code.
