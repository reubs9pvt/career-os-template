# Wins log

The canonical ledger of achievements. Every CV, promotion case and interview story is built from these cards.

## Card format

```
## <period>: <short title>
- ID: <EMPLOYER-NNN>
- Role: <job title, employer>
- What: <what I did, one or two lines. Say which parts were my call>
- Outcome: <measurable result, or the decision it drove. TODO if unknown>
- Evidence: <source by type: "sent email, March 2026", "tracker item", "customer feedback">
- Skills: [tag, tag]
- Visibility: <who saw it: team / leadership / customer>
- Claim check: <anything not yet verified, or "none">
```

## How to use this ledger

- **Stable IDs.** Each card has an ID that never changes (`ACME-001`, `ACME-002` for one employer; a different prefix per employer). Skills, application notes and stories refer to cards by ID.
- **Small, self-contained cards**, usually 80 to 160 words: role and period, personal contribution, method, outcome or decision, source, skills and what needs confirming. Leave unsupported results as `TODO`.
- **Mark the basis of every number.** A figure goes on a submitted CV only once its basis is stated (what was measured, on what, before and after). Separate source documents, user-confirmed facts and independently checked metrics.
- **Selective retrieval.** For an application, read `profile.md` and `experience.md` first, then only the 3 to 6 most relevant cards.
- **Routine work is not a win.** Regular tools and habits go in `skills.md` as familiarity.
- **Confidentiality.** No client names under NDA, colleague names, internal document titles or deal values. Refer to people by role and organisations by type.

---

## Example (delete once you have real cards)

## 2026-01 to 2026-03: Rebuilt the weekly operations report
- ID: EXAMPLE-001
- Role: Senior Analyst, Example Co
- What: Proposed replacing a manually assembled spreadsheet with an automated dashboard; agreed the metrics with the operations lead and built it with one engineer.
- Outcome: Report preparation time fell from about a day to under an hour per week (my own before-and-after estimate over four weeks).
- Evidence: team chat thread, March 2026; dashboard in use by the operations team.
- Skills: [analytics, stakeholder-management, automation]
- Visibility: operations leadership
- Claim check: time saving is my estimate, not a logged measurement.
