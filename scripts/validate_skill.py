#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, local file references, and JSON manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md is missing valid YAML frontmatter delimited by ---.")
    raw_yaml, body = match.groups()
    fields: dict[str, str] = {}
    for line in raw_yaml.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip().strip('"').strip("'")
    return fields, body


def validate_repo(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        return ["Missing SKILL.md at repository root."]

    try:
        fields, body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [str(exc)]

    name = fields.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(
            f"Frontmatter 'name' ({name!r}) must be 1-64 lowercase alphanumeric/hyphen chars."
        )
    if name != root.name:
        errors.append(f"Frontmatter 'name' ({name!r}) should match directory name ({root.name!r}).")

    desc = fields.get("description", "")
    if not desc or len(desc) > 1024:
        errors.append("Frontmatter 'description' must be non-empty and <= 1024 chars.")

    # Verify relative file references in SKILL.md exist on disk
    ref_pattern = re.compile(r"`((?:references|examples|scripts|assets)/[A-Za-z0-9._/-]+)`")
    for rel_path in sorted(set(ref_pattern.findall(body))):
        if not (root / rel_path).exists():
            errors.append(f"Referenced path in SKILL.md does not exist: {rel_path}")

    # Validate JSON files
    for json_rel in [".agents/plugins/marketplace.json", "evals/evals.json"]:
        json_path = root / json_rel
        if json_path.exists():
            try:
                json.loads(json_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {json_rel}: {exc}")

    return errors


def main() -> int:
    errors = validate_repo()
    if errors:
        print("Skill validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("Skill validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
