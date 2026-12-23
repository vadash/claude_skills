---
name: docs-gardening
disable-model-invocation: true
description: "Audit and refactor repository documentation for clear ownership, progressive disclosure, and low maintenance cost. Use when the user asks to clean up docs after a milestone, prune stale or duplicated documentation, organize a docs tree, reduce AGENTS.md context, or keep documentation from drifting. Applies even when the user says only that agents load too much context or docs repeat the code. Not for ordinary prose editing, isolated docstrings, or production-code refactoring."
---

# Docs Gardening

Keep the smallest useful set of documents that lets the intended reader find the right instructions and understand the contracts they cannot safely infer.

**Document decisions and constraints, not a second implementation.** Moving redundant prose into smaller files is not progressive disclosure. Delete the redundancy; preserve the meaning.

## 1. Establish scope and readers

Extract the requested outcome from the conversation: read-only audit, proposed structure, or applied cleanup. A request to assess documentation is not permission to rewrite it. Keep runtime code, tests, tooling, and product behavior outside a docs-only change.

Read the repository's applicable guidance and the named entry documents. Inspect the relevant build/config owners before suggesting commands or treating prose as redundant. Expand discovery through references and targeted searches, not a recursive preload of every document and source file.

Identify:
- **Readers:** coding agents, maintainers, operators, external users, or several audiences.
- **Entry points:** what loads automatically, what readers open first, and which routes they actually need.
- **Authority:** which documents define intended behavior, which describe implementation, and which are historical or generated.
- **Boundaries:** existing user changes, protected files, compatibility promises, and requested review/commit gates.

Source pointers work well for agents with repository access. They are not a substitute for a usable public API guide or an operator's recovery procedure. Optimize for retrieval by the actual reader, not deletion alone.

## 2. Choose one authoritative owner

For each candidate section, ask: **What would be lost if this disappeared, and where does that information belong?** Classify it as keep, shorten, link, move, delete, or unresolved. A small inline ownership map is enough; do not create a permanent audit report unless requested.

| Information | Preferred owner and treatment |
|---|---|
| Signatures, internal fields, class inventories, implementation flow | Source or generated reference; remove hand-maintained mirrors when the audience can use that owner |
| Commands, dependencies, tool versions, mechanical style | Build manifests, scripts, formatter/linter config; retain a minimal usable invocation and non-obvious prerequisites |
| Local ownership, ordering, platform workaround | Adjacent source comments; avoid a distant second explanation |
| Intended behavior, security boundaries, wire/persisted compatibility | Normative specification; retain precise obligations even when code makes them searchable |
| Architectural decision and rejected alternatives | Existing decision record, following the repository's history/supersession convention |
| Deployment, migration, recovery, manual acceptance | Audience-appropriate runbook; keep the procedure and its failure conditions |
| Task selection and navigation | Small entry document with task-triggered links |
| Historical measurements and incident evidence | Clearly dated/non-normative reference, loaded on demand |

A brief summary for another audience can be useful. Link it to the owner and avoid copying the full contract. Do not create an abstraction hierarchy merely to eliminate a sentence of repetition.

### Preserve intent before pruning

- **Implementation is evidence, not the specification.** When code and a normative document disagree, record the discrepancy. Do not silently weaken the requirement, bless the current behavior, or fix production code under a documentation task. Continue independent cleanup; ask only when an unresolved authority decision blocks the edit.
- Preserve security exclusions, units, ranges, ordering, cancellation acknowledgement, durability, failure outcomes, compatibility and accessibility requirements. A short positive summary does not replace an important negative constraint.
- Before removing a duplicate, compare both versions. One may contain an exception, recovery action, or stronger boundary absent from the other. Reconcile without inventing a new combined requirement; surface genuine contradictions.
- Treat source-of-truth claims as claims to check. Before removing YAML front matter, schemas, token tables, examples, or generated-looking material, inspect generators, tests, build configuration and known consumers. “No consumer found in the searched scope” is not proof that external consumers do not exist.
- Preserve useful examples and independent wire/format vectors. They may teach or establish compatibility rather than merely repeat code.

## 3. Make entry documents dispatchers

Keep always-loaded agent guidance focused on:
1. Why the project exists and the essential supported environment.
2. Universal constraints that prevent costly mistakes.
3. A compact source orientation where discovery is otherwise difficult.
4. Which document to load for which task, including how to find focused verification.

Use explicit triggers such as “changing authentication,” “running device tests,” or “publishing a release,” not a list headed “read all these first.” Tell agents to load only relevant owners and follow further links on demand.

Aim for **task → relevant contract or guide → source**. Link directly to the likely destination when an extra index would add no decision. Keep a router only when it helps select among genuinely different tasks.

Prefer the existing layout. Do not add parallel AGENTS/CLAUDE instructions, a new documentation hierarchy, a root README, or a per-directory index without a distinct reader need. Keep glossary, decisions and research discoverable without making them universal prerequisites.

Use repository-relative links and file + symbol/heading pointers. Verify the symbol exists. Avoid hard-coded source line numbers in maintained docs, copied directory trees, exhaustive command catalogues, and prose versions of lint rules.

## 4. Apply the smallest coherent slices

Establish each retained owner's content before removing its duplicates or changing its callers. Consolidate the contracts first; update incoming links and task routes in the same coherent slice so no intermediate state leaves readers stranded.

For a large cleanup, track the scoped documents and their dispositions. Do not quietly omit a difficult item. For a small fix, edit directly rather than building an audit process around it.

If delegating, use parallel read-only research where it helps; serialize writers sharing a checkout. Give each writer explicit files, retained obligations and non-goals. Verify the slice before another writer builds on it. Commit only when requested or required by the established repository workflow.

Keep changes semantic, not cosmetic:
- Remove a source mirror instead of replacing a code block with an equally long prose inventory.
- Preserve historical evidence; remove stale loading instructions without rewriting old observations as current facts.
- Remove obsolete references when deleting a redundant router; retain any unique guidance at its proper owner.
- Do not introduce linters, generators, doc-test frameworks or permanent checking scripts just to tidy documentation.
- Do not chase a line-count target. Dense paragraphs and extra navigation can cost more than the lines they replace.

## 5. Verify both navigation and meaning

After the last edit in each slice, use existing documentation checks at the narrowest relevant scope. If none exist, perform lightweight checks with available tools rather than adding infrastructure.

Check:
- Local links, heading fragments, source paths/symbols, and references to moved/deleted files.
- Retained command examples against the real scripts/manifests; preserve working-directory, environment and permission prerequisites. Do not execute deployment, destructive or credential-consuming commands merely to verify documentation.
- Preservation of the retained contracts, including exceptions and failure paths, against the original authoritative text. Valid Markdown and matching keywords alone do not establish semantic equivalence.
- Representative reader journeys: can a maintainer find the relevant constraint and focused check without loading unrelated guides? Can an operator still complete the documented procedure without reading implementation internals?
- Generated or executable documentation through its actual consumer when changed. Prose-only edits do not justify unrelated application builds or full test suites.

Inspect the checker results and resolve failures before calling an applied cleanup complete. Report what was checked and what was not; documentation checks do not establish runtime, visual or release readiness.

## Delivery

For an **audit**, give a concise verdict and concrete findings with source anchors, proposed owner/action, and a leave-alone list. Distinguish confirmed drift from unresolved intent. Do not imply files were changed.

For an **applied cleanup**, state the owner/routing changes, important preserved contracts, verification results, and any genuine blockers. Mention commits only if made. Report size reduction only if measured; it is context, not proof of quality.

Keep plans and work logs in the conversation unless the user asks for an artifact. Leave the repository with useful documentation, not documentation about the cleanup.
