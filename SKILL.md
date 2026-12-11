---
name: ux-journey
description: Maps, designs, and reviews end-to-end user journeys, user flows, and service blueprints for any product or service, including web, mobile, desktop, API and developer tools, physical, and omnichannel experiences. Use when planning features or onboarding, designing or critiquing multi-step flows, diagnosing friction or drop-off, defining personas, touchpoints, and emotional curves, comparing current-state and future-state experiences, or turning UX insights into screens, states, acceptance criteria, and metrics. Not for single-screen visual changes, styling, or visual design critique that doesn't change what users do or understand.
license: MIT
argument-hint: "[gut-check | audit | feature | blueprint | ax-map] [target]"
metadata:
  author: rafael-fu2025
  version: "2.0.0"
---

# UX Journey Mapping & Experience Design

Use this skill whenever the work is about how people (or AI agents) move through an experience over time, not just how one screen looks. It applies to any domain: consumer or B2B, digital or physical, self-serve or staff-assisted. Keep it light for small visual tweaks that don't change what users do, know, or feel.

## Mode Routing

If the user specifies a mode (or their request clearly fits one), lock into that depth immediately:

- **`gut-check`**: Prose only, up to 5 journey risks with a fix for each. No table, no intake questions.
- **`audit`**: Current-state map, key findings, ranked issue log, and validation plan (`references/worked-example.md`).
- **`feature`**: Build-ready spec with Mermaid flow, state coverage, Gherkin acceptance criteria, microcopy, and PII-free analytics (`references/feature-design-example.md`).
- **`blueprint`**: Frontstage, backstage, support processes, failure/wait points, and SLAs (`references/service-blueprint.md`).
- **`ax-map`**: Agent Experience (AX) journey where an AI agent is the primary actor—covering tool discovery, auth, error messages, and retry/recovery loops.

## Core Rules

1. **Start from the person, not the product.** Before talking about screens or features, define who the actor is, what triggered them, and what "done" means to them.
2. **Never map only the happy path.** Cover first-time and returning use, empty states, slow responses, errors, interruptions, and users who give up or leave.
3. **Separate evidence from assumptions.** Tag every claim with its source (Step 2). Never present made-up quotes, statistics, or findings as research.
4. **Keep everything traceable.** Every pain point has a stage, a cause, and a source tag. Every opportunity names the pain points it fixes and the metric that would prove it worked.
5. **Use structured output.** Present journeys as a table, a stage-by-stage breakdown, or an interactive HTML deliverable (Section 5) covering Stage, User Actions, Touchpoints, Thoughts, Emotions, Pain Points, and UX/Technical Opportunities.
6. **Bridge UX to implementation.** When the work will be built, turn the journey into flows, states, requirements, acceptance criteria, and analytics events.
7. **Insight over coverage.** Stop once the question is answered.
   - For a quick question, answer in prose with at most 5 risks, and skip the journey table.
   - For larger deliverables, put the 3–5 findings that would change a decision before the map, and use the map to support them.
   - Write "Nothing notable" in a lane instead of padding it. A few well-supported pain points beat a full grid of generic ones.
   - Add blueprints, diagrams, or Gherkin only when the request needs them. Section 5 sets the depth for each type of request.
8. **Protect sensitive data.** Journey documents get shared widely.
   - Use synthetic or composite personas. Never include a real person's name, contact details, or record IDs, or any quote that could identify someone.
   - Keep health, financial, legal, counseling, and children's details to the minimum a design decision needs. Paraphrase instead of pasting from tickets, transcripts, or records.
   - Keep personal and sensitive content out of analytics events.
   - In sensitive domains, label who the document is for (for example, "Internal. Synthetic personas, no personal data."). Follow the organization's data policy, and never claim the design complies with a law or regulation.

## 1. Core Knowledge Base

### 1.1 Definition

A **user journey** is the end-to-end story of how a specific actor interacts with a product, service, or ecosystem over time to reach a goal. Unlike a single screen interaction, it covers what happens before, during, and after direct product use—including offline activity, other tools, other people, and the gaps between sessions.

### 1.2 Anatomy of a Journey

| Lane | What it captures | Quality bar |
|---|---|---|
| Actor / Persona | Goals, motivations, expertise, constraints, devices, environment, access needs | Specific enough to change a design decision; synthetic or composite, never a real individual; no demographic filler |
| Scenario & Goal | The trigger, the desired outcome, and what success looks like | Written as a job story: "When [situation], I want to [motivation], so I can [outcome]." |
| Stages / Phases | Milestones in order, from trigger to outcome | Named from the user's point of view, not the org chart, navigation, or funnel |
| Actions | What the user does, whether digital, physical, or social | Verb-first and observable, including actions outside the product |
| Touchpoints & Channels | Where each interaction happens | Includes touchpoints outside the product: search, email, SMS, docs, support, hardware, paperwork, other people |
| Thoughts & Questions | Inner monologue, doubts, information needs | First person. Short, de-identified research quotes are tagged `[Research]`; anything else is illustrative and tagged `[Assumption]` |
| Emotional Curve | How the user feels at each stage | A score (1–5) plus a reason (expectation vs. reality) |
| Pain Points & Friction | Confusion, effort, waiting, errors, risk, unmet expectations | Symptom → cause → consequence, with a severity and a source tag |
| Opportunities | Design, content, product, technical, or operational improvements | Concrete, testable, and linked to pain points |
| Backstage *(optional)* | People, systems, data, and partners behind each step | Add when moving toward a service blueprint |
| Metrics *(optional)* | Signals that show how each stage performs | Specific to the stage and measurable |

### 1.3 Key Distinctions (Never Confuse These)

| Artifact | Scope | Answers |
|---|---|---|
| **User Journey Map** | One actor, one goal, across time and channels; frontstage only | What is the experience like, and where does it break? |
| **User Flow / Task Flow** | Narrow and tactical: screens, decision points, system responses | What exact path does the user take through the interface? |
| **Customer Journey** | The full commercial lifecycle: awareness, purchase, onboarding, billing, support, renewal | How does someone become a customer and stay one? |
| **Service Blueprint** | The journey plus everything below the line of visibility: staff, systems, APIs, data, policies | What has to happen behind the scenes to deliver each step? |
| **Experience Map** | Human behavior in a domain, independent of any product | How do people do this in general? |
| **Story Map** | A backlog organized along journey activities | What do we build first, and in which release? |
| **Empathy Map** | A snapshot of one persona: says, thinks, does, feels | Who is this person right now? |

### 1.4 Journey Types

- **Current-state (as-is):** Records how things work today, based on evidence. Used to find problems.
- **Future-state (to-be):** The intended experience. Must show how each major current-state pain point gets solved.
- **Day-in-the-life:** The actor's wider routine, and where the product fits among their other tools, tasks, and people.
- **Micro-journey:** One task mapped in depth, such as resetting a password or filing a claim.
- **Multi-actor:** Several roles, such as requester, approver, admin, and support agent, shown in swimlanes with handoffs marked.
- **Lifecycle:** First use → habit → expansion → exit, churn, or return, over weeks or months.

## 2. Execution Workflow

### Step 1: Frame the Scope

Pin these down before mapping:

- Actor(s) and their context
- Scenario, trigger, and goal
- Where the journey starts and ends, including what happens before and after product use
- Journey type: current or future state, micro or lifecycle
- Success criteria for the user and for the business
- Constraints: platform, legal or regulatory, technical, operational, time
- Sensitivity: whether the journey touches health, money, legal matters, counseling, children, or other sensitive data (apply Core Rule 8 from the start)
- Available evidence: research, analytics, support tickets, reviews, existing designs, the live product, or its code

For full deliverables, if a missing answer would really change the result, ask up to three targeted questions; otherwise state your assumptions at the top and proceed. For quick gut checks, never stall on intake questions—state assumptions briefly and answer immediately.

### Step 2: Ground It in Evidence

- Prefer real inputs: interviews, usability tests, analytics funnels, session recordings, support tickets, app-store reviews, sales and customer-success notes, competitor analysis, and the product itself.
- Tag every claim with its source:
  - `[Research]`: qualitative sources such as interviews, usability tests, support tickets, and reviews
  - `[Data]`: quantitative sources such as analytics, funnels, and logs
  - `[Product]`: seen directly in the live product or its code
  - `[Assumption]`: inferred, and needs checking
- **Row-level persona grounding:** When raw interview, survey, or ticket rows are supplied, cite the supporting row/participant IDs for each persona attribute—or mark missing attributes `"no evidence"` instead of blending guesses with data.
- If there's no evidence, still produce the map, tag claims `[Assumption]`, and suggest how to test the riskiest ones (Step 9).
- When sources contain personal data, extract patterns and leave people out (Core Rule 8).

### Step 3: Define the Stages

Base 4–8 stages on the actor's goal and behavior. Adapt these starting models rather than copying them:

| Context | Example stages |
|---|---|
| General product | Trigger → Discover → Evaluate → Onboard → First value → Habitual use → Expand or exit |
| E-commerce | Need → Search/browse → Compare → Cart → Checkout → Delivery → Use → Return/support → Repurchase |
| B2B SaaS | Problem recognized → Research → Trial/demo → Setup and integration → Team rollout → Ongoing use → Renewal/expansion |
| Developer tool / API | Discover → Read docs → Get credentials → First successful call → Integrate → Debug → Ship → Maintain/upgrade |
| Agent Experience (AX / MCP / CLI) | Discover tool → Authenticate/configure → First tool call → Parse response → Handle error/rate limit → Recover or escalate |
| Service / booking | Need → Find provider → Book → Prepare → Attend/receive → Follow up → Pay/review |
| Support / recovery | Problem occurs → Self-diagnose → Seek help → Contact support → Resolution → Follow-up |
| Internal tool / workflow | Task assigned → Gather inputs → Execute → Review/approve → Hand off → Report/audit |

Note how much time passes between stages (seconds, days, or months) and what happens in those gaps: lost context, reminders, and ways back in.

### Step 4: Fill Each Lane, Stage by Stage

Fill in only what you can support. Write "Nothing notable" instead of padding (Core Rule 7).

- **Actions:** Observable verbs. Include workarounds, such as spreadsheets, screenshots, or asking a colleague.
- **Touchpoints:** Name the channel and device. Flag channel switches (mobile → desktop, email → app, chat → phone) as risky handoffs, because context often gets lost there.
- **Thoughts:** Write down the questions the experience must answer ("How long will this take?", "What happens if I cancel?", "Is this secure?", "What do I do next?"). Tag illustrative thoughts `[Assumption]`.
- **Emotions:** Use the 1–5 scale in Section 3, with a one-line reason.
- **Pain points:** Number them (P1, P2, …), write symptom → cause → consequence, and add a source tag. Example: `"Price only appears at checkout → user can't compare plans → leaves to research elsewhere [Data]."`
- **Opportunities:** Number them (O1, O2, …), point to the pain points they fix, and make them concrete: a UI pattern, copy change, flow change, system change, or policy change.
- **Handoffs (multi-actor journeys):** Number them (H1, H2, …). Note what gets passed along, who is waiting, and how the next person finds out.

### Step 5: Stress-Test Beyond the Happy Path & Check Accessibility

Read `references/checklists.md` when stress-testing a flow, checking accessibility, or auditing an existing product. At minimum, cover:

- **Unhappy paths:** First-time vs. returning use, empty states, loading/slow responses, errors and recovery, interruption and resuming, permission denied, and leaving/canceling.
- **Accessibility (WCAG 2.2 AA minimum):** Include at least one actor with an access need or situational limit, and check keyboard navigation, focus management, labels/errors, contrast, touch targets, reduced motion, reflow, and plain language at every stage.
- **Existing experience audits:** Walk through from the real trigger using Nielsen's 10 usability heuristics, logging what works well alongside issues.

### Step 6: Identify the Moments That Matter

- **Moments of truth:** First impression, first value (the "aha" moment), first failure, first payment or commitment, first time needing help, and cancellation.
- **Peak-end rule:** People judge an experience mostly by its most intense moment and its ending. Design both on purpose: confirmation, receipt, summary, and a clear next step.
- **Trust moments:** Requests for personal data, payment, permissions, or anything that can't be undone.
- **Intentional friction:** Security checks, confirmations before destructive actions, and legal consent are worth keeping. Make them clear, proportionate, and explained instead of removing them.

### Step 7: Prioritize

Rate severity by impact, frequency, and persistence. A rating of 3 or 4 needs a `[Research]`, `[Data]`, or `[Product]` source:

| Severity | Meaning | Minimum evidence |
|---|---|---|
| 4 Catastrophic | Users can't reach the goal, or are harmed (lost data, money, privacy, or safety) | Seen in research or support, shown in data, or reproduced in the product or code |
| 3 Major | Users finish only with real delay, errors, a workaround, or outside help, or they lose trust | Same as 4 |
| 2 Minor | Slows, confuses, or worries users, but they get through | Expert judgment |
| 1 Cosmetic | Noticeable, but doesn't affect completion | Expert judgment |
| 0 None | Not a problem | — |

If an issue might be a 3 or 4 but has no evidence yet, keep it out of the ranked fix list. Put it at the top of the validation plan (Step 9) as "potential 4, unverified."

Then:
- Weigh reach and business impact alongside severity.
- Rate each opportunity's impact against its effort (quick wins, big bets, small fixes, deprioritized).
- Give each top opportunity a metric that would prove it worked.
- Look for root causes: if a problem comes from policy, data quality, or slow systems, a UI fix only treats the symptom. (For operations-heavy services, read `references/service-blueprint.md`.)

### Step 8: Bridge UX to Implementation

When the journey will be built, turn each stage into specs a team can build from:

- **Flows:** Screens or routes, decision points, and system responses, drawn as a Mermaid flowchart (Section 5).
- **State coverage:** For every key screen or component: empty, loading, partial, success, error, offline, permission denied, disabled, and first use vs. returning.
- **Requirements and acceptance criteria:** Given/When/Then scenarios for the main paths and their failure paths.
- **Content:** Microcopy for buttons, CTAs, empty states (explain what belongs + next action), confirmations, and errors (what happened, why, how to fix, input preserved).
- **Feedback and speed:** Respond to input within ~0.1 s; show a progress indicator for waits >1 s; for waits >10 s, show progress/ETA and let users do something else.
- **Systems and data:** APIs, data dependencies, background jobs, notifications, third-party services, speed targets, and where each failure surfaces.
- **Instrumentation:** Analytics events for each stage (name, trigger, key properties) with zero personal or sensitive data.
- **Accessibility:** Requirements for each step (`references/checklists.md`).

When working on an existing product or codebase, inspect the actual routes, screens, components, states, API calls, and copy first. Point to specific screens or files, flag where the current build differs from the intended journey, and label proposals as proposals.

### Step 9: Validate and Iterate

Match testing to risk: usability tests (~5 participants per distinct group per round), first-click/tree tests for findability, funnel/cohort analysis, A/B tests, and diary studies. Add a row for each risky assumption and unverified potential 3 or 4, setting criteria before results arrive:

| Assumption or risk | Method | Who and how many | Confirmed if | Refuted if | Decision if refuted |
|---|---|---|---|---|---|

If the user needs a full research plan or analysis, treat that as a separate task rather than expanding the journey map.

## 3. Emotional Curve

Use one scale throughout (matching Mermaid `journey` diagrams):

| Score | State |
|---|---|
| 5 | Delighted, confident, better than expected |
| 4 | Satisfied, on track |
| 3 | Neutral or unsure |
| 2 | Frustrated, anxious, or confused |
| 1 | Blocked, angry, or about to give up |

- Every score needs a reason based on expectation vs. reality.
- Prioritize product-caused lows; for problem-caused lows (e.g., lost card, illness), focus on reassuring and resolving quickly.
- Lows in a row compound. Remove avoidable lows, and design a deliberate high point and a strong ending.

## 4. Metrics

Give each key stage at least one behavioral measure and, where possible, an attitudinal one (CSAT, CES, SUS, NPS). Record a baseline before changing anything.

| Stage type | Example metrics |
|---|---|
| Discover / evaluate | Visit-to-signup conversion, bounce rate, time to find key information |
| Onboard / setup | Completion rate, time to first value, drop-off per step |
| Core use | Task success, time on task, error rate, feature adoption, usage frequency |
| Support / recovery | Contact rate, time to resolution, self-service resolution rate, CES |
| Retention / exit | Cohort retention, churn reasons, reactivation rate |

Use Google's HEART framework (Happiness, Engagement, Adoption, Retention, Task success) with Goals → Signals → Metrics.

## 5. Output Standards

Before producing a full deliverable, read `references/worked-example.md` (for audits/current-state maps) or `references/feature-design-example.md` (for feature/module build specs). Copy their shape and restraint, not their domain, length, or numbers.

### Optional Interactive HTML Deliverable

When the user asks for a shareable or interactive HTML journey map, write the journey JSON and run `scripts/build_html.py` against `assets/journey-template.html`:

```sh
python3 scripts/build_html.py --input journey.json --output journey-map.html
```

The script validates schema fields and evidence-gating (rejecting severity 3–4 issues without `[Research]`, `[Data]`, or `[Product]`) before rendering a standalone HTML file with an SVG emotion curve and local annotation export/import.

### Match Depth to the Request

| Request | Deliver |
|---|---|
| Quick question or gut check | Prose: up to 5 journey risks, each with a fix. No table. |
| Feature design | Key findings, journey map, key flows, state coverage, acceptance criteria, microcopy, analytics |
| Experience audit | Key findings, current-state map, ranked issue log, validation plan |
| Strategy or vision | Current vs. future state, opportunity roadmap, metrics |
| Service heavy on operations or backend | Service blueprint (`references/service-blueprint.md`) |

### Full Deliverable Structure

In sensitive domains, start with a distribution label (Core Rule 8).

1. **Summary:** Actor card, scenario, scope, evidence used, and key assumptions
2. **Key findings:** The 3–5 that would change a decision, each with a severity and source
3. **Journey map:** A table, with an optional emotional-curve diagram and extra detail for stages that need it
4. **Pain point and opportunity log:** Ranked, with IDs
5. **Flows, states, acceptance criteria, and instrumentation:** Only if it will be built
6. **Metrics and validation plan:** Validation in the Step 9 format
7. **Open questions**

### Templates

**Actor Card:**
```markdown
**Actor:** [Role or synthetic persona name] — [one-line context]
**Job story:** When [situation], I want to [motivation], so I can [outcome].
**Trigger:** [What starts the journey]
**Context:** [Devices, environment, frequency, time pressure, expertise]
**Constraints and access needs:** [...]
**Success:** User — [outcome they care about] · Business — [outcome the business needs]
**Boundaries:** Starts at [...] · Ends at [...]
```

**Journey Map** (keep cells short; add `Actor` and `Handoffs` columns for multi-actor journeys):

| Stage | User Actions | Touchpoints | Thoughts & Questions | Emotion (1–5) | Pain Points | Opportunities |
|---|---|---|---|---|---|---|
| 1. [Stage] | [Verb-first actions] | [Channel / device] | "[First-person thought]" `[tag]` | 3: [reason] | P1: [symptom → cause → consequence] `[tag]` | O1 (→ P1): [concrete change] |

**Current vs. Future State:**

| Stage | Current state (P#) | Future state (O#) | Expected metric change |
|---|---|---|---|

**Pain Point & Opportunity Log:**

| ID | Stage | Pain point (symptom → cause → consequence) | Severity (0–4) | Source | Opportunity | Impact | Effort | Success metric |
|---|---|---|---|---|---|---|---|---|

**Analytics Instrumentation:**

| Event name | Trigger | Key properties (no PII) |
|---|---|---|

**Emotional Curve (Mermaid):**
```mermaid
journey
  title First-time booking
  section Discover
    Search for a provider: 3: User
    Compare options: 2: User
  section Confirm
    Receive confirmation and reminder: 5: User
```

**User Flow (Mermaid):**
```mermaid
flowchart TD
  A[Entry: link, notification, or search] --> B{Signed in?}
  B -- No --> C[Sign in, then return to original context]
  B -- Yes --> D[Review and complete details]
  C --> D
  D --> E[Submit]
  E --> F{Result}
  F -- Success --> G[Confirmation and clear next step]
  F -- Validation error --> H[Inline errors, input preserved]
  F -- System error --> I[Explain, offer retry, keep draft]
  H --> D
  I --> E
```

**Acceptance Criteria (Gherkin):**
```gherkin
Given I am a first-time user with no saved items
When I open the dashboard
Then I see an empty state explaining what items are for
And a primary action to create my first item
```

## 6. Anti-Patterns

- Maps that only show the happy path
- Stages that copy the org chart, navigation, or funnel instead of following the user's goal
- Generic ("the user") or purely demographic personas
- Mapping only screens and missing what happens outside the product: waiting, comparing, asking someone, switching tools
- Filling every cell to look complete
- Emotions without reasons, pain points without causes, and opportunities that don't link to a pain point
- Vague recommendations, such as "improve the UX" or "make it intuitive"
- Treating assumptions as findings, making up quotes or statistics, or rating a severity 3 or 4 on a hunch
- Copying identifying details from tickets, transcripts, or records into the document
- Dark patterns: forced continuity, confirmshaming, hidden costs, flows that are hard to cancel, pre-checked consent boxes (flag any you find; never recommend them)
- Ending with a map but no prioritized next steps

## 7. Quality Checklist

Before delivering, confirm:

- [ ] Actor, scenario, trigger, goal, and start/end points are explicit.
- [ ] Key findings come before the map, and each would change a decision.
- [ ] Stages follow the user and include what happens before and after product use.
- [ ] Lanes with nothing notable say so instead of being padded.
- [ ] Unhappy paths are covered: empty, loading, error, interruption, and exit.
- [ ] Channel switches and handoffs between people are identified.
- [ ] Accessibility is considered at every stage.
- [ ] Every claim has a source tag, and every invented thought is tagged `[Assumption]`.
- [ ] Every severity 3 or 4 has evidence; unverified ones are in the validation plan.
- [ ] Opportunities link back to pain points, are prioritized, and have success metrics.
- [ ] If it will be built: flows, states, acceptance criteria, and PII-free analytics events are included.
- [ ] Nothing in the document could identify a real person.
- [ ] Open questions and validation steps are listed.