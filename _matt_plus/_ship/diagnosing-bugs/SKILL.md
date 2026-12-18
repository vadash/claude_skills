---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Fire it when the user says "diagnose" or "debug this", reports something broken, throwing, failing, flaky, or slow, or asks why a test, build, or deploy behaves differently from what they expected.
---

# Diagnosing Bugs

Discipline for hard bugs and performance regressions: earn a tight, red feedback loop before forming a theory or writing a fix. Skip a phase only when explicitly justified.

When exploring, read `GLOSSARY.md` (if present) for domain vocabulary and check ADRs in the area you touch.

## Redact

This workflow prints commands, outputs, and captured artifacts. **Redact every secret first** (`<REDACTED>`). Reference credentials via env vars rather than literals, and quote only signal lines from captured traces/headers. If redacted output isn't enough to diagnose, say so and ask the user.

## Phase 1: Build a feedback loop

**This is the skill.** Everything else is mechanical. A **tight** pass/fail signal that goes **red** on *this* bug finds the cause; bisection, hypotheses, and instrumentation all consume it. Without one, staring at code will not save you.

Spend disproportionate effort here. **Be aggressive. Be creative. Refuse to give up.**

1. **Automated test** (unit, integration, e2e) exercising the buggy path.
2. **Curl / HTTP script** against a running dev server.
3. **CLI invocation** with fixture input, diffing stdout against known-good output.
4. **Headless browser script** (Playwright / Puppeteer) asserting on DOM, console, or network.
5. **Replay a captured trace** (network request, payload, event log) through the code path in isolation.
6. **Throwaway harness** spinning up a minimal subset of the system with one function call.
7. **Property / fuzz loop** (e.g. 1000 random inputs) for "sometimes wrong output".
8. **Bisection harness** automating "boot at state X, check" for `git bisect run`.
9. **Differential loop** comparing old vs new version (or two configs) on the same input.
10. **HITL bash script** (last resort): if a human must click, drive *them* with `skill://diagnosing-bugs/scripts/hitl-loop.template.sh` so captured output still feeds back cleanly.

### Tighten the loop

Treat the loop as a product:
- Faster? (Cache setup, skip unrelated init, narrow scope.)
- Sharper signal? (Assert the exact symptom, not "didn't crash".)
- More deterministic? (Pin time, seed RNG, isolate filesystem, freeze network.)

A 30s flaky loop is barely better than none; a 2s deterministic loop is **tight**.

### Non-deterministic bugs

Chase a **higher reproduction rate**, not a single clean repro: loop 100×, parallelise, add load, narrow timing windows, inject sleeps. 50% flake is debuggable; 1% is not.

### When you genuinely cannot build a loop

Stop and list what you tried. Ask the user for: (a) access to a reproducing environment, (b) a redacted artifact (HAR, logs, core dump, timestamped recording), or (c) permission for temporary production instrumentation. Do **not** hypothesise without a loop.

### Gate: tight red-capable command

Phase 1 ends only when you have **one command** you have **already run at least once** (show command + redacted output) that is:

- [ ] **Red-capable**: exercises the actual buggy path and asserts the user's exact symptom.
- [ ] **Deterministic**: consistent verdict (or pinned high flake rate).
- [ ] **Fast**: seconds, not minutes.
- [ ] **Agent-runnable**: unattended (or via `skill://diagnosing-bugs/scripts/hitl-loop.template.sh`).

If you catch yourself reading code to theorise before this command exists, **stop**.

## Phase 2: Reproduce + minimise

Run the loop and watch it go red. Confirm:

- [ ] Matches the **user's** failure mode, not an adjacent bug.
- [ ] Reproduces reliably (or at a debuggable flake rate).
- [ ] Exact symptom captured (error, wrong output, timing).

### Minimise

Shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running after each cut. Keep only load-bearing elements — done when removing any remaining piece turns the loop green.

Do not proceed until reproduced **and** minimised.

## Phase 3: Hypothesise

Generate **3–5 ranked hypotheses** before testing any (single-hypothesis work anchors on the first idea). Each must state:

1. **Mechanism**: why this would cause the observed symptom.
2. **Falsifiable prediction**: what an experiment will show if true vs false.

No prediction = a vibe; sharpen or drop it.

**Show the ranked list to the user before testing** (cheap checkpoint — they often re-rank or rule out items immediately). Do not block if AFK.

## Phase 4: Instrument

Map each probe to a Phase 3 prediction. **Change one variable at a time.**

Tool preference:
1. **Debugger / REPL** if available (one breakpoint beats ten logs).
2. **Targeted logs** at boundaries that distinguish hypotheses — never "log everything and grep".

Tag every temporary log with a greppable prefix (`[DEBUG-BUG-123]`) so cleanup is mechanical.

**Perf branch**: skip logs; establish a baseline measurement (timing harness, profiler, query plan), then bisect. Measure first, fix second.

## Phase 5: Fix + regression test

Write the regression test **before the fix**, only if a **correct seam** exists (consult `skill://tdd` when test shape is unclear). A correct seam exercises the real bug pattern at the call site; a shallow unit test that can't replicate the trigger chain gives false confidence.

**No correct seam = a finding.** Note that the architecture prevents locking the bug down.

1. Add the regression test at the seam (if one exists) → watch it go **red**.
2. Implement the smallest fix for the confirmed root cause.
3. Watch the regression test go **green**.
4. Run the test suite to check for collateral damage.
5. Re-run the Phase 1 loop against the original (un-minimised) scenario.

## Phase 6: Cleanup

Verify all before finishing:

- [ ] Original Phase 1 repro is green at original scale.
- [ ] Regression test passes (or missing seam is documented).
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` the prefix).
- [ ] Throwaway scripts/harnesses deleted (or moved to a clearly marked debug path).
- [ ] Confirmed root-cause hypothesis recorded in the commit or PR message.
