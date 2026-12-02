# Spec review

Run this before presenting a spec, plan, or ticket breakdown for approval. It is a review document: the reviewer reads it; the implementation agent does not carry it.

Each check is a question. A finding names the rule, the conflicting rule, and the resolution.

- **Closed set** — every open set ("and similar", unbounded labels, roles, or triggers) is a closed list or a rule that decides membership.
- **Precedence** — every routing, eligibility, or special case names what runs before what. The test: a one-passage special speaker against a generic fallback.
- **State matrix** — every retry, cooldown, cap, and failure path has a row, including the mixed case (one entry cooling, another failed non-429) and the exhausted case.
- **Identity** — every intermediate projection keeps row identity unique. Same-name and same-chapter collisions need a deterministic tie-breaker before the final cluster suffix exists. Example: `CharacterId` and `OriginalIds` in StoneText.
- **Phase boundary** — every inserted stage names the exact phases it sits between; "before projection" is not a boundary.
- **Test cutover** — the ticket that switches code owns the test rewrite. A prefactor leaves the old path's tests untouched; cleanup deletes them.
- **Observability** — every progress, warning, and failure has an owner, a trigger, and a format. A silent success is a finding.
