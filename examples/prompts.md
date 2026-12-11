# Prompt templates

Five shapes matching the v2 modes (`audit`, `feature`, `gut-check`, `blueprint`, `ax-map`). Replace the bracketed parts.

## Two things that change the output most

- **Name the real trigger.** "From the phone ringing" beats "from the home screen." The skill maps what happens outside the product, including waiting, comparing, and asking someone.
- **Say what evidence exists**, or say "none." Otherwise assumptions and findings come back looking the same.

## 1. Audit — end-to-end current-state journey

```text
/ux-journey audit

Product: [one line]
Actor: [role] — [context, device, environment]
Job story: When [situation], I want to [motivation], so I can [outcome].
Trigger: [what starts it]
Boundaries: from [start] to [end]
Evidence I have: [interviews / analytics / support tickets / the live app at <path> / none]
Deliver: summary, key findings, journey map, ranked pain point and opportunity log,
validation plan, open questions.
```

## 2. Feature — build-ready spec for one module or flow

Use this before you build or fix something specific.

```text
/ux-journey feature

Module: [feature or flow, one line]
Actors: [who is involved, including secondary roles]
Trigger: [what starts it]
Done means: [the outcome that counts as success]
Constraints I cannot change: [platform, legal, provider, policy]

Unhappy paths to cover: [list them — invalid input, expired state, lost permission,
timeout, interruption, the user leaving]

Deliver:
1. Stage-by-stage map for this module
2. Mermaid flowchart including the failure branches
3. State coverage per screen: empty, loading, partial, success, error, permission denied
4. Given/When/Then acceptance criteria for the main path and the highest-risk failures
5. Microcopy for buttons, empty states, confirmations, and each error message
6. Analytics events per stage (name, trigger, key properties — no PII)
```

## 3. Gut check — fast prose risk scan

```text
/ux-journey gut-check where does [flow] lose people?
Give me the top 5 risks with a fix for each. Prose only, no table.
```

## 4. Blueprint — operations-heavy or backend-dependent service

```text
/ux-journey blueprint

Service: [one line]
Primary actor: [customer/user] · Staff/backstage roles: [support, ops, fulfillment, etc.]
Trigger: [what starts it]
Boundaries: from [start] to [end]
Evidence I have: [tickets / SLAs / codebase at <path> / none]
Deliver: summary, key findings, service blueprint (evidence, frontstage, backstage,
support processes, failure points F, wait points W with SLAs), and prioritized fixes.
```

## 5. AX map — Agent Experience (CLI, API, or MCP server)

```text
/ux-journey ax-map

Tool / API / MCP server: [one line]
Actor: AI coding agent ([model/client context])
Goal: [what the agent is trying to accomplish for a user]
Trigger: [user prompt that requires discovering or calling the tool]
Boundaries: from tool discovery to verified task completion (or escalation)
Evidence I have: [docs / OpenAPI / CLI help / codebase at <path> / none]
Deliver: summary, key findings, AX journey map (discovery, auth, first call, response
parsing, error/rate-limit recovery), and concrete doc/interface fixes.
```

## Optional modifiers

### Render an interactive HTML map

Append this to any `audit`, `feature`, `blueprint`, or `ax-map` prompt:

```text
Also write the structured journey JSON and run scripts/build_html.py to produce a
standalone interactive HTML map at [output-path.html].
```

### Keep the run read-only

Add this when you only want analysis and no chance of the agent writing anything:

```text
Read-only. Do not create, edit, move, or delete any file, and do not run any command that
writes: no migrations, seeders, tests, installs, and do not start the app. If you need to
confirm behaviour, read the code. Put the deliverable in your reply, not in a file.
```

### Focus on what a previous pass missed

```text
A previous pass already implemented and merged: [list what shipped]. Do not re-report
those. Map what is still unexamined: [list the areas].
```

## What the skill will not do

- Invent quotes, statistics, or research findings.
- Rate a pain point 3 or 4 without evidence.
- Pad a lane to make the table look complete.
- Produce flows, Gherkin, or a blueprint you didn't ask for.
- Recommend a dark pattern, or stay silent when it finds one.
