# Spec review

Run before presenting a spec, plan, or ticket breakdown for approval. Review checklist only; the implementing agent does not carry it.

Each check is a question. Every finding names the rule, the conflicting rule, and the resolution.

- **Closed set** — every open set ("and similar", unbounded labels, roles, or triggers) is replaced by a closed list or an explicit membership rule.
- **Precedence** — every routing, eligibility, or special case states what runs before what (e.g. a narrow override vs a generic fallback).
- **State matrix** — every retry, cooldown, cap, and failure path has a row, including mixed states (e.g. one entry cooling while another fails fatally) and the exhausted case.
- **Identity** — every intermediate projection preserves unique row identity, with a deterministic tie-breaker for collisions before final IDs exist.
- **Phase boundary** — every inserted stage names the exact adjacent phases it sits between ("before projection" is too vague).
- **Test cutover** — the ticket that switches production code owns rewriting the tests. Prefactors leave old-path tests untouched; cleanup deletes them.
- **Observability** — every progress event, warning, and failure has an owner, trigger, and format. Silent success is a finding.
