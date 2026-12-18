# Review a committed range

Two axes over one committed range: **Standards** (repo standards + smell baseline) and **Spec** (R1…Rn). Keep them separate so one cannot mask the other.

## When

- **Flagged slice**: `<slice base>..HEAD`, before the next slice (one pass).
- **End review**: `<base>..HEAD`, at most two passes.

## Dispatch

One parallel batch of two fresh `reviewer` tasks (Standards and Spec). Each reads `skill://code-review` and `skill://code-review/references/smells.md` itself — never paste the smell list.

```markdown
Review the committed range <base>..HEAD in <repo>.
Run: git log <base>..HEAD --oneline; git diff <base>...HEAD
Read and follow skill://code-review and skill://code-review/references/smells.md.
Axis: <Standards | Spec>
Display-channel probe (both axes, only when the diff touches UI output paths): name the
captured output each branch drops, and where it surfaces instead; a branch that discards
output with no surface is a finding.
Standards sources: <repo standards paths from Phase 1>
Spec: R1…Rn verbatim.

Cite every finding as file:line with verbatim quotes (no paraphrase) of the hunk or
standard/spec line it breaks. Repo standards override the smell baseline. Skip anything
tooling already enforces. Be concise.
Clean axis → report exactly `PASS`.
```

`PASS` is the only clean verdict; anything else is findings.

## Fix loop

- Design or multi-site finding → one Worker fixer with the findings.
- One-line mechanical finding → Orchestrator fixes directly.
- Re-run the wall, then commit `fix(<scope>): address review findings`.

## End review passes

Pass 1 runs the two-axis batch over `<base>..HEAD`. **Pass 2** runs only if pass 1 produced fixes: re-check each pass-1 finding against the fix commits and scan the fix diff. One fix max for pass-2 findings, never a third pass. Copy anything still open verbatim into the final report.

Findings are judgement calls, not a score — a `PASS` with a noted nit is a pass.
