# Service Blueprint Extension

Use a service blueprint when the experience depends on staff, systems, or partners, or when a problem's root cause is behind the scenes.

## Layers

| Layer | Contents |
|---|---|
| Evidence | What the user sees or receives: screens, emails, receipts, packaging |
| User actions | What the user does at each step |
| *— line of interaction —* | |
| Frontstage | Interface responses and staff who deal with the user (agents, couriers, clinicians) |
| *— line of visibility —* | |
| Backstage | Staff and system work the user doesn't see: review queues, manual processing, fulfillment |
| *— line of internal interaction —* | |
| Support processes | Services, APIs, databases, jobs, third parties, policies |

## What to Mark

- **Failure points (`F`):** Where a system, handoff, or policy can break. Every backstage failure needs a defined state the user sees and a way to recover.
- **Wait points (`W`):** Delays with target times or SLAs.
- **Handoffs:** What gets passed along, who is waiting, and how the next person or system finds out.
- **Data ownership:** Who owns which record or state at each step.

## Output Template

| Stage | Evidence | User actions | Frontstage | Backstage | Support processes | Failure / wait points |
|---|---|---|---|---|---|---|
