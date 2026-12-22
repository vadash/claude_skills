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

Read current repository guidance and authoritative requirements. Resolve accessible issue links and remaining-ticket dependencies, respecting documented supersession of older requirements.

Use the current implementation as the assessment subject unless specified otherwise. Locate a documented milestone boundary or use an explicitly labeled bounded history sample, keeping uncommitted changes separate from historical churn. If upcoming work is unavailable, note that limitation and make the payback judgment conditional rather than inventing a roadmap. Ask only for information unavailable through tools that materially changes the assessment.

## 2. Locate and measure candidate hotspots

Map upcoming requirements to existing owners and callers first. Then inspect the relevant implementation and history to find where complexity and repeated changes coincide.

### Use read-only scouts for reconnaissance

After an initial pass establishes scope, use read-only `scout` subagents when at least two independent research slices each need substantial exploration; keep small or already-understood scopes inline and never delegate the verdict.

- **Dispatch in parallel by subsystem or ownership boundary:** give each scout its narrow scope, relevant upcoming requirements, history window if applicable, and the read-only/no-artifact contract while you inspect the central boundary yourself.
- **Request a compact inline handoff:** candidate hotspot, `file:line` anchors with short excerpts, relevant callers/tests, upcoming consumer, measurement method/scope, and counterevidence or uncertainty — no raw file dumps or finished reports.
- **Verify every lead before citing it:** treat scout output (including counts, synchronization claims, and "clean" verdicts) as unverified until you inspect the source anchors, callers/tests, and failure orderings yourself. Drop disproven leads and label unresolved ones as limitations.

If scouts are unavailable, run the same scoped discovery inline under the same evidence standard.

### Measure the candidates

Useful signals include:

- Production size versus test/generated/vendor code.
- Per-file or per-subsystem change frequency within the stated history window.
- Review-fix churn, repeated regressions, or changes that repeatedly span the same boundaries.
- Mutable state, locks, conditions, cancellation tokens, generations, timers, and persistence callbacks.
- Responsibilities sharing an owner despite different lifetimes or reset rules.
- Duplicated policy decisions, error mapping, state derivation, or resource accounting.
- Drifted repository docs, missing or contradictory coding standards, or noisy/ambiguous verification paths that actively tax remaining work.

Use inexpensive, scoped measurements; report how material numbers were obtained (revision window, production/test exclusions, and proxy definitions for counted locks, fields, or review-fix commits, noting rename limits where relevant).

Metrics nominate candidates; they do not prove debt. A large protocol adapter may be cohesive, while a small coordinator may hide a dangerous ownership split. Inspect at least one apparently healthy area before calling debt localized, and never certify uninspected subsystems as clean.

## 3. Trace the actual structural risk

For each serious candidate, follow a representative operation through its callers, state changes, resource ownership, and tests. Concentrate on boundaries the upcoming work will extend.

For concurrent or asynchronous code, trace:

- Who starts work, publishes it as in-flight, cancels it, and acknowledges teardown.
- Who owns resources during success, failure, cancellation, and replacement.
- Lock ordering and callbacks across unlocked or cross-language boundaries.
- How stale completions are rejected and how restart becomes safe.
- How stale completions from a detached or replaced instance are prevented from mutating a newer instance's state.
- Where state resets, activity accounting, persistence, and diagnostics become authoritative.

For other code, trace the equivalent dependency problem: duplicated business decisions, change amplification, transactional ownership, or unstable contracts.

Read the tests protecting the behavior:

- **Coverage:** name what they actually observe; test LOC, test names, and prior green runs do not prove an adverse ordering is covered.
- **Coupling to internals:** check whether tests access private fields, unexported helpers, reflection, or internal mocks versus only the public seam. High internal coupling directly changes refactor ROI and dictates whether an extraction can preserve tests untouched or requires explicit test updates.

Classify each finding explicitly:

- **Confirmed defect:** source evidence shows a concrete failure path and observable consequence. State whether it was reproduced; static evidence is not a test result.
- **Structural risk:** ownership or coupling makes a named upcoming change fragile, but no current failure is established.
- **Maintainability cost:** a demonstrated repeated change burden, not merely an aesthetic preference.

Give `file:line` anchors and a concrete sequence or example. Lock counts do not prove races, and structural cleanup never guarantees zero future regressions.

## 4. Decide whether changing it now pays off

For each candidate, compare:

1. Which upcoming tickets or requirements would benefit, and how soon?
2. What duplicated reasoning, ownership ambiguity, or change amplification would disappear?
3. What is the smallest change that achieves that benefit?
4. What contracts, concurrency orderings, or compatibility guarantees could it disturb?
5. Can existing focused checks protect the change, and what important gap remains?
6. Would the upcoming feature naturally replace this code, making prefactoring it double work?

Assign an action: **prefactor now**, **fix defect now**, **extract within the consuming ticket**, **defer**, or **leave alone**.

Guiding principles:

- **Clarify ownership, don't just move lines:** prefer deletion, consolidation, and clear ownership over new frameworks. Moving methods or grouping fields only pays off when it clarifies an invariant, owner, reset boundary, or dependency.
- **Consolidate existing seams; never pre-wire unused hooks:** a prefactor ensures an upcoming ticket has *one* clean, authoritative owner or transition to plug into — it never prescribes unused callbacks, stub parameters, or dead extension points before a real consumer exists. Let the consuming ticket add its own hook when it lands.
- **Separate extraction from behavior change:** keep pure behavior-preserving moves distinct from bug fixes or new behavior (clock fixes, accounting, admission policies, diagnostics).
- **Treat docs/standards cleanup strictly by ROI:** recommend fixing drifted docs, coding standards, or verification routing only when concrete drift or repeated friction is observed — never speculative documentation.
- **Stay boring:** avoid defaulting to actors/event loops, new abstraction layers, public API redesign, or per-package mock infrastructure unless evidence shows a smaller repair cannot support the upcoming work.

## 5. Report in the conversation

Lead with a decision, not a description of the review process. Omit empty sections rather than padding.

### Verdict

One or two sentences: continue as-is, surgical prefactor, or broader change; identify the timing, boundary, and any material confidence limits.

### Evidence: debt versus upcoming work

State the inspected scope and measurement basis briefly, then give one comparison table:

| Area | Measured size / churn | Ownership or state evidence | Upcoming consumers | Action |
|---|---|---|---|---|

Use verified figures where useful and mark unavailable measurements explicitly; keep detailed counts here rather than repeating them in prose.

### Why the selected hotspots matter

For each hotspot, state its classification, source anchors, the concrete problem, and how the next work encounters it, plus any counterevidence (cohesive boundary, strong existing behavior test). If the user cited earlier successful cleanups, explain what made them work and whether that mechanism transfers here.

### Surgical plan

Order the smallest justified passes. For each pass, specify:

- **Responsibility & owner:** exact decision or boundary to consolidate.
- **Files / callers:** touched files/symbols and directly affected callers or coupled tests.
- **Invariants & contracts:** lock orderings, public APIs, or behaviors that must hold.
- **Change class:** pure extraction vs. separate defect fix vs. docs/standards alignment.
- **Order & dependency:** why this pass runs here (independent vs. prerequisite for a later pass).
- **Verification & review gate:** existing focused command/test scope, any coverage gap, and whether concurrency/lifecycle/public-contract changes warrant a post-pass code review.
- **Exit criterion:** observable stopping condition tied to the next consuming requirement.

Bound the plan by scope and exit criteria (use a calendar time box only if the user supplies one or explicitly mark it an estimate).

### Leave alone / defer

Name the areas not worth changing now and why (cohesive, no imminent consumer, protected high-risk machinery, or about to be replaced). Distinguish **not worth changing** from **not inspected**.

### Bottom line and limits

State what should happen before the next ticket and what can wait. Name any inaccessible evidence or unverified assumptions, and note that this was a read-only assessment with no tests run.

## Calibration

- Weak: "This class is huge; split it into managers."
- Strong: "Both stop and profile replacement release the same resource through different paths. The next accounting feature would need to observe both. Consolidate teardown ownership first, preserving the public API and the existing restart behavior checks."
- Valid no-change conclusion: "This adapter is large but owns one protocol lifecycle; the remaining tickets do not extend it. Extracting it now would add regression risk without a named consumer."

These examples illustrate reasoning, not findings to reuse. Ground every repository-specific claim in the inspected code.
