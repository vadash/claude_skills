### Purpose

Resolve one stable target, run two independent assessments (design review + technical/browser inspection on web; design review alone on native), synthesize a design critique, optionally archive a markdown snapshot, and ask the user what to improve next. The chat response is the primary deliverable.

### Hard Invariants

- On web targets, both Assessment A (design review) and Assessment B (technical and browser evidence) are required. Native platforms (`ios` / `android` / `adaptive`) run Assessment A alone.
- Whenever a subagent tool is available, run Assessment A and Assessment B as two isolated subagents that never see each other's output so mechanical findings never anchor design judgment. Running inline when no subagent tool is available is permitted; declare the method on the first line (`⚠️ DEGRADED: single-context (<reason>)`), finish Assessment A completely before starting Assessment B, and never silently degrade.
- Viewable targets require browser inspection when browser tools are available. Any local dev server started solely for critique must be stopped before finishing unless the user asks to keep it running.
- Deliver the complete structured report in chat first, and place the closing questions last.

### Setup

1. **Resolve the target** to a concrete file path or URL, preferring a source path over a dev-server URL when both refer to the same surface.
2. **Read `.impeccable/critique/ignore.md`** if present and silently drop matching findings. It is the only prior-run input the review and its scores consume.

### Assessment Orchestration

- **Native platforms** (`ios` / `android` / `adaptive`): Assessment B does not apply. Run Assessment A directly with [critique-rubric.md](critique-rubric.md) plus [ios.md](ios.md) / [android.md](android.md); this is the complete native method and carries no degraded banner.
- **Web platforms with subagents:** Spawn Assessment A and Assessment B in parallel with isolated context (withhold findings until synthesis). Pass the path to [critique-rubric.md](critique-rubric.md) to Assessment A so the parent does not need to load it into its own context.
- **Web platforms without subagents (or read-only/delegated runs):** Read [critique-rubric.md](critique-rubric.md), complete Assessment A fully first, then run Assessment B, synthesize, and open the report with `⚠️ DEGRADED: single-context (<reason>)`.

When browser automation is available, each assessment inspects a fresh tab rather than reusing an existing one.

### Assessment A: Design Review

Read relevant source files and visually inspect the rendered page at desktop and mobile widths when browser automation is available; think like a design director. When the app cannot run and committed visual-regression goldens or screenshot fixtures exist, inspect them and verify their freshness against current tokens, CSS, components, and assets.

Evaluate:
- **Design specificity:** Is the composition, interaction, and visual language grounded in this product, or could an unrelated product use it unchanged? Judge this before seeing technical scan output.
- **Holistic design:** Hierarchy, information architecture, emotional fit, discoverability, composition, typography, color, accessibility, states, copy, and edge cases.
- **Cognitive load:** Consult the Cognitive Load Assessment in [critique-rubric.md](critique-rubric.md) and report checklist failures and decision points with more than four visible options.
- **Emotional journey:** Peak-end rule, emotional valleys, and reassurance at high-stakes moments.
- **Nielsen heuristics:** Consult the Heuristics Scoring Guide in [critique-rubric.md](critique-rubric.md) and score all ten heuristics from 0 to 4, marking any heuristic the mode-applicability rule allows as `n/a` rather than forcing a score.
- **Persona red flags:** Select personas using the table in [critique-rubric.md](critique-rubric.md), plus 1 to 2 project-specific personas from `PRODUCT.md`'s `## Users` when present, and walk each through the primary action.

Report every defect as its own finding (`F1`, `F2`, and so on) with P0-P3 severity, heuristic, location, what is wrong, and the fix, without capping or bundling so the next run can verify each one. For every heuristic below 4, name the findings whose fixes earn its next point (`F3, F7 -> 3`), P0 and P1 first. Return the design-specificity verdict, heuristic scores with next points, cognitive load, emotional journey, 2 to 3 strengths, every finding, persona red flags, and provocative questions.

### Assessment B: Technical and Browser Evidence

On web targets, Assessment B stays isolated from Assessment A until both finish.

1. **Source & style scan:** Inspect target markup, components, and stylesheets against [craft-floor.md](craft-floor.md) and `DESIGN.md` (if present): hard-coded colors or system drift, contrast risks (gray on color, low-contrast placeholders), gradient text, eyebrows/kickers, side-stripe borders, glyph-as-icon, overflow/fixed widths, missing interactive states, missing ARIA/labels, and layout-property animations.
2. **Rendered browser inspection (when viewable and browser tools exist):** Open the page at desktop (e.g. 1440px) and mobile (390px) viewports. Check computed contrast, text overflow and horizontal scroll, broken images/fonts, console errors, failed network requests, keyboard focus order and visibility, and interactive states (hover, open/close, empty, error). For multi-view targets, inspect 3 to 5 representative views.

Always report exactly what was scanned (files, URLs, viewports) and note any checks that could not run. Return technical findings with file/selector evidence, browser console/DOM findings, false positives, and skipped steps with reasons.

### Generate Combined Critique Report

Synthesize both assessments into one cohesive design-director critique rather than concatenating them, calling out agreement, issues only the technical scan caught, and false positives. Present the full structured report in chat.

#### Report header provenance

Declare the method on the first line:
- Dual-agent: `Method: dual-agent (A: <agent-id> · B: <agent-id>)`
- Degraded: `⚠️ DEGRADED: single-context (<reason>)`
- Native: `Method: design review only (native platform)`

#### Design Health Score
> *Use Assessment A's scores and the rating bands under [Scoring the report](#scoring-the-report).*

| # | Heuristic | Score | Key Issue |
|---|-----------|-------|-----------|
| 1 | Visibility of System Status | ? | [specific finding and next point, or "n/a" if solid] |
| 2 | Match System / Real World | ? | |
| 3 | User Control and Freedom | ? | |
| 4 | Consistency and Standards | ? | |
| 5 | Error Prevention | ? | |
| 6 | Recognition Rather Than Recall | ? | |
| 7 | Flexibility and Efficiency | ? | |
| 8 | Aesthetic and Minimalist Design | ? | |
| 9 | Error Recovery | ? | |
| 10 | Help and Documentation | ? | |
| **Total** | | **??/[applicable max]** | **[Rating band]** |

The applicable maximum is 4 times the number of scored heuristics (never print `/40` over a partial set). Score honestly: a 4 means genuinely excellent, and most real interfaces land between 20 and 32 out of 40. On Persuade and Experience surfaces, heuristics 7, 10, or any genuinely inapplicable heuristic may be marked `n/a` with a one-line reason, renormalizing the total and rating band (for example **24/32**).

#### Design Specificity Verdict

**Start here.** State whether the work feels authored for this product or category-interchangeable.
- **Design assessment:** Unanchored evaluation of coherence, structural sameness, category-interchangeable choices, and missed product character.
- **Technical & browser evidence:** Summarize verified source/DOM/console findings, file locations, newly caught issues, and false positives. On native platforms, write `not applicable (native platform)`.

#### Overall Impression
A brief gut reaction covering what works, what fails, and the single biggest opportunity.

#### What's Working
Highlight 2 to 3 specific strengths and why they work.

#### Priority Issues
List the 3 to 5 highest-impact problems ordered by importance, tagged with **P0-P3 severity**:
- **[F? · P?] What:** Name the problem clearly.
- **Why it matters:** How it hurts users or product goals.
- **Fix:** Concrete fix.
- **Suggested command:** From `/impeccable adapt`, `/impeccable animate`, `/impeccable audit`, `/impeccable bolder`, `/impeccable clarify`, `/impeccable colorize`, `/impeccable critique`, `/impeccable delight`, `/impeccable distill`, `/impeccable document`, `/impeccable harden`, `/impeccable layout`, `/impeccable onboard`, `/impeccable optimize`, `/impeccable overdrive`, `/impeccable polish`, `/impeccable quieter`, `/impeccable shape`, `/impeccable typeset`.

#### Persona Red Flags
> *Use Assessment A's selected personas from [critique-rubric.md](critique-rubric.md) plus 1 to 2 project personas from `PRODUCT.md` `## Users` and `## Brand Commitments` when present.*

Walk each persona through the primary action and name the exact elements and interactions that fail them rather than generic persona traits.

#### Minor Observations
Brief notes on smaller issues worth fixing.

#### Questions to Consider
Provocative questions that could unlock stronger solutions.

#### All Findings
List every surviving finding one per row: `| ID | P | H | Where | What | Fix |`.

#### Run Notes
Compactly report what was inspected (files, URLs, viewports) and any skipped or failed checks with reasons.

Be direct, specific, and honest: name exact elements, state user impact, give concrete fixes (never "consider exploring"), prioritize ruthlessly, and never soften criticism.

### Since Last Run (if prior report exists)

If `.impeccable/critique/` already holds an unclosed report for this target, open it **only after** drafting this critique's scores and findings (never alter current scores). Check each row of its `All Findings` table against current code/render and mark each earlier ID `fixed`, `partly fixed`, `still open`, or `unchecked`.

### Optional Snapshot Archive

When working inside a writable project repo on a concrete target (and not a read-only run), you may save the report body (from Design Health Score through All Findings, excluding Run Notes) to `.impeccable/critique/<date>-<target-slug>.md` with minimal YAML frontmatter (`target`, `date`, `total_score`, `max_score`, `closed: false`) so `/impeccable polish` can use its P0/P1 findings as a backlog. Mention the path in one line if written. Delivering the full report in chat always comes first.

### Ask the User

At the end of the report, ask 2 to 4 concrete, finding-grounded questions with 2 to 3 options each covering priority direction, design intent (if a tonal mismatch appeared), scope (top 3, critical only, or all issues), and off-limits constraints. Ask the user directly to clarify what you cannot infer. Never ask generic audience questions or end with only open-ended prompts.

Skip only when the report has **fewer than 3 Priority Issues** or on a read-only/delegated run, emitting `Questions skipped: <reason>`.

### Recommended Actions

After receiving answers, list prioritized commands matching the user's priorities, scope, and off-limits constraints, mapping each Priority Issue with specific focus context, skipping zero-issue commands, and ending with `/impeccable polish` if any fixes were recommended. Close with:

> You can ask me to run these one at a time, all at once, or in any order you prefer.
>
> Re-run `/impeccable critique` after fixes to see your score improve.

---

## Reference Material

Assessment A scores against [critique-rubric.md](critique-rubric.md).

### Scoring the report

| Score Range (of 40) | Percentage | Rating | What It Means |
|---|---|---|---|
| 36–40 | 90%+ | Excellent | Minor polish only; ship it |
| 28–35 | 70%+ | Good | Address weak areas, solid foundation |
| 20–27 | 50%+ | Acceptable | Significant improvements needed before users are happy |
| 12–19 | 30%+ | Poor | Major UX overhaul required; core experience broken |
| 0–11 | <30% | Critical | Redesign needed; unusable in current state |

When heuristics were scored `n/a`, read the band from the percentage (for example 24/32 is 75%, which is Good).

#### Issue Severity (P0–P3)

- **P0 (Blocking):** Prevents task completion entirely; fix immediately.
- **P1 (Major):** Causes significant difficulty or confusion; fix before release.
- **P2 (Minor):** Annoyance with a workaround; fix in the next pass.
- **P3 (Polish):** Nice to fix with no real user impact; fix if time permits.

Rule of thumb: if a user would contact support about it, it is at least P1.
