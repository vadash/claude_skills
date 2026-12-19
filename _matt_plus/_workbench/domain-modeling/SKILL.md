---
name: domain-modeling
description: Build and sharpen a project's domain model — challenge fuzzy terms, keep GLOSSARY.md small and current, and record only the decisions that earn an ADR.
disable-model-invocation: true
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design: challenge fuzzy terms, test boundaries with concrete scenarios, and record resolved terms or ADR-worthy decisions inline. (Merely *reading* `GLOSSARY.md` is not this skill.)

Domain language names the seams; when architecture shape, module depth, or seams are in question, read `skill://codebase-design`.

## File structure

Most repos have a single [bounded context](https://martinfowler.com/bliki/BoundedContext.html) (DDD sense):

```
/
├── GLOSSARY.md
├── docs/adr/
│   ├── 0001-event-sourced-orders.md
│   └── 0002-postgres-for-write-model.md
└── src/
```

If `GLOSSARY-MAP.md` exists at the root, the repo has multiple bounded contexts:

```
/
├── GLOSSARY-MAP.md
├── docs/adr/                     ← system-wide decisions
└── src/
    ├── ordering/
    │   ├── GLOSSARY.md
    │   └── docs/adr/             ← context-specific decisions
    └── billing/
        ├── GLOSSARY.md
        └── docs/adr/
```

Create files lazily — only when the first qualifying term or ADR is written.

## During the session

- **Challenge against the glossary**: call out conflicts immediately ("Your glossary defines 'cancellation' as X, but you mean Y — which is it?").
- **Sharpen fuzzy language**: propose a canonical term ("'account' — Customer or User?").
- **Stress-test with scenarios**: invent edge-case scenarios that force sharp boundaries between concepts.
- **Cross-reference with code**: surface contradictions between stated intent and existing code.
- **Update `GLOSSARY.md` inline**: capture qualifying terms immediately (don't batch), only when they pass `skill://domain-modeling/GLOSSARY-FORMAT.md` (contested term or `_Avoid_` synonym; most features add zero; product language only, never code/UI/config/build terms).
- **Offer ADRs sparingly**: default is zero ADR edits. Every new family and every new paragraph inside an existing family must clear all three proofs (hard to reverse, surprising without context, real trade-off) and the 30-second lookup / Rot tests. Extend an existing family before proposing a new one, get user confirmation before creating a new family file, and run `scripts/check_adrs.py` plus a cross-family `grep` before finishing. Full rules live in `skill://domain-modeling/ADR-FORMAT.md`.

## Reference files (read on demand)

- `skill://domain-modeling/GLOSSARY-FORMAT.md` — entry format, `_Avoid_` & cross-term bolding rules, inclusion test, `GLOSSARY-MAP.md`.
- `skill://domain-modeling/ADR-FORMAT.md` — 3-proof gate, 30-second lookup & Rot tests, size caps, rewrite-never-append editing, completion check, `docs/adr/README.md` bootstrap.
- `scripts/check_adrs.py` — mechanical check for file/paragraph/total caps and broken relative markdown links.
