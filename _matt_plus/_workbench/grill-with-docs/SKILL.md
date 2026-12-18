---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which records only the decisions that earn an ADR.
disable-model-invocation: true
---

Read `skill://grilling` and `skill://domain-modeling`, then run the interview against the plan or design in front of us.

The plan or spec holds the design — do not write an ADR per answered question. When the interview closes, run `skill://grilling/spec-review.md`, fix what it finds, then apply the ADR and glossary gates (`skill://domain-modeling/ADR-FORMAT.md`, `skill://domain-modeling/GLOSSARY-FORMAT.md`). Most sessions add zero ADRs and at most two terms; extend an existing family or term before proposing a new one, and confirm with the user before creating a new ADR file.
