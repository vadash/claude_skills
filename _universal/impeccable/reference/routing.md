# Command guidance

## Workflow questions

Give advice without executing commands; the menu below is only for bare invocations. Consult relevant command references as needed for prerequisites and scope. If the user also requests execution, follow that request.

## No-argument routing: the context-aware menu

Read this when the user invokes `/impeccable` with no argument. They are asking "what should I do?" Make the menu context-aware instead of static.

Inspect the project root directly before answering: check whether `PRODUCT.md` and `DESIGN.md` exist, check `## Platform` in `PRODUCT.md` (`web`, `ios`, `android`, or `adaptive`), inspect recent git changes (`git status` / modified UI files) if in a git repo, and check `.impeccable/critique/` if any prior critique reports exist.

If `PRODUCT.md` is missing, lead the menu with `/impeccable init` (one line on why) and show the rest below; never silently jump into init. Otherwise lead with the **2-3 highest-value next commands** (one-line reason each from what you observed), then show the full menu by category:

- **Build:** `shape`, `init`, `document`, `extract`
- **Evaluate:** `critique`, `audit`
- **Refine:** `polish`, `bolder`, `quieter`, `distill`, `harden`, `onboard`
- **Enhance:** `animate`, `colorize`, `typeset`, `layout`, `delight`, `overdrive`
- **Fix:** `clarify`, `adapt`, `optimize`

**Never auto-run a command; wait for confirmation.**

Reason over what you find in the project:

- `DESIGN.md` is missing while coherent UI code exists -> `/impeccable document` (capture the incumbent visual system).
- No critique snapshot exists yet for a real built surface -> `/impeccable critique <surface>` is a strong default.
- A recent critique report has open P0 or P1 findings -> `/impeccable polish` (use that report as its backlog).
- Dirty git files point at one UI surface -> scope `/impeccable audit` or `/impeccable polish` to those files specifically, naming them.
- Visible mechanical issues in the target markup/styles (contrast problems, gradient text, eyebrow kickers, gray-on-color, inconsistent spacing) -> point directly to the matching command (`audit`, `quieter`, `typeset`, `colorize`, `layout`).
- Otherwise group by intent (build new / improve what's there / audit & harden), tailored to the current surface and platform.

Keep it to 2-3 pointed picks with the exact command to run. The full menu stays the fallback; the recommendation is the lede.
