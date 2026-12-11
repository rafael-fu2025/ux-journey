# ux-journey

A skill for AI coding agents that maps, designs, and reviews end-to-end user journeys — user journeys, user flows, service blueprints, and agent-experience (AX) maps — for any product or service.

It covers web, mobile, desktop, API and developer tools, physical, and omnichannel experiences. Use it when planning features or onboarding, critiquing a multi-step flow, diagnosing friction or drop-off, comparing current-state and future-state experiences, or turning UX findings into screens, states, acceptance criteria, and metrics.

It is deliberately **not** for single-screen visual changes, styling, or visual design critique that doesn't change what users do or understand.

## Why this skill exists

AI-generated journey work usually fails in the same three ways: it maps only the happy path, it presents invented findings as research, and it produces a well-formatted table nobody can act on. This skill is built to prevent those.

- **Every claim carries a source tag** — `[Research]`, `[Data]`, `[Product]` (seen in the live product or its code), or `[Assumption]`.
- **Row-level persona grounding.** When raw interviews, surveys, or support tickets are provided, persona attributes cite their supporting rows or are marked `"no evidence"`.
- **Severity is evidence-gated.** A 3 or 4 needs evidence. A suspected 4 without evidence goes into the validation plan, not the ranked fix list.
- **Insight over coverage.** "Nothing notable" is a valid cell. Lanes aren't padded, and artifacts the request didn't ask for aren't produced.
- **Unhappy paths are mandatory** — empty, loading, error, interruption, permission denied, and exit.
- **Sensitive data is protected.** Synthetic personas, no identifying details, paraphrased quotes, PII-free analytics events, and a distribution label on the document.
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

Restart or reload the agent so it picks up the skill. Agent marketplaces can also discover the plugin via `.agents/plugins/marketplace.json`.

## Use & Modes

Invoke it by name (optionally passing a mode) or describe the task in plain language:

| Mode | Depth & Output |
|---|---|
| `gut-check` | Prose only — up to 5 journey risks with a fix for each. No table, no intake questions. |
| `audit` | Current-state map, key findings, ranked issue log, and validation plan (`references/worked-example.md`). |
| `feature` | Build-ready spec: Mermaid flow, state coverage, Gherkin acceptance criteria, microcopy, and PII-free analytics (`references/feature-design-example.md`). |
| `blueprint` | Frontstage, backstage, support processes, failure/wait points, and SLAs (`references/service-blueprint.md`). |
| `ax-map` | Agent Experience (AX) journey where an AI agent is the primary actor (tool discovery, auth, error recovery, retry loops). |

Examples:

```text
/ux-journey audit the first-time onboarding for our iOS app
```

```text
/ux-journey gut-check where does our checkout lose people on mobile?
```

```text
/ux-journey feature design the team-invite flow and render an interactive HTML map
```

```text
/ux-journey ax-map how an AI coding agent discovers, authenticates with, and recovers from rate limits on our CLI
```

See [examples/prompts.md](examples/prompts.md) for copy-paste prompt templates.

## Interactive HTML Output

Markdown is the default for quick reviews and PR/issue docs. When you want a shareable browser-ready artifact, ask for an interactive HTML map or run the builder directly:

```sh
python3 scripts/build_html.py --input journey.json --output journey-map.html
```

To check a JSON file without writing HTML:

```sh
python3 scripts/build_html.py --input journey.json --validate-only
```

`scripts/build_html.py` uses Python 3.8+ standard library only and:
- Validates required fields (`title`, `actor.name`, `stages`, emotion scores 1–5, severity 0–4) and **enforces evidence gating** (rejects severity 3–4 issues without `[Research]`, `[Data]`, or `[Product]`).
- Renders a standalone HTML file (`assets/journey-template.html`) with a sticky navigation rail, auto-plotted SVG emotional curve, journey/blueprint grid, ranked issue log, and `localStorage` reviewer notes with JSON export/import.

## What's in the box

```text
ux-journey/
├── SKILL.md                            the core skill instructions
├── .agents/plugins/marketplace.json    plugin manifest for agent marketplaces
├── .github/workflows/validate.yml      CI workflow for skill validation and unit tests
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
│   └── prompts.md                      prompt templates for all modes and HTML output
├── evals/
│   └── evals.json                      positive and negative trigger eval cases
└── tests/
    └── test_build_html.py              unit tests for JSON validation, HTML rendering, and skill checks
```

`SKILL.md` is organised as:

| Section | Contents |
|---|---|
| Mode Routing | Locks output depth immediately (`gut-check`, `audit`, `feature`, `blueprint`, `ax-map`) |
| Core Rules | The eight rules everything else follows from |
| 1. Knowledge base | Anatomy of a journey, artifact distinctions, journey types |
| 2. Execution workflow | Nine steps, from framing scope and row-level grounding to validation |
| 3. Emotional curve | The 1–5 scale and how to use it |
| 4. Metrics | Behavioural and attitudinal measures, HEART |
| 5. Output standards | Interactive HTML builder, depth matrix, deliverable structure, templates |
| 6–7 | Anti-patterns and pre-delivery quality checklist |

## How a run works

1. **Frame the scope** — actor, trigger, goal, boundaries, constraints, sensitivity, available evidence (quick `gut-check` runs skip intake questions and answer immediately).
2. **Ground it in evidence** — tag every claim (`[Research]`, `[Data]`, `[Product]`, `[Assumption]`); cite supporting rows for personas or mark `"no evidence"`.
3. **Define the stages** — 4–8 stages named from the actor's point of view (including AX/MCP/CLI stages when the actor is an AI agent).
4. **Fill the lanes** — actions, touchpoints, thoughts, emotion, pain points, opportunities, and handoffs.
5. **Stress-test & check accessibility** — walk `references/checklists.md` for unhappy paths, WCAG 2.2 AA checks, and Nielsen's 10 heuristics.
6. **Find the moments that matter** — first value, first failure, peak-end, trust moments, and intentional friction.
7. **Prioritize** — evidence-gated severity, impact vs. effort, one metric per opportunity, and `references/service-blueprint.md` when root causes live backstage.
8. **Bridge to implementation** — Mermaid flows, state coverage, Gherkin acceptance criteria, microcopy, and PII-free analytics events.
9. **Validate** — a plan with confirmed-if, refuted-if, and decision-if-refuted for each risky assumption or unverified high-severity risk.

Deliverables come out in this order: summary → key findings → journey map → ranked pain point and opportunity log → (flows/states/criteria/analytics if building) → validation plan → open questions.

## Validation & Tests

Run the skill validator and unit tests locally (Python 3.8+ standard library only, no external dependencies):

```sh
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

These checks also run automatically on push and pull requests via `.github/workflows/validate.yml`.

## Notes

- The worked examples are entirely fictional, including their numbers. They exist to show shape and restraint, not to be quoted.
- The skill never claims a design complies with a law or regulation.
- Dark patterns are flagged, never recommended.

## License

MIT — see [LICENSE](LICENSE).
