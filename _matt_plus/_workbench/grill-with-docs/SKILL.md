---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which records only the decisions that earn an ADR.
disable-model-invocation: true
---

Read `skill://grilling` and run its interview against the plan or design in front of us.

Also read `skill://domain-modeling`. The plan or spec holds the design; the interview does not write a record per answered question. When the interview closes, run the review at `../grilling/spec-review.md` relative to this skill directory, fix what it finds, then apply the ADR and glossary tests. Most grillings add no ADR and at most two terms: extend an existing family or term before adding a new one, and a new family is only proposed until the user confirms it (gate in `skill://domain-modeling/ADR-FORMAT.md`).
