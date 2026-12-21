---
name: tdd
description: Test-driven development, the red → green loop. Fire this before writing production code, when a reported bug needs a failing test to reproduce it, when the user says red-green-refactor, or when a feature needs integration tests.
---

# Test-Driven Development

TDD is the red → green loop. Consult every section before and during each cycle, not after.

When exploring, read `GLOSSARY.md` (if present) so test names and interfaces match domain language, and respect ADRs in the area you touch.

## What a good test is

Tests verify observable behaviour through public interfaces, never implementation details. Code can be rewritten entirely and tests should not notice. A good test reads like a specification ("user can checkout with valid cart"), with one logical assertion describing WHAT, not HOW.

References (read on demand):
- `skill://tdd/tests.md` — worked good and bad test examples
- `skill://tdd/mocking.md` — boundary-only mocking and mockable interface shapes

## Seams: where tests go

A **seam** is the public boundary where you observe behaviour without reaching inside.

**Test only at pre-agreed seams.** Before writing any test, list the proposed seams (one line each: what it catches, what it misses) and confirm with the user: *"What's the public interface, and which seams should we test?"* Prefer existing seams and the highest seam available.

When the interface shape itself is in question (depth, seam placement, what to expose), read `skill://codebase-design` for the shared vocabulary.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, asserts call counts/order, or verifies via a side channel (e.g. querying the DB directly). Tell: breaks on behaviour-preserving refactors.
- **Tautological**: recomputes the expected value the same way the code does (`expect(add(a, b)).toBe(a + b)`), passing by construction. Expected values must come from an independent source: a known-good literal, worked example, or spec.
- **Mock drift**: a boundary mock returns, throws, or writes something the real dependency never would, so tests pass against fictional behaviour. Ground mocks in an independent source: recorded responses, dependency docs/types, or contract tests.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests pin *imagined* shapes instead of user-facing behaviour and lock structure before you learn from the code. Work in **vertical slices** instead: one test → one implementation → repeat, each a **tracer bullet**.

## Rules of the loop

Use this loop when the active runtime permits intermediate test execution. If it requires final-only verification, prepare tests and implementation statically, run the required scoped checks after edits settle, and report **RED NOT RUN**. That is verified final-only work, not observed TDD proof. The repository's verification policy owns final gates; the loop does not add a full-suite gate.

- **Red before green.** Write one failing test at the agreed seam and watch it fail *because the behaviour is missing* (not a typo or missing import), then write only enough code to pass it. No speculative features.
- **One cycle at a time per owner.** One seam, one test, one minimal implementation per cycle; independent owners may work on disjoint slices under the orchestration policy.
- **Refactoring belongs to review, not this loop.** Hand the green cycle to `skill://code-review` to drive cleanup with behaviour unchanged.
