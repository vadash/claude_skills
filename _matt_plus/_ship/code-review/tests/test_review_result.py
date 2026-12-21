import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "review_result.py"


def valid_finding(**overrides):
    finding = {
        "file": "src/app.py",
        "line": 17,
        "quote": "x = eval(user_input)",
        "standard": "Untrusted input must never reach dynamic code execution",
        "reason": "Untrusted input reaches eval",
    }
    finding.update(overrides)
    return finding


class ReviewResultCliTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def run_cli(self, args, input_text=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            input=input_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def run_cli_raw(self, args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
        )

    def run_artifact(self, payload, name="result.json"):
        path = self.tmp / name
        path.write_text(json.dumps(payload), encoding="utf-8")
        return self.run_cli([str(path)])

    def run_text(self, text, use_stdin=False):
        if use_stdin:
            return self.run_cli(["-"], input_text=text)
        path = self.tmp / "result.json"
        path.write_text(text, encoding="utf-8")
        return self.run_cli([str(path)])

    def assert_invalid(self, result):
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertNotEqual(result.stderr.strip(), "")

    def test_clean_artifact_renders_exactly_pass(self):
        path = self.tmp / "result.json"
        path.write_text(json.dumps({"verdict": "PASS", "findings": []}), encoding="utf-8")
        result = self.run_cli_raw([str(path)])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"PASS\n")
        self.assertEqual(result.stderr, b"")

    def test_fail_artifact_renders_compact_cited_findings(self):
        result = self.run_artifact(
            {
                "verdict": "FAIL",
                "findings": [
                    valid_finding(),
                    valid_finding(
                        file="src/names.py",
                        line=3,
                        quote="def f():",
                        standard="Names must describe behavior",
                        reason="Name f does not describe behavior",
                    ),
                ],
            }
        )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(
            result.stdout,
            "FAIL\n"
            '- src/app.py:17: "Untrusted input reaches eval"\n'
            '  quote: "x = eval(user_input)"\n'
            '  standard: "Untrusted input must never reach dynamic code execution"\n'
            '- src/names.py:3: "Name f does not describe behavior"\n'
            '  quote: "def f():"\n'
            '  standard: "Names must describe behavior"\n',
        )
        self.assertEqual(result.stderr, "")

    def test_fail_rendering_preserves_multiline_citations(self):
        result = self.run_artifact(
            {
                "verdict": "FAIL",
                "findings": [
                    valid_finding(
                        quote="first line\nsecond line",
                        standard='Rule "A"\nRule B',
                    )
                ],
            }
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn('  quote: "first line\\nsecond line"\n', result.stdout)
        self.assertIn('  standard: "Rule \\"A\\"\\nRule B"\n', result.stdout)

    def test_stdin_input_supported(self):
        result = self.run_text(
            json.dumps({"verdict": "PASS", "findings": []}), use_stdin=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "PASS\n")

    def test_malformed_json_fails_closed(self):
        self.assert_invalid(self.run_text("{not json"))

    def test_duplicate_keys_and_nonstandard_constants_fail_closed(self):
        duplicate = '{"verdict":"PASS","verdict":"PASS","findings":[]}'
        constant = '{"verdict":"PASS","findings":NaN}'
        self.assert_invalid(self.run_text(duplicate))
        self.assert_invalid(self.run_text(constant))

    def test_inconsistent_verdict_and_findings_fail_closed(self):
        cases = {
            "pass with findings": {
                "verdict": "PASS",
                "findings": [valid_finding()],
            },
            "fail without findings": {"verdict": "FAIL", "findings": []},
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assert_invalid(self.run_artifact(payload))

    def test_schema_violations_fail_closed(self):
        cases = {
            "result not object": [],
            "unknown top-level field": {
                "verdict": "PASS",
                "findings": [],
                "extra": True,
            },
            "missing findings": {"verdict": "PASS"},
            "findings not array": {"verdict": "PASS", "findings": {}},
            "bad verdict": {"verdict": "pass", "findings": []},
            "finding not object": {"verdict": "FAIL", "findings": ["bad"]},
            "unknown finding field": {
                "verdict": "FAIL",
                "findings": [valid_finding(extra="x")],
            },
            "missing finding field": {
                "verdict": "FAIL",
                "findings": [{k: v for k, v in valid_finding().items() if k != "quote"}],
            },
            "empty file": {
                "verdict": "FAIL",
                "findings": [valid_finding(file="  ")],
            },
            "empty quote": {
                "verdict": "FAIL",
                "findings": [valid_finding(quote="")],
            },
            "empty standard": {
                "verdict": "FAIL",
                "findings": [valid_finding(standard=" ")],
            },
            "empty reason": {
                "verdict": "FAIL",
                "findings": [valid_finding(reason="")],
            },
            "zero line": {"verdict": "FAIL", "findings": [valid_finding(line=0)]},
            "negative line": {
                "verdict": "FAIL",
                "findings": [valid_finding(line=-4)],
            },
            "bool line": {
                "verdict": "FAIL",
                "findings": [valid_finding(line=True)],
            },
            "string line": {
                "verdict": "FAIL",
                "findings": [valid_finding(line="17")],
            },
            "float line": {
                "verdict": "FAIL",
                "findings": [valid_finding(line=17.0)],
            },
        }
        for name, payload in cases.items():
            with self.subTest(name):
                self.assert_invalid(self.run_artifact(payload))

    def test_missing_artifact_and_usage_errors_fail_closed(self):
        self.assert_invalid(self.run_cli([str(self.tmp / "missing.json")]))
        self.assert_invalid(self.run_cli([]))
        self.assert_invalid(self.run_cli(["one.json", "two.json"]))


if __name__ == "__main__":
    unittest.main()
