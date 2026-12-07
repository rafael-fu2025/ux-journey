# Prompt templates

Three shapes, depending on how much you want back. Replace the bracketed parts.

## Two things that change the output most

- **Name the real trigger.** "From the phone ringing" beats "from the home screen." The skill maps what happens outside the product, including waiting, comparing, and asking someone.
- **Say what evidence exists**, or say "none." Otherwise assumptions and findings come back looking the same.

## 1. General — end-to-end journey

```text
Use the ux-journey skill.

Product: [one line]
Actor: [role] — [context, device, environment]
Job story: When [situation], I want to [motivation], so I can [outcome].
Trigger: [what starts it]
Boundaries: from [start] to [end]
Journey type: current-state
Evidence I have: [interviews / analytics / support tickets / the live app at <path> / none]
Deliver: summary, key findings, journey map, ranked pain point and opportunity log,
validation plan, open questions.
```

## 2. Module — one feature or flow

This is the one to use before you build or fix something specific.

```text
Use the ux-journey skill for this module only.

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
6. Analytics events per stage (name, trigger, properties)
```

## 3. Quick gut check

```text
/ux-journey quick gut check, prose only, no table: where does [flow] lose people?
Give me the top 5 risks with a fix for each.
```

## Optional: keep the run read-only

Add this when you only want analysis and no chance of the agent writing anything:

```text
Read-only. Do not create, edit, move, or delete any file, and do not run any command that
writes: no migrations, seeders, tests, installs, and do not start the app. If you need to
confirm behaviour, read the code. Put the deliverable in your reply, not in a file.
```

## Optional: focus on what a previous pass missed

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
