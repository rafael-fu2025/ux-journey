# ux-journey

A skill for AI coding agents that maps, designs, and reviews end-to-end user journeys — user journeys, user flows, and service blueprints — for any product or service.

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

Copy the folder into your agent's skills directory:

| Agent | Path |
|---|---|
| ZCode | `~/.zcode/skills/ux-journey/` |
| Gemini CLI | `~/.gemini/config/skills/ux-journey/` |

Or clone it directly:

```sh
git clone https://github.com/rafael-fu2025/ux-journey.git ~/.zcode/skills/ux-journey
```

Restart or reload the agent so it picks up the skill. Keep the folder shape intact — `SKILL.md` at the root, `references/` beside it.

## Use

Invoke it by name, or just describe the task in words:

```text
/ux-journey map the first-time onboarding for our iOS app
```

```text
/ux-journey quick gut check: where does our checkout lose people on mobile?
```

A quick question gets prose — up to five risks, each with a fix, and no table. A feature design gets the full treatment. See [examples/prompts.md](examples/prompts.md) for prompt templates.

## What's in the box

```text
ux-journey/
├── SKILL.md                            the core skill instructions
├── references/
│   ├── checklists.md                   unhappy-path, WCAG 2.2 AA, and heuristic review checklists
│   ├── service-blueprint.md            below-the-line layers, failure/wait points, and template
│   ├── worked-example.md               complete fictional audit deliverable
│   └── feature-design-example.md       compact fictional feature-design spec
└── examples/
    └── prompts.md                      prompt templates
```

`SKILL.md` is organised as:

| Section | Contents |
|---|---|
| Core Rules | The eight rules everything else follows from |
| 1. Knowledge base | Anatomy of a journey, artifact distinctions, journey types |
| 2. Execution workflow | Nine steps, from framing scope to validation |
| 3. Emotional curve | The 1–5 scale and how to use it |
| 4. Metrics | Behavioural and attitudinal measures, HEART |
| 5. Output standards | Depth by request type, deliverable structure, templates |
| 6–7 | Anti-patterns and pre-delivery quality checklist |

## How a run works

1. **Frame the scope** — actor, trigger, goal, boundaries, constraints, sensitivity, available evidence.
2. **Ground it in evidence** — tag every claim; say what's missing instead of inventing it.
3. **Define the stages** — 4–8, named from the user's point of view, not the org chart or the funnel.
4. **Fill the lanes** — actions, touchpoints, thoughts, emotion, pain points, opportunities.
5. **Stress-test** — walk the unhappy-path and accessibility checklists (`references/checklists.md`).
6. **Find the moments that matter** — first value, first failure, peak-end, trust, intentional friction.
7. **Prioritize** — severity with evidence, impact against effort, one metric per opportunity.
8. **Bridge to implementation** — flows, state coverage, acceptance criteria, microcopy, instrumentation.
9. **Validate** — a plan with confirmed-if, refuted-if, and decision-if-refuted for each risk.

Deliverables come out in this order: summary → key findings → journey map → ranked pain point and opportunity log → (flows/states/criteria if building) → validation plan → open questions.

## Notes

- The worked examples are entirely fictional, including their numbers. They exist to show shape and restraint, not to be quoted.
- The skill never claims a design complies with a law or regulation.
- Dark patterns are flagged, never recommended.

## License

MIT — see [LICENSE](LICENSE).
