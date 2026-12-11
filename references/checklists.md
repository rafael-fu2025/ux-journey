# Journey Checklists & Experience Review

Read this file when stress-testing unhappy paths, checking accessibility at each stage, or reviewing an existing experience.

## 1. Unhappy-Path & Edge-Case Checklist

- **Entry and context:** Arrives partway through from a deep link, shared link, notification, or search; has wrong expectations from marketing; comes back after a long gap; switches devices.
- **Data states:** Empty (first use, no results, cleared), one item, many items, too many (pagination, performance), stale or conflicting data, very long content, special characters, translations and right-to-left text.
- **System states:** Slow responses, timeouts, partial failures, server errors, rate limits, offline or weak connection, sync conflicts, outdated app or client versions.
- **Input and errors:** Validation errors, unexpected formats, duplicates, accidental or double submits, undo and redo, unsaved work.
- **Interruption and resuming:** Closes the tab or app partway through, session expires, processes that take several days, waiting on someone else.
- **Identity and access:** Signed out, wrong account, missing permissions, role changes, invitations, shared accounts, account recovery, failed verification or MFA.
- **Money and commitment:** Declined payments, surprise costs, trial ending, plan limits, refunds, downgrades, cancellation.
- **People and handoffs:** Pending approvals, support escalation, staff handoffs, several people editing at once, missed or ignored notifications.
- **Trust, safety, and privacy:** Clear consent and data use; sensitive data exposed on screen, in lock-screen notification previews, or in logs and analytics; fraud; abuse; too many notifications.
- **Leaving and coming back:** Abandonment, account deletion, data export, reactivation, win-back.
- **Human variation:** Beginners and experts, stress or distraction, low literacy, non-native speakers, assistive technology, low-end devices, slow networks.

## 2. Accessibility & Inclusion (WCAG 2.2 AA Minimum)

Build these into every stage instead of treating them as an afterthought:

- Include at least one actor with an access need (screen reader, keyboard only, low vision, motor, cognitive, or hearing) or a situational limit (one hand free, glare, noise, slow network).
- At each step, check:
  - Everything works by keyboard, with a visible focus indicator
  - Focus moves sensibly when routes, dialogs, or errors change
  - Controls have labels, and errors are tied to their fields
  - Status changes that happen in the background are announced
  - Contrast is sufficient, and color is never the only way meaning is shown
  - Touch and click targets are large enough
  - No unnecessary time limits
  - Reduced-motion settings are respected
  - Text can grow to 200%, and layouts reflow at 400% zoom
  - Language is plain, and media has captions and transcripts
- Avoid cultural assumptions in names, addresses, dates, currencies, gender fields, and imagery.

## 3. Reviewing an Existing Experience

- Walk through the journey as the persona, step by step. Start from the real trigger (an email, an ad, a search), not the home screen.
- Log each issue with its stage or screen, what happens, why it matters (the heuristic it breaks and the consequence), severity (0–4), source tag, and a recommendation.
- Use Nielsen's 10 usability heuristics as a lens:
  1. Visibility of system status
  2. Match between the system and the real world
  3. User control and freedom
  4. Consistency and standards
  5. Error prevention
  6. Recognition rather than recall
  7. Flexibility and efficiency of use
  8. Aesthetic and minimalist design
  9. Helping users recognize, diagnose, and recover from errors
  10. Help and documentation
- Note what works well too, so it survives any redesign.
