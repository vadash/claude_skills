#!/usr/bin/env python3
"""Validate a code-review axis result and render its compact verdict."""

from __future__ import annotations

import json
import sys
from pathlib import Path

RESULT_FIELDS = frozenset({"verdict", "findings"})
FINDING_FIELDS = frozenset({"file", "line", "quote", "standard", "reason"})


class ValidationError(ValueError):
    pass


def _reject_constant(value: str) -> None:
    raise ValidationError(f"non-standard JSON constant: {value}")


def _reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError(f"duplicate key: {key}")
        result[key] = value
    return result


def _load(source: str) -> object:
    if source == "-":
        text = sys.stdin.read()
    else:
        text = Path(source).read_text(encoding="utf-8")
    return json.loads(
        text,
        parse_constant=_reject_constant,
        object_pairs_hook=_reject_duplicate_keys,
    )


def _check_keys(obj: dict[str, object], expected: frozenset[str], where: str) -> None:
    unknown = sorted(set(obj) - expected)
    missing = sorted(expected - set(obj))
    if unknown:
        raise ValidationError(f"{where} has unknown field(s): {', '.join(unknown)}")
    if missing:
        raise ValidationError(f"{where} is missing field(s): {', '.join(missing)}")


def _check_text(value: object, where: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{where} must be a non-empty string")


def validate(data: object) -> dict[str, object]:
    if not isinstance(data, dict):
        raise ValidationError("result must be a JSON object")
    _check_keys(data, RESULT_FIELDS, "result")

    verdict = data["verdict"]
    if not isinstance(verdict, str) or verdict not in ("PASS", "FAIL"):
        raise ValidationError('verdict must be "PASS" or "FAIL"')

    findings = data["findings"]
    if not isinstance(findings, list):
        raise ValidationError("findings must be an array")

    if verdict == "PASS" and findings:
        raise ValidationError("PASS result must have no findings")
    if verdict == "FAIL" and not findings:
        raise ValidationError("FAIL result must have at least one finding")

    for index, finding in enumerate(findings):
        where = f"findings[{index}]"
        if not isinstance(finding, dict):
            raise ValidationError(f"{where} must be an object")
        _check_keys(finding, FINDING_FIELDS, where)
        for field in ("file", "quote", "standard", "reason"):
            _check_text(finding[field], f"{where}.{field}")
        line = finding["line"]
        if type(line) is not int or line < 1:
            raise ValidationError(f"{where}.line must be a positive integer")

    return data


def render(result: dict[str, object]) -> str:
    if result["verdict"] == "PASS":
        return "PASS\n"
    lines = ["FAIL"]
    for finding in result["findings"]:
        lines.append(
            f"- {finding['file']}:{finding['line']}: "
            f"{json.dumps(finding['reason'], ensure_ascii=False)}"
        )
        lines.append(f"  quote: {json.dumps(finding['quote'], ensure_ascii=False)}")
        lines.append(f"  standard: {json.dumps(finding['standard'], ensure_ascii=False)}")
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: review_result.py <result.json|->", file=sys.stderr)
        return 2
    try:
        result = validate(_load(argv[1]))
        output = render(result)
        # Write UTF-8 bytes so PASS is exactly "PASS\n" on every platform.
        sys.stdout.buffer.write(output.encode("utf-8"))
        return 0 if result["verdict"] == "PASS" else 1
    except Exception as exc:
        # Exit 2 for every failure so a crash cannot look like PASS (0) or FAIL (1).
        print(f"invalid review result: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
