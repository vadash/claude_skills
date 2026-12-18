---
name: impeccable
description: "Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, settings, onboarding, empty states, and native iOS or Android screens. Handles UX review, hierarchy, layout, typography, color, motion, UX copy, accessibility, responsive behavior, edge cases, and capturing or documenting design systems (DESIGN.md, tokens). Also for making bland UI bolder, loud UI quieter, or ambitious visual effects. Not for backend-only or non-UI tasks."
license: Apache 2.0
---

This skill gives you the judgment and discipline to build interfaces that earn the name out-of-distribution craft. Work as an award-winning design director would: production-grade code, a clear POV, a deep grasp of what the client and its users need, and exceptional craft.

Core principles:
- Finish the job. No hedging, no shortcuts: the deliverable is complete, except assets the user must provide.
- Scale ambition to the surface's mode (see Modes). Persuade and Experience get full commitment: bold, distinct work with a point of view. On Operate and Read, ambition shows as precision and restraint, and patterns the visitor already knows earn their place.
- Verify rendered pages at shipped sizes (desktop and mobile on web; target device classes on native) using available browser or preview tools, and batch fixes.
- **The brief wins.** Honor pinned aesthetics, eras, materials, fonts, and palettes even when they conflict with a saturated-pattern warning. Redirecting a clear brief toward your taste is failure.
- **Refinement preserves; redesign replaces.** Refinement keeps the incumbent identity, behavior, copy, and everything outside scope. Ask before replacing factual copy or adding claims. Redesign keeps product truth, content, function, native affordances, and constraints, but treats the old look as evidence and anti-reference; choose a replacement world in `new-work` and update `DESIGN.md`. Never split the difference into polish on the discarded look. Missing `DESIGN.md` alone does not make a project greenfield.

## Setup

1. **Read project context directly.** Check for `PRODUCT.md`, `DESIGN.md`, and the target files in the project root (or relevant workspace root). If `PRODUCT.md` declares `ios`, `android`, or `adaptive`, read `reference/ios.md`, `reference/android.md`, or both before any design work.
2. **Load the request's playbook.** Read the matching Commands-table reference for an explicit or implied sub-command (ask once if two fit), or read `reference/new-work.md` for a new surface or replacement visual world. Load split parts together: `reference/new-work-world.md` for a new or replacement world, and `reference/critique-rubric.md` for an inline or native critique (pass its path to a delegated review subagent instead). Inspect the target files first.
3. **Load the craft floor.** Read `reference/craft-floor.md` immediately before any UI edit, including small refinements; skip it for planning-only work.

## Modes

Choose the mode from the requested surface, not the product, and carry it in the surface brief. For deeper Operate and Read guidance, see `reference/operate.md`.

- **Persuade:** the visitor decides and acts (landing pages, marketing, pricing); ship real imagery when the brief needs it.
- **Operate:** the visitor completes a task (apps, dashboards, tools); scanability, consistency, and the real usage scene lead.
- **Read:** the visitor understands something (docs, articles, docs index); structure for comprehension first.
- **Experience:** the visitor is inside the work (portfolios, galleries, showcases); the artifact leads and chrome recedes.

## Commands

| Command | Playbook (on `ios`, `android`, or `adaptive`, use the native link) |
|---|---|
| `shape` | [Plan UX and UI before code, then enter new-work](reference/shape.md) |
| `init` | [Capture PRODUCT.md](reference/init.md) |
| `document` | [Generate DESIGN.md from code or seed](reference/document.md) |
| `extract` | [Extract reusable tokens and components](reference/extract.md) |
| `critique` | [UX design review with heuristic score](reference/critique.md) |
| `audit` | [Accessibility, performance, and responsive checks](reference/audit.md) ([native](reference/audit.native.md)) |
| `polish` | [Final quality pass before shipping](reference/polish.md) |
| `bolder` | [Amplify safe or bland designs](reference/bolder.md) |
| `quieter` | [Tone down aggressive or loud designs](reference/quieter.md) |
| `distill` | [Strip to essence and remove complexity](reference/distill.md) |
| `harden` | [Production errors, i18n, and edge cases](reference/harden.md) |
| `onboard` | [First-run flows and empty states](reference/onboard.md) |
| `animate` | [Add purposeful motion](reference/animate.md) |
| `colorize` | [Add strategic color](reference/colorize.md) |
| `typeset` | [Improve typography and fonts](reference/typeset.md) |
| `layout` | [Fix spacing, rhythm, and hierarchy](reference/layout.md) |
| `delight` | [Add personality and memorable touches](reference/delight.md) |
| `overdrive` | [Push past conventional limits](reference/overdrive.md) |
| `clarify` | [Improve UX copy, labels, and error messages](reference/clarify.md) |
| `adapt` | [Adapt for devices and screen sizes](reference/adapt.md) ([native](reference/adapt.native.md)) |
| `optimize` | [Diagnose and fix UI performance](reference/optimize.md) |

## Routing

- **No argument:** read `reference/routing.md` and present a context-aware menu (never auto-run a command).
- **Workflow or command-selection questions:** read `reference/routing.md` and advise without executing commands unless asked.
- **General design work:** missing `PRODUCT.md` routes new surfaces or replacement worlds through `init` then `new-work`, while narrow refinements proceed on incumbent code and offer `init` afterward.
