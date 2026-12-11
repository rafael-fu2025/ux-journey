# Worked Example: Feature Design Spec

Read this before producing a **Feature design** deliverable. Copy its shape and restraint, not its domain, length, or numbers. Everything below is fictional.

What it shows:

- Scope, constraints, and key findings come before the map.
- Flows, state coverage, Gherkin acceptance criteria, microcopy, and analytics events stay compact and build-ready.
- Analytics events explicitly avoid personal or sensitive data.

---

**Request:** "Design the team-invite acceptance flow for our project workspace tool. Include the flow, screen states, acceptance criteria, microcopy, and analytics."

## Summary

- **Actor:** Maya (synthetic persona) — a freelance designer invited to a client's workspace for the first time.
- **Job story:** When I get a workspace invite email, I want to join the right project in under a minute, so I can review files without creating extra accounts or losing my place.
- **Trigger:** Clicking an invite link in email on desktop or mobile.
- **Constraints:** Invite links expire after 7 days; users may already have an account under a different email address.
- **Boundaries:** Starts at the invite email and ends in the target project (or a clear recovery state).
- **Evidence:** None yet for this new flow `[Assumption]`.

## Key Findings (Design Risks to Address Up Front)

1. **Email mismatch strands returning users `[Assumption]`.** People often open an invite while signed into a personal or alternate account; accepting silently under the wrong account or forcing a generic 403 breaks trust.
2. **Sign-up drops the invite context `[Assumption]`.** Redirecting new users through generic onboarding lands them in an empty workspace instead of the project they were invited to.

## Stage-by-Stage Map

| Stage | User Actions | Touchpoints | Thoughts & Questions | Emotion (1–5) | Pain Points | Opportunities |
|---|---|---|---|---|---|---|
| 1. Open invite | Clicks link in email | Email client → web browser | "Which workspace is this for?" `[Assumption]` | 3: expects quick access | Nothing notable | Show workspace name and inviter on landing |
| 2. Verify identity | Signs in, creates account, or switches account | Auth screen | "I already have an account—do I need a new one?" `[Assumption]` | 2: worried about duplicate accounts | P1: Account mismatch blocks entry `[Assumption]` | O1: Offer "Switch account" or "Accept with current account" |
| 3. Land in project | Arrives in invited project | Project workspace | "Where are the files?" `[Assumption]` | 4: ready to work | P2: Generic onboarding hides target project `[Assumption]` | O2: Deep-link directly to project with a brief welcome banner |

## User Flow

```mermaid
flowchart TD
  A[Click invite link] --> B{Link valid?}
  B -- Expired / revoked --> C[Show expired state + request new invite]
  B -- Valid --> D{Signed in?}
  D -- No --> E[Sign in or create account, preserving invite token]
  D -- Yes --> F{Email matches invite?}
  E --> F
  F -- Yes --> G[Accept invite -> deep-link to project]
  F -- No --> H[Explain mismatch: Switch account or Accept as current]
  H -- Switch --> E
  H -- Accept as current --> G
  G -- Server error --> I[Show retry state; keep token valid]
```

## State Coverage

| Screen / Component | Empty | Loading | Success | Error / Failure | Permission / Edge |
|---|---|---|---|---|---|
| Invite landing | N/A | Spinner with workspace name (`<1s` skeleton) | Shows workspace + inviter; primary CTA | Expired or revoked link: explain + "Request new invite" | Already a member: skip to project with notice |
| Account mismatch | N/A | Disables buttons while switching | Redirects to project | Network error: inline alert + Retry (token kept) | Signed into wrong org: offer Sign out & switch |

## Acceptance Criteria

```gherkin
Given I have a valid invite link for "Acme Redesign"
And I am signed in with a different email than the invite
When I open the invite link
Then I see which email was invited and which account I am signed in as
And I can either switch accounts or accept with my current account

Given I open an expired invite link
When the landing page loads
Then I see that the link expired and who invited me (by role/workspace, no raw email leak)
And I see a button to request a new invite
```

## Microcopy

- **Primary CTA:** `Join Acme Redesign`
- **Expired link:** `This invite link has expired. Ask your workspace admin for a new link, or request one below.`
- **Account mismatch:** `This invite was sent to a different email. Switch accounts to use that address, or continue with your current account.`
- **System error:** `We couldn't add you to the workspace right now. Your invite is still valid—please try again.`

## Analytics Instrumentation

| Event name | Trigger | Key properties (no PII) |
|---|---|---|
| `invite_link_opened` | Invite landing renders | `invite_status` (`valid`, `expired`, `revoked`), `is_signed_in` |
| `invite_account_mismatch_shown` | Signed-in email differs from invite | `resolution_choice` (`switch`, `accept_current`, `abandoned`) |
| `invite_accepted` | User lands in target project | `auth_path` (`existing_session`, `sign_in`, `sign_up`), `duration_ms` |
| `invite_accept_failed` | Accept API returns error | `error_code` |
