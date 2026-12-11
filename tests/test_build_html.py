import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_html  # noqa: E402
import validate_skill  # noqa: E402


VALID_JOURNEY = {
    "title": "Mobile Checkout Audit",
    "journey_type": "Current-state",
    "distribution_label": "Internal. Synthetic personas, no personal data.",
    "actor": {
        "name": "Sam (synthetic)",
        "context": "First-time mobile shopper on a slow connection",
    },
    "job_story": "When I need a gift quickly, I want to check out on my phone without forced sign-up.",
    "trigger": "Taps product link from search",
    "boundaries": "Search result to order confirmation",
    "success": "User: order placed in under 2 minutes. Business: completed checkout.",
    "evidence": "90-day funnel [Data] and live mobile flow [Product]",
    "key_findings": [
        {
            "title": "Forced account wall",
            "detail": "41% of mobile sessions drop at sign-up.",
            "source": "[Data]",
            "severity": 3,
        }
    ],
    "stages": [
        {
            "name": "1. Cart",
            "actions": "Reviews items",
            "touchpoints": "Mobile web",
            "thoughts": "\"Is shipping free?\" [Assumption]",
            "emotion_score": 3,
            "emotion_reason": "Neutral, expects standard checkout",
            "pain_points": "Nothing notable",
            "opportunities": "Nothing notable",
        },
        {
            "name": "2. Checkout",
            "actions": "Hits account wall",
            "touchpoints": "Mobile web",
            "thoughts": "\"Why do I need an account?\" [Assumption]",
            "emotion_score": 2,
            "emotion_reason": "Blocked by unexpected sign-up",
            "pain_points": "P1: Forced sign-up -> 41% drop-off [Data]",
            "opportunities": "O1 (P1): Add guest checkout",
        },
    ],
    "issues": [
        {
            "id": "P1",
            "stage": "2. Checkout",
            "pain_point": "Forced sign-up -> extra steps -> 41% drop-off",
            "severity": 3,
            "source": "[Data]",
            "opportunity": "O1: Offer guest checkout",
            "impact": "High",
            "effort": "Medium",
            "metric": "Mobile checkout completion",
        }
    ],
}


class TestBuildHtmlAndSkill(unittest.TestCase):
    def test_valid_journey_passes_and_renders_html(self):
        errors = build_html.validate_journey(VALID_JOURNEY)
        self.assertEqual(errors, [])
        rendered = build_html.build_html(VALID_JOURNEY)
        self.assertIn("<title>Mobile Checkout Audit</title>", rendered)
        self.assertIn("Sam (synthetic)", rendered)
        self.assertIn('<script type="application/json" id="journey-data">', rendered)

    def test_severity_3_without_evidence_fails(self):
        bad = json.loads(json.dumps(VALID_JOURNEY))
        bad["issues"][0]["source"] = "[Assumption]"
        errors = build_html.validate_journey(bad)
        self.assertTrue(any("without evidence" in e for e in errors))

    def test_script_tag_is_escaped_in_json_output(self):
        xss = json.loads(json.dumps(VALID_JOURNEY))
        xss["actor"]["context"] = "</script><script>alert(1)</script>"
        rendered = build_html.build_html(xss)
        self.assertNotIn("</script><script>alert(1)", rendered)
        self.assertIn("<\\/script>", rendered)

    def test_cli_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            in_path = Path(tmp) / "journey.json"
            out_path = Path(tmp) / "journey.html"
            in_path.write_text(json.dumps(VALID_JOURNEY), encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "build_html.py"),
                    "--input",
                    str(in_path),
                    "--output",
                    str(out_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(out_path.is_file())

    def test_skill_validator_passes(self):
        errors = validate_skill.validate_repo(ROOT)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
