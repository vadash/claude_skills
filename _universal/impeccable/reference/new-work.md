# New visual work

Use this flow for a new surface or replacement visual identity. `PRODUCT.md` owns product truth, `DESIGN.md` owns durable visual decisions, and a concise direction contract holds route strategy. Complete [init.md](init.md) first if `PRODUCT.md` is missing (never for missing `DESIGN.md`).

Read the active surface's mode file before proposing directions or building: [mode-persuade.md](mode-persuade.md) for Persuade and Experience, [mode-operate.md](mode-operate.md) for Operate, or [mode-read.md](mode-read.md) for Read.

## 1. Decide what is already true

Read `DESIGN.md`, representative code, tokens, components, and assets.

- **Redesign:** preserve product truth, content, function, constraints, and explicit brand commitments; replace the old visual world rather than polishing it.
- **Established world:** inherit it. Missing `DESIGN.md` never erases coherent code identity; document it instead of inventing a new one.
- **Incomplete brand:** preserve confirmed assets and recognizable traits, then expand the system with the user for this surface.
- **No visual authority:** create a new world with the user.

A section, component, feature, or state inside an established surface inherits that surface. Never turn a local addition into a new identity exercise.

## 2. Ask what will change the work

Before implementation, ask two or three related questions (skip settled facts, not the questions: `DESIGN.md` settles the visual world, not this surface's purpose or concept).

- **Persuade:** who must act, what they should believe, which real proof, content, or assets earn that belief.
- **Operate:** the task, information, important states, frequency, constraints.
- **Read:** the reader's question, source material, structure, wayfinding.
- **Experience:** what leads, how exploration unfolds, which interaction or transition matters.

Across modes, ask what success looks like, what must remain untouched, and what would make a polished result feel wrong. Never ask for CSS values or canned aesthetic lanes. On a new or replacement world these are product questions only: propose no look of your own before deriving the candidate worlds, because a direction named in a question is the one the answer confirms.

## 3. Choose the right amount of invention

### Extend an existing surface

Inherit its world and composition. Resolve only the new purpose, content, hierarchy, states, interaction, and how the addition joins the surrounding experience. No concept tournament, and no `DESIGN.md` change unless the user approves a durable system change.

### Create a whole surface inside an established world

Keep the visual system fixed. A whole new page, screen, or flow is structurally open unless the user's own words fix its layout; the kind of content (a pricing table, a list of dates, a form) never settles it. Derive five to seven materially different structures from the content, task, and user behavior, then present three distinct structural options (plain-word name, one-line thesis, first-viewport layout, and trade-off) and let the user choose before coding. Skip this round for local extensions or narrow, already-specified requests.

### Create or replace the visual world

Read [new-work-world.md](new-work-world.md), follow it, and return for step 4 once a direction is locked.

## 4. Commit the world

Pick a color strategy before picking colors:
- **Restrained:** neutrals tinted from the world plus one accent (common on Operate and Read surfaces, where color still does real structural jobs)
- **Committed:** one saturated color carries 30-60% of the surface
- **Full palette:** 3-4 named roles
- **Drenched:** the surface IS the color

Persuade and Experience surfaces have permission for the bolder strategies; take them when the brief allows. Color commits at page scale: fields that own whole regions, not accents scattered over a neutral ground. Dark or light is never a default: write one sentence of physical scene (who uses this, where, under what light) and let it force the answer.

Choose faces like objects from the subject's world, in the mode's register. Operate and Read surfaces are well served by system stacks and workhorse UI faces; Persuade and Experience surfaces want faces with a point of view, and these training-data defaults mean you stopped looking:
`Fraunces`, `Playfair Display`, `Cormorant`, `Lora`, `Crimson`, `Newsreader`, `Syne`, `Space Grotesk`, `Space Mono`, `IBM Plex`, `Inter-as-display`, `DM Sans`, `DM Serif`, `Outfit`, `Plus Jakarta Sans`, `Instrument Sans`.
Naming one of these faces anyway requires a reason no other face could satisfy, and a subject association is never that reason: books wanting a serif, bookshops wanting hand-lettering, and tech wanting a mono are the associations the list exists to break.

Calibration: AI-generated interfaces cluster around a few looks regardless of subject:
- warm cream ground, high-contrast serif display, and a terracotta or signal-red accent;
- near-black with one neon accent and glowing edges;
- broadsheet-editorial hairlines, italic display serif, and small tracked mono labels;
- flat saturated ink with black boxes, hard offset shadows, and heavy condensed display type.

All are legitimate when the brief calls for them. Where the brief leaves the aesthetic free, landing in one means the self-check failed: if someone could guess your aesthetic from the category alone, or from category-plus-avoidance, rework until neither answer is obvious. Energy is not the enemy of trust: a brief's negative constraints (no gamification, no hype) rule out those devices, not exuberance, and adjectives describing the product's behavior (quiet support, calm coaching) do not dictate the surface's energy. A bookish, warm, or child-facing subject does not license defaulting to cream ground + italic serif + lamplight: book cloth, thread, jackets, endpapers, and shelf ephemera span the whole saturated spectrum, and cream paper is the smallest corner of that world. A brief-pinned world pins the world, not its softest rendition.

## 5. Record the direction contract

Before writing code, settle the chosen direction as a crisp development-only contract (five short blocks, ~150 words; record it in your working plan or a surface brief under `.impeccable/surfaces/` when the project tracks briefs):

- **THESIS:** The one idea this surface owns and the category default it refuses.
- **OWN-WORLD:** The palette and component language, recognizable with content removed. (Check: if it says cream, paper, parchment, ivory, or lamplight for a Persuade surface the brief did not pin, rework from the world's saturated materials first.)
- **STORY:** What the visitor understands, believes, and does.
- **FIRST VIEWPORT:** Exact composition, scale, and primary action placement.
- **FORM:** The chosen form, its signature interaction, and its motion grammar (or the quoted words that pinned it).

If any block reads like a mood, the direction is not decided yet.

Never copy the direction contract into implementation source or any browser-delivered artifact: no HTML or framework comments, hidden DOM, `<template>`, `data-*` attributes, rendered JSX/TSX, serialized props or state, metadata, or accessibility-only text.

For `shape`, return the direction to [shape.md](shape.md) and stop before persistence or implementation.

## 6. Build with full commitment

Read [craft-floor.md](craft-floor.md) before your first UI edit.

Build the chosen direction, not a safer interpretation of it. The form supplies structure, reading order, component conventions, and native motion; the product supplies every fact. Commit every atom: nav, buttons, inputs, and links are rebuilt in the form's vocabulary, and a stock component inside a committed form is a lapse. Land the first build fully committed; the passes that follow exist to make the committed thing clear and effective, never to dilute it.

- **The first viewport is a thesis, not a header.** Demonstrate the mechanism immediately, at the scale the form has in life; do not trap the concept inside a standard hero or card shell. The memory test: if someone left after one viewport, what would they describe an hour later? If the honest answer is a mood, the concept has not committed yet.
- **Prove, don't claim.** Show the subject doing its job: the interface at work, the mechanism dramatized, specifics a competitor could not copy-paste. Demonstration data is design material: author it at full fidelity and label it synthetic; commercial and factual claims stay uninventable.
- **Author the assets; never substitute chrome.** Great surfaces live on carefully made content: names, entries, copy, covers, thumbnails, textures. In greenfield work every blank the ask round left open is yours to author at production fidelity; content is authorable, claims are labelable, no section is omittable. Gradients, glass, generic icon tiles, and many-vertex `clip-path` polygons where an authored asset belongs are the gap wearing chrome.
- **Draw a print material in its own technique.** A world whose illustration is engraved, etched, or pen-and-ink is drawn as line: strokes carry the form, hatching (SVG patterns clipped to each shape) carries the tone, and color sits inside the lines as a translucent wash. Flat fills under a thin outline read as clip-art.
- **Build the form's web leverage.** When the chosen world names a technique (canvas, WebGL, view transitions, generative motion), build the technique itself, not a static imitation of it.
- **Pace the scroll like a studio.** Vary density, scale, image, motion, and quiet inside one grammar; a dense passage earns a quiet one, and the page ends anchored by a real close. One spacing rhythm throughout, with more space above a heading than below it.
- **Use real, verified imagery when the brief implies it.** Search for the subject's physical object rather than the category; one decisive photo beats five mediocre ones. Verify image URLs resolve.
- **Author motion as material.** Give the page the form's native motion once, orchestrated, rather than scattered hover effects. Bound expensive effects and keep content visible by default.

Preserve semantics, accessibility, performance, responsiveness, project conventions, and working behavior.

## 7. Inspect and finish

### Capture and self-check

Inspect target sizes at shipped breakpoints using available browser or preview tools:
- **Web:** Check desktop (e.g. 1440px wide, full page from top) and mobile (e.g. 390px wide), plus any user-specified viewport. Settle motion before capturing and inspect every screenshot for blank, broken, clipped, or half-loaded regions.
- **Native:** Inspect shipped device classes per OS (phone and tablet) per [ios.md](ios.md) / [android.md](android.md).
- **Interactive surfaces:** Drive every reachable state (open, closed, hover, focus, error, empty, overlong copy) for overlap, clipping, dead actions, and keyboard focus.

Walk the direction contract over the rendered captures: every STORY action works, code-drawn subjects read cleanly at shipped size, and Persuade surfaces explain what, why, and the primary action in seconds. Batch fixes and confirm once.

### Fresh-eyes finish review

After self-check, run a fresh-eyes finish review before shipping (spawn an isolated review subagent when subagent tooling is available, passing the request, confirmed answers, artifact paths, rendered captures, direction contract, `PRODUCT.md`, and `reference/craft-floor.md`; without subagents, step out of build mode and perform the checklist explicitly):

1. **Evidence:** Required breakpoints (desktop + mobile, or target native device classes) were actually rendered and inspected cleanly.
2. **Contract, promise by promise:** Does the build deliver THESIS, OWN-WORLD, STORY, FIRST VIEWPORT, and FORM without diluting into a safer template?
3. **Truth:** Demonstration data is authored at fidelity and labeled synthetic; no invented commercial claims; no placeholder chrome substituting for real content.
4. **Craft floor:** Hold rendered captures against [craft-floor.md](craft-floor.md) (Verify + Refuse list): contrast, elevation declared once, spacing rhythm, typography/overflow, states, no banned eyebrows/kickers, no gradient text, no side-stripe bars, no glyph-icons, no system display faces.

Grade with one of four dispositions:
- **recapture:** evidence missing or invalid -> capture cleanly and re-review.
- **rebuild:** direction or fidelity failed wholesale -> rework named regions and re-review.
- **fix:** ordered list of material fixes -> batch them once, re-verify the rendered regions, and confirm each fix resolved (max two rounds; report anything remaining honestly).
- **ship:** material fixes empty -> proceed to documentation.

### Documentation and close

On a new or replacement world (or approved system change), update or write `DESIGN.md` from the built world following [document.md](document.md). If `DESIGN.md` already exists, show it first and ask whether to refresh, overwrite, or merge. Ordinary extensions do not rewrite `DESIGN.md`.

Open the final response with one line stating what is ready and how to open or view it (URL, command, or file path), followed by the review disposition and any remaining notes.
