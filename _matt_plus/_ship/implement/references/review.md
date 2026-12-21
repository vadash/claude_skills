# Review a committed range

Two axes over one committed range: **Standards** (repo standards, security requirements, smell baseline) and **Spec** (R1…Rn). Keep them separate so one cannot mask the other; each axis writes its own validated result artifact.

## When

- **Flagged slice**: `<slice base>..HEAD`, before the next slice (one pass).
- **End review**: `<base>..HEAD`, at most two passes.

## Dispatch

Assign a result-artifact path outside the tracked tree for each axis. One parallel batch of two fresh `reviewer` tasks (Standards and Spec). Each reads `skill://code-review`, `skill://code-review/references/smells.md`, and `skill://code-review/references/result-contract.md` itself — never paste the smell list or schema.

```markdown
Review the committed range <base>..HEAD in <repo>.
Run: git log <base>..HEAD --oneline; git diff <base>...HEAD
Read and follow skill://code-review, skill://code-review/references/smells.md, and
skill://code-review/references/result-contract.md.
Axis: <Standards | Spec>
Artifact: <result JSON path outside the tracked tree>
Display-channel probe (both axes, only when the diff touches UI output paths): name the
captured output each branch drops, and where it surfaces instead; a branch that discards
output with no surface is a finding.
Apply the conditional lifecycle probe in skill://code-review when the diff changes
cross-boundary lifecycle transitions; keep the trace within the assigned axis.
Standards sources: <repo standards paths from Phase 1>
Spec: R1…Rn verbatim.

Write the strict result JSON to the artifact, validate it with the bundled CLI, and return
only the validator's compact stdout. Cite every finding as file:line with verbatim quotes
(no paraphrase) of the offending hunk and the standard/spec line it breaks. Repo standards
override the smell baseline. Skip anything tooling already enforces. Follow the result
contract's verdict rules and return only validated output.
```

Before applying fixes, validate both artifacts yourself with the bundled CLI (`python <skill-dir>/scripts/review_result.py <artifact>`). The canonical schema, renderer, exit codes, and no-filesystem-artifact fallback are in `skill://code-review/references/result-contract.md`. Only exit `0` (`PASS`) and exit `1` (`FAIL` with findings) are valid. Exit `2`, a missing artifact, or an unavailable validator fails closed: never treat it as `PASS`, and do not aggregate it. Both axes exit `0` → clean; otherwise apply the validated findings.

## Fix loop

- Design or multi-site finding → one Worker fixer with the findings.
- One-line mechanical finding → Orchestrator fixes directly.
- Re-run the wall, then commit `fix(<scope>): address review findings`.

## End review passes

Pass 1 runs the two-axis batch over `<base>..HEAD`. **Pass 2** runs only if pass 1 produced fixes: re-check each pass-1 finding against the fix commits and scan the fix diff. One fix max for pass-2 findings, never a third pass. Copy anything still open verbatim into the final report.

Findings are judgement calls, not a score; record any actionable issue as a finding and let the validator decide `PASS` vs `FAIL`.
