# Reviewer result contract

One strict JSON artifact per review axis. The validator is the authority for PASS/FAIL; prose output is never accepted in its place.

## Schema

The top level has exactly two fields:

```json
{
  "verdict": "FAIL",
  "findings": [
    {
      "file": "src/app.py",
      "line": 17,
      "quote": "x = eval(user_input)",
      "standard": "Untrusted input must never reach dynamic code execution",
      "reason": "Untrusted input reaches eval"
    }
  ]
}
```

- `verdict` is `"PASS"` or `"FAIL"`.
- `findings` is an array. `PASS` requires an empty array; `FAIL` requires at least one finding.
- Each finding has exactly these fields:
  - `file`: repo-relative path to the offending file (non-empty string).
  - `line`: positive integer line number of the cited quote (booleans, strings, floats, and values below 1 are invalid).
  - `quote`: verbatim offending code or hunk text (non-empty string).
  - `standard`: verbatim standard or spec line violated (non-empty string).
  - `reason`: concise, actionable explanation of why the quote violates the standard or spec (non-empty string).
- Unknown fields, missing fields, duplicate keys, non-standard JSON constants, whitespace-only strings, and malformed JSON are invalid.

The saved result JSON is the evidence artifact. Its path is assigned by the orchestrator, so the schema carries no artifact-path field.

## CLI

Run with Python 3 standard library; there is nothing to install. `<skill-dir>` is the installed directory containing `skill://code-review/SKILL.md` (for example `~/.agents/skills/code-review`).

```bash
python <skill-dir>/scripts/review_result.py <artifact.json>
python <skill-dir>/scripts/review_result.py -   # read JSON from stdin
```

Output and exit codes:

| Exit | Meaning | Stdout |
|---|---|---|
| `0` | Valid clean result | Exactly `PASS\n` as UTF-8 bytes |
| `1` | Valid result with findings | Compact `FAIL` findings, citations preserved, LF line endings |
| `2` | Invalid input, unreadable/missing artifact, schema violation, usage error, or internal failure | Empty; diagnostic on stderr |

A `FAIL` result renders as:

```text
FAIL
- src/app.py:17: "Untrusted input reaches eval"
  quote: "x = eval(user_input)"
  standard: "Untrusted input must never reach dynamic code execution"
```

Each finding emits `file:line`, reason, offending quote, and standard/spec quote in order. Text values are JSON-quoted so multiline citations stay exact and unambiguous.

## Reviewer protocol

The orchestrator assigns a unique artifact path outside the tracked tree before dispatch (for example under a temporary directory or a gitignored build directory).

1. Write the strict result JSON to the assigned artifact. A read-only reviewer with `bash` but no write tool can use a quoted heredoc or a short Python command; never edit tracked files.
2. Run the validator on the artifact.
3. If exit `2`, fix the JSON and run it again. Never replace an invalid result with hand-written `PASS`.
4. Return only the validator's stdout to the orchestrator. The artifact stays in place as the detailed evidence.

With bash and no write tool:

```bash
cat > "$artifact" <<'JSON'
{"verdict":"PASS","findings":[]}
JSON
python <skill-dir>/scripts/review_result.py "$artifact"
```

## Orchestrator protocol

Before aggregation, run the validator yourself on every axis artifact and use its stdout as that axis result. Only exits `0` and `1` are valid results. Exit `2`, a missing or unreadable artifact, empty output, or an unavailable validator is a review-infrastructure failure: fail closed, do not aggregate, never treat it as `PASS`, and repair/re-dispatch or report the block.

Keep one artifact per axis. Do not merge axes or accept a hand-written `PASS` as a substitute for a validated artifact.

## Adapters without filesystem artifacts

If a reviewer tool adapter cannot write a filesystem artifact at all, it must return the raw strict JSON object instead of `PASS` or compact prose. The orchestrator validates that JSON through stdin (`review_result.py -`) and saves it to the assigned artifact path before aggregation. If the adapter cannot return strict JSON either, the axis is blocked; never fabricate validation or treat missing output as `PASS`.
