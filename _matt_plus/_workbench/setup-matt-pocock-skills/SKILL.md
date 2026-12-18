---
name: setup-matt-pocock-skills
description: Configure this repo for the engineering skills: where issues live, the triage label vocabulary, and the domain doc layout.
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

Scaffold the per-repo config the engineering skills assume: **issue tracker**, **triage labels**, and **domain docs**. Prompt-driven — explore, present findings, confirm, then write.

## Process

### 1. Explore

Inspect the repo directly (never guess):
- `git remote -v` and `.git/config` (GitHub, GitLab, or none?)
- Root `AGENTS.md` and `CLAUDE.md` (exists? already has `## Agent skills`?)
- Root `GLOSSARY.md`, `GLOSSARY-MAP.md`, and legacy `CONTEXT.md` / `CONTEXT-MAP.md` (if a legacy file is actually a domain glossary — not an agent context doc linked from `CLAUDE.md` — offer to `git mv` it to `GLOSSARY*` and update `docs/agents/domain.md`)
- `docs/adr/`, `src/*/docs/adr/`, `docs/agents/`, `.scratch/`
- Is `triage` installed (folder alongside this skill or in available skills)? Decides whether Section B runs.
- [Bounded contexts](https://martinfowler.com/bliki/BoundedContext.html) (DDD sense). Almost every repo has just one; a topic split (product vs build vocabulary) is **not** a second context.

### 2. Present findings and settle sections

Summarise what exists and what is missing. Walk sections one at a time, leading with the recommended answer so the user can accept in one word. Skip sections already settled by exploration (Section B if `triage` isn't installed; Section C if single bounded context).

**Section A: Issue tracker.** Default to GitHub (or GitLab if remote points there). Options:
- **GitHub** (`gh` CLI)
- **GitLab** (`glab` CLI)
- **Local markdown** (`.scratch/<feature>/`, good for solo/no-remote repos)
- **Other** (Jira, Linear, etc. — capture workflow in one paragraph)

Leave the GitHub/GitLab "PRs as a request surface" flag **off** without raising it (users can flip it later in `docs/agents/issue-tracker.md`).

For GitHub/GitLab without a remote, get the repo URL and wire it up (`git init`, `git remote add origin <url>`). Verify `gh repo view` / `glab repo view` succeeds before proceeding; if not, stop and say what is missing.

**Section B: Triage label vocabulary** (skip if `triage` not installed). Ask one question:
> Keep the default triage labels (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`)? (recommended: **yes**)

Collect overrides only if they say no.

**Section C: Domain docs.** Default to **single-context** (root `GLOSSARY.md` + `docs/adr/`) without asking. Offer **multi-context** (`GLOSSARY-MAP.md` + per-context files) only when exploration found genuinely separate bounded contexts.

### 3. Confirm

Show the draft `## Agent skills` block and the contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and (if applicable) `docs/agents/triage-labels.md`. Let the user edit before writing.

### 4. Write

**Target file**: edit `CLAUDE.md` if it exists; else edit `AGENTS.md` if it exists; if neither exists, ask which to create. Never create the other when one already exists. Update an existing `## Agent skills` block in place without disturbing surrounding sections.

```markdown
## Agent skills

### Issue tracker

[one-line summary]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one-line summary]. See `docs/agents/triage-labels.md`.

### Domain docs

[one-line summary: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Omit `### Triage labels` and `docs/agents/triage-labels.md` when Section B did not run. When Section B ran on GitHub/GitLab, create any missing labels (`gh label create` / `glab label create`).

Seed `docs/agents/*.md` from the templates in this skill:
- `skill://setup-matt-pocock-skills/issue-tracker-github.md`
- `skill://setup-matt-pocock-skills/issue-tracker-gitlab.md`
- `skill://setup-matt-pocock-skills/issue-tracker-local.md`
- `skill://setup-matt-pocock-skills/triage-labels.md` (only if `triage` installed)
- `skill://setup-matt-pocock-skills/domain.md`

For "other" trackers, write `docs/agents/issue-tracker.md` from the user's description.

### 5. Done

Report setup complete, note which skills consume these files (`to-tickets`, `to-spec`, `wayfinder`, and `triage` if installed), and mention `docs/agents/*.md` can be edited directly later.
