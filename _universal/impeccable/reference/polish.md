> **Additional context needed**: quality bar and shipping constraints.

Polish is refinement, never concealed redesign. Preserve the incumbent visual world, content, behavior, and everything outside scope. If the concept itself is wrong, say so and recommend redesign or `bolder` instead of smuggling in a replacement.

A clean checklist is defect evidence, not proof of quality. Inspect the rendered experience and real interaction path.

## 1. Establish the system

Read `DESIGN.md`, representative tokens, shared components, patterns, and neighboring flows, or follow coherent project conventions when no formal system exists. Classify each drift before fixing it: a **missing token** that needs a reusable value, a **one-off implementation** that a shared component should replace, a **conceptual mismatch** against comparable product areas, or a **local defect** that is incomplete or inconsistent. Fix the cause at the narrowest correct level, and ask whenever a binding system principle cannot be inferred.

## 2. Gather the evidence

Use the feature yourself at its representative sizes: desktop and mobile on the web via available browser tools, or shipped device classes on native platforms per [ios.md](ios.md) / [android.md](android.md). Check functional completeness, quality bar, time and scope constraints, alignment and spacing rhythm, and real states, content lengths, roles, and input methods.

If a prior unclosed critique report exists under `.impeccable/critique/` for this target, read it as one input and fold relevant open P0 and P1 findings into your pass (naming the report read). Run an independent inspection either way so you catch anything the prior report missed or that changed since.

## 3. Triage

Fix functional defects before cosmetic ones, in order:
1. Broken or blocked tasks, data loss, misleading state, and inaccessible paths
2. Missing loading, empty, error, success, disabled, and permission states
3. Flow, hierarchy, responsive, and design-system drift
4. Visual and motion inconsistencies
5. Code and asset cleanup

Do not perfect one corner while leaving the rest below the same quality bar.

## 4. Polish the whole path

- **Flow and hierarchy:** Match neighboring mental models, terminology, disclosure, routing, and save patterns. Make the primary task and state obvious without flattening everything to equal weight, and connect arrival, transition, empty, and recovery states seamlessly.
- **Layout and type:** Align to the grid and spacing scale optically as well as mathematically, with tight groups and generous separation. Keep same-role typography consistent and test measure, wrapping, localization expansion, zoom, font loading, and every supported viewport.
- **Color, imagery, and icons:** Use semantic tokens across themes, verify text, control, and focus contrast in every state, keep icon families and optical alignment coherent, and prevent image layout shift with proper aspect ratios and alt text.
- **Interaction and state:** Complete default, hover, focus, active, disabled, loading, error, and success states with visible keyboard focus, logical tab order, labels, and proper touch targets. Keep motion coherent, interruptible, and purposeful without adding animation just to make polish visible, and test long, missing, localized, offline, slow, and permission-limited content.
- **Content and code:** Keep terminology, capitalization, punctuation, and factual copy consistent, and ask before changing claims. Remove debug code, dead styles, and polish-created duplication, replace one-offs with shared components, and promote only genuinely reusable values to tokens.

## 5. Verify and finish

Walk the complete path again with mouse, keyboard, and touch across all supported web viewports or native device classes and orientations. Confirm every state, zoom, contrast, focus, screen-reader name, console health, layout shift, interaction latency, image loading, supported browser or OS behavior, and agreement with `DESIGN.md`, [craft-floor.md](craft-floor.md), and scope.

Run relevant project checks (typecheck, lint, tests) and finish with a clean source diff free of accidental churn or temporary artifacts. If this pass cleared every Priority Issue from a `.impeccable/critique/` report you read, mark its frontmatter `closed: true` (leave it open if Priority Issues remain).
