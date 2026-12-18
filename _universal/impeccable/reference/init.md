# Init flow

`init` captures durable product truth in `PRODUCT.md`. It never invents a visual world or writes `DESIGN.md` ([new-work.md](new-work.md) creates or expands one; [document.md](document.md) records an incumbent one).

## Step 1: Load current state

Check for an existing `PRODUCT.md` at the project root (or in a monorepo child app, confirm shared versus app-specific scope before writing so you do not create a competing file).

- **No `PRODUCT.md`:** explore, interview, and write it.
- **`PRODUCT.md` exists:** ask what is stale or missing; do not reopen confirmed fields without reason.
- **Legacy `PRODUCT.md`:** add only durable missing facts; absent `## Platform` means `web` unless evidence says otherwise.
- **Only `DESIGN.md` exists:** leave `DESIGN.md` untouched and create `PRODUCT.md`.
- **Redesign/rebrand:** preserve confirmed product truth unless the user changes it; visual replacement belongs to [new-work.md](new-work.md).

Never silently overwrite an existing file or offer `DESIGN.md` during init. If another command invoked init, finish `PRODUCT.md` and resume that command (`shape` resumes its task interview first; visual builds continue in `new-work`).

## Step 2: Explore the project

Scan the repo first so the user never repeats known facts: product docs and copy, package/config and app boundaries, features/workflows/routes/roles, existing brand assets and commitments, and platform/accessibility signals. Treat repository evidence as a hypothesis, not approval, and note visual maturity without documenting or extending the design system.

Form a platform hypothesis: `web`, `ios`, `android`, or `adaptive` (one product adapting its design language per OS). Mobile web and web-wrapped native shells remain `web`.

## Step 3: Interview for product truth

Ask the user directly to clarify what you cannot infer. Ask only about material gaps that the repository and request do not answer with strong evidence.

Cap rounds at three focused questions, require at least one real answer or approval round before writing a new `PRODUCT.md`, and confirm inferences.

If running unattended with no way to ask the user, infer from the explicit brief, label every inferred fact in `PRODUCT.md`, and disclose the substitution in your first reply.

Lead with the highest-impact unknowns:
1. Who is the primary user, in what situation, and what job are they doing?
2. What does the product make possible, and what is its meaningfully different mechanism or position?
3. What durable constraints, assets, evidence, or product facts must future work preserve?

Confirm ambiguous platform separately. On a greenfield build with no framework or scaffold, treat stack as a user decision: propose a plain default once (web: static HTML/CSS; native: the platform's toolkit), asking stack and host outright only when the user signals technical preferences. Record their answer under `## Stack`, or `"delegated: <what you chose and why>"` when they accept your choice. Add another round only for material audience, brand commitment, evidence, or accessibility gaps, and record undecided facts rather than inventing them.

Do not ask for aesthetic direction, feel, visual references, colors, typography, or style during init; if volunteered as a binding constraint, record it without expanding it.

**Belongs here:** users, jobs, workflows, purpose, success, positioning, operating context, capabilities, constraints, terminology, evidence, platform, accessibility, confirmed voice, assets, and brand commitments.
**Does not belong here:** visual worlds, palettes, typography, components, page concepts, visitor mode, narrative/CTA strategy, or invented testimonials, pricing, benchmarks, or deployment claims.

## Step 4: Write PRODUCT.md

Write only confirmed facts and explicitly marked open decisions; omit irrelevant sections instead of adding filler.

```markdown
# Product

## Platform

web

## Stack
[Greenfield only: user's answer, e.g. "static HTML/CSS", "Astro", or "delegated: <choice and why>". Omit on existing codebases.]

## Users
[Primary users, situation, and job. Add secondary audiences only if confirmed.]

## Product Purpose
[What the product does, why it exists, and what success means.]

## Positioning
[Mechanism or claim a neighboring product could not truthfully copy.]

## Operating Context
[Workflows, environments, tools, documents, materials, and rituals used with or evaluating the product.]

## Capabilities and Constraints
[Confirmed functionality, technical constraints, terminology, and explicitly undecided facts.]

## Brand Commitments
[Existing name, voice, assets, personality, identity constraints, and binding references. Omit if none.]

## Evidence on Hand
[Real content, data, demos, testimonials, case studies, press, or assets with paths. State absences not to fabricate.]

## Product Principles
[Three to five durable strategic principles from confirmed answers; no visual recipes.]

## Accessibility & Inclusion
[Known user needs or required standard. Omit if none established.]
```

`## Platform` is the bare value `web`, `ios`, `android`, or `adaptive`. Preserve useful legacy headings. Write new files at the resolved project root (`PRODUCT.md`) before any visual-world work.

When the recorded platform is `ios`, `android`, or `adaptive`, load [ios.md](ios.md), [android.md](android.md), or both before any design work.

### Completion gate

Verify `PRODUCT.md` exists at the resolved path with the confirmed record before loading `new-work` or resuming `shape`/build. Never substitute interview notes, planning packets, or design prose.

## Step 5: Wrap up or resume

Summarize captured and undecided facts without offering `DESIGN.md` merely because it is missing.

Recommend the next step from actual state:
- Empty/early project: ask for the first surface to build, or `/impeccable shape <surface>` for a brief without code.
- Coherent existing UI without `DESIGN.md`: `/impeccable document` if they want the incumbent system recorded.
- Existing surface needing work: name the best scoped command.

If another command invoked `init`, resume it directly.
