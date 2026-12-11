#!/usr/bin/env python3
"""Validate journey JSON and build a self-contained HTML journey map."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any

VALID_SOURCES = {"[Research]", "[Data]", "[Product]", "[Assumption]"}
EVIDENCE_SOURCES = {"[Research]", "[Data]", "[Product]"}
DEFAULT_TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "journey-template.html"


def validate_journey(data: Any) -> list[str]:
    """Return a list of schema and evidence-gating errors."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root JSON value must be an object."]

    if not isinstance(data.get("title"), str) or not data["title"].strip():
        errors.append("Missing or empty 'title' string.")

    actor = data.get("actor")
    if not isinstance(actor, dict) or not str(actor.get("name", "")).strip():
        errors.append("Missing 'actor.name' string.")

    stages = data.get("stages")
    if not isinstance(stages, list) or len(stages) == 0:
        errors.append("'stages' must be a non-empty list.")
    else:
        for idx, stage in enumerate(stages, start=1):
            if not isinstance(stage, dict):
                errors.append(f"Stage {idx} must be an object.")
                continue
            if not str(stage.get("name", "")).strip():
                errors.append(f"Stage {idx} is missing 'name'.")
            score = stage.get("emotion_score")
            if score is not None:
                if not isinstance(score, (int, float)) or not (1 <= score <= 5):
                    errors.append(f"Stage {idx} 'emotion_score' must be between 1 and 5.")

    issues = data.get("issues", [])
    if not isinstance(issues, list):
        errors.append("'issues' must be a list when provided.")
    else:
        for idx, issue in enumerate(issues, start=1):
            if not isinstance(issue, dict):
                errors.append(f"Issue {idx} must be an object.")
                continue
            sev = issue.get("severity")
            if not isinstance(sev, int) or not (0 <= sev <= 4):
                errors.append(f"Issue {idx} 'severity' must be an integer from 0 to 4.")
                continue
            source = str(issue.get("source", "")).strip()
            if not any(tag in source for tag in VALID_SOURCES):
                errors.append(
                    f"Issue {idx} 'source' must include one of {sorted(VALID_SOURCES)}."
                )
            elif sev >= 3 and not any(tag in source for tag in EVIDENCE_SOURCES):
                errors.append(
                    f"Issue {idx} has severity {sev} without evidence "
                    f"({sorted(EVIDENCE_SOURCES)}); move to validation plan instead."
                )

    return errors


def build_html(data: dict[str, Any], template_path: Path = DEFAULT_TEMPLATE) -> str:
    """Inject validated journey JSON safely into the HTML template."""
    template = template_path.read_text(encoding="utf-8")
    data_marker = '<script type="application/json" id="journey-data">\n    {}\n  </script>'
    if data_marker not in template:
        raise ValueError("Template is missing the expected #journey-data placeholder.")

    safe_json = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    title_escaped = html.escape(str(data.get("title", "UX Journey Map")))

    rendered = template.replace("<title>UX Journey Map</title>", f"<title>{title_escaped}</title>", 1)
    rendered = rendered.replace(
        data_marker,
        f'<script type="application/json" id="journey-data">\n{safe_json}\n  </script>',
        1,
    )
    return rendered


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate journey JSON and render HTML.")
    parser.add_argument("--input", required=True, type=Path, help="Path to journey JSON file.")
    parser.add_argument("--output", type=Path, help="Path to write rendered HTML.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE, help="HTML template path.")
    parser.add_argument("--validate-only", action="store_true", help="Only validate JSON.")
    args = parser.parse_args(argv)

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error reading JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate_journey(data)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    if args.validate_only:
        print("Validation passed.")
        return 0

    if not args.output:
        print("Error: --output is required unless --validate-only is set.", file=sys.stderr)
        return 1

    rendered = build_html(data, args.template)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(f"Built {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
