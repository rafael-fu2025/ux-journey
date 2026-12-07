# Worked Example: Current-State Journey Audit

Read this before producing a full deliverable. Copy its shape and restraint, not its domain, length, or numbers. Everything below is fictional.

What it shows:

- Key findings come before the map, and the map supports them.
- Lanes with nothing notable say so.
- Every claim has a source tag, and illustrative thoughts are tagged `[Assumption]`.
- Each severity 3 has evidence. A possible 4 without evidence goes into the validation plan, not the fix list.
- There are no artifacts the request didn't ask for.

---

**Request:** "Map the current journey for first-time customers booking a car service on our website, and tell us where we're losing them."

*Internal. Synthetic persona, no personal data.*

## Summary

- **Actor:** Sam (synthetic persona). A first-time customer who needs the car for work and knows little about cars.
- **Job story:** When a warning light comes on, I want to get my car checked quickly at a fair price, so I can keep commuting without worry.
- **Trigger:** A dashboard warning light.
- **Context:** Books on a phone during a work break. Has never used this garage chain.
- **Success:** User: car fixed the same day, with no surprise costs. Business: completed bookings that lead to repeat visits.
- **Boundaries:** Starts at the warning light and ends when the car is collected and paid for.
- **Evidence:** 90 days of booking-funnel analytics `[Data]`, 60 recent support tickets (paraphrased) `[Research]`, and a walkthrough of the live mobile booking flow `[Product]`. No interviews yet.
- **Key assumption:** Most first-time customers don't know what's wrong with their car `[Assumption]`.

## Key Findings

1. **An account wall is the biggest leak.** Times only appear after sign-up `[Product]`, and 41% of mobile sessions leave at the sign-up step `[Data]`. Severity 3.
2. **Costs feel out of the customer's control.** The site shows no price guide before booking `[Product]`. Extra work is approved through an unexpected phone call with no written quote, and tickets describe feeling pressured `[Research]`. This is the lowest point in the journey. Severity 3.
3. **After drop-off, customers hear nothing.** "Is my car ready?" is the most common ticket topic `[Research]`. Severity 2.

## Journey Map

| Stage | User Actions | Touchpoints | Thoughts & Questions | Emotion (1–5) | Pain Points | Opportunities |
|---|---|---|---|---|---|---|
| 1. Warning light | Notices the light; searches for nearby garages | Car dashboard; search engine on phone | "Is it safe to drive?" `[Assumption]` | 2: worried, caused by the car rather than the product | Nothing notable | Nothing notable |
| 2. Choose a garage | Compares nearby options; opens the booking site | Search results; garage page (mobile web) | "Can they fit me in this week?" `[Assumption]` | 3: options look fine | Nothing notable | Nothing notable |
| 3. Book a slot | Picks a service; hits the sign-up step; leaves or creates an account | Mobile booking flow | "Why do I need an account just to see times?" `[Assumption]` | 2: blocked by a step they didn't expect | P1, P2 | O1, O2 |
| 4. Drop off | Hands over keys; gets a paper job card | Front desk | "When will it be ready?" `[Assumption]` | 3: quick handover | Nothing notable | Nothing notable |
| 5. Wait for the repair | Gets a call asking to approve extra work; later calls to ask if the car is ready | Phone | "Do I really need this? Is that a fair price?" `[Assumption]` | 1: pushed into an on-the-spot cost decision | P3, P4 | O3, O4 |
| 6. Collect and pay | Picks up the car; pays at the desk; gets an emailed invoice | Front desk; card reader; email | "Good, it's sorted." `[Assumption]` | 4: relieved | Nothing notable | Nothing notable |

## Pain Point and Opportunity Log

| ID | Stage | Pain point (symptom → cause → consequence) | Severity | Source | Opportunity | Impact | Effort | Success metric |
|---|---|---|---|---|---|---|---|---|
| P1 | 3 | Times are hidden behind sign-up → extra work on a small screen before any value → 41% of mobile sessions leave | 3 | `[Data]` `[Product]` | O1: Show times first, allow guest booking, and offer an account after confirmation | High | Medium | Mobile booking completion |
| P3 | 5 | Extra work is approved by a surprise phone call with no written quote → no time to compare or think → customers feel pressured and lose trust | 3 | `[Research]` | O3: Text an itemized quote with a link to approve or decline; call only if there's no reply | High | Medium | Approval complaints; repeat bookings |
| P2 | 3 | No price guide before booking → customers can't judge the cost → price questions in tickets | 2 | `[Product]` `[Research]` | O2: Show a "from" price and what the check includes | Medium | Low | Price-related tickets |
| P4 | 5 | No updates after drop-off → customers don't know when to collect → status calls to the garage | 2 | `[Research]` | O4: Text updates with an estimated ready time | Medium | Low | Status calls per booking |

Quick wins: O2 and O4. Bigger changes: O1 and O3.

**Not ranked yet:** P5. A missed approval call may hold up work until the next day, so the car isn't ready when it's needed. This is a potential 4, unverified `[Assumption]`. It's inferred from how approvals work, and no tickets mention it.

## Validation Plan

| Assumption or risk | Method | Who and how many | Confirmed if | Refuted if | Decision if refuted |
|---|---|---|---|---|---|
| P5: Missed approval calls delay jobs | Review job records; interview garage managers | 3 months of records; 3 managers | More than 1 in 10 paused jobs miss same-day completion | Paused jobs rarely miss same-day completion | Drop P5; keep O3 for the trust problem |
| O1 raises mobile completion without more no-shows | A/B test on mobile booking | All mobile booking traffic, until the planned sample size is reached | Completion rises and no-shows hold steady | No-shows rise enough to cancel out the gain | Ask for a verified phone number instead of an account |

Record baselines for each success metric before shipping any change.

## Open Questions

- Can garages commit to a ready time at drop-off? This affects O4.
- Would guest booking break how garages contact customers about extra work? This affects O1 and O3.
- Is there repeat-booking data, to show whether the trust problem costs repeat business?

**Next step:** Blueprint stage 5. The approval problem starts behind the scenes, so a UI fix alone won't solve it.

*Left out on purpose: flows, Gherkin, and a full blueprint. The request was diagnostic, not a build spec.*
