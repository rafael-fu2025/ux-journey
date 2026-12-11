# ux-journey

A skill for AI coding agents that maps, designs, and reviews end-to-end user journeys — user journeys, user flows, service blueprints, and agent-experience (AX) maps — for any product or service.

It covers web, mobile, desktop, API and developer tools, physical, and omnichannel experiences. Use it when planning features or onboarding, critiquing a multi-step flow, diagnosing friction or drop-off, comparing current-state and future-state experiences, or turning UX findings into screens, states, acceptance criteria, and metrics.

It is deliberately **not** for single-screen visual changes, styling, or visual design critique that doesn't change what users do or understand.

## Why this skill exists

AI-generated journey work usually fails in the same three ways: it maps only the happy path, it presents invented findings as research, and it produces a well-formatted table nobody can act on. This skill is built to prevent those.

- **Every claim carries a source tag** — `[Research]`, `[Data]`, `[Product]` (seen in the live product or its code), or `[Assumption]`.
- **Severity is evidence-gated.** A 3 or 4 needs evidence. A suspected 4 without evidence goes into the validation plan, not the ranked fix list.
- **Insight over coverage.** "Nothing notable" is a valid cell. Lanes aren't padded, and artifacts the request didn't ask for aren't produced.
- **Unhappy paths are mandatory** — empty, loading, error, interruption, permission denied, and exit.
- **Sensitive data is protected.** Synthetic personas, no identifying details, paraphrased quotes, and a distribution label on the document.
- **It reads the real product.** On an existing codebase it maps actual routes, states, and copy, and flags where the build differs from the intended journey.

## Install

Copy or clone the folder into your agent's skills directory (keep `SKILL.md` at the root with `references/`, `assets/`, and `scripts/` beside it):

| Agent | Path |
|---|---|
| Claude Code | `~/.claude/skills/ux-journey/` (or `.claude/skills/ux-journey/` per project) |
| Codex CLI | `~/.codex/skills/ux-journey/` (or `.agents/skills/ux-journey/` per project) |
| Gemini CLI | `~/.gemini/config/skills/ux-journey/` |
| Cursor / OpenCode / Copilot | `.agents/skills/ux-journey/` (or `.opencode/skills/ux-journey/`) |
| ZCode | `~/.zcode/skills/ux-journey/` |

```sh
git clone https://github.com/rafael-fu2025/ux-journey.git ~/.claude/skills/ux-journey
```

Restart or reload the agent so it picks up the skill.

## Use

Invoke it by name (optionally passing a mode: `gut-check`, `audit`, `feature`, `blueprint`, or `ax-map`), or describe the task in plain language:

```text
/ux-journey audit the first-time onboarding for our iOS app
```

```text
/ux-journey gut-check where does our checkout lose people on mobile?
```

```text
/ux-journey feature design the team-invite flow and render an interactive HTML map
```

See [examples/prompts.md](examples/prompts.md) for prompt templates.

## What's in the box

```text
ux-journey/
├── SKILL.md                            the core skill instructions
├── .agents/plugins/marketplace.json    plugin manifest for agent marketplaces
├── assets/
│   └── journey-template.html           self-contained interactive HTML journey template
├── scripts/
│   ├── build_html.py                   validates journey JSON and renders HTML
│   └── validate_skill.py               validates SKILL.md frontmatter, links, and manifests
├── references/
│   ├── checklists.md                   unhappy-path, WCAG 2.2 AA, and heuristic review checklists
│   ├── service-blueprint.md            below-the-line layers, failure/wait points, and template
│   ├── worked-example.md               complete fictional audit deliverable
│   └── feature-design-example.md       compact fictional feature-design spec
├── examples/
│   └── prompts.md                      prompt templates
├── evals/
│   └── evals.json                      positive and negative trigger eval cases
└── tests/
    └── test_build_html.py              unit tests for JSON validation, HTML rendering, and skill checks
```

## Validation & Tests

Run the skill validator and unit tests locally (Python 3.8+ standard library only, no external dependencies):

```sh
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

## Notes

- The worked examples are entirely fictional, including their numbers. They exist to show shape and restraint, not to be quoted.
- The skill never claims a design complies with a law or regulation.
- Dark patterns are flagged, never recommended.

## License

MIT — see [LICENSE](LICENSE).
