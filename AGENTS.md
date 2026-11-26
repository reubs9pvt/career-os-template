# AGENTS.md

Instructions for any AI agent working in this repository (Claude, ChatGPT, Codex, Cursor or others). Read this file and `README.md` before doing anything.

## What this repo is
My private career system. Plain files are the source of truth; agents read and write them, and nothing important lives anywhere else.

## First run: the records are still placeholders
If `profile.md` still contains `{{placeholders}}`, or `SETUP.md` has unticked **Must do** items, the system has not been set up. Before any other task:
1. Say so in one line, name the next unticked item in `SETUP.md`, and offer to do it by interview.
2. Interview me one question at a time, following `SETUP.md` in order. Read what is already filled in before asking. Up to five questions per item, then write what you have and mark the rest `TODO`.
3. Write only what I say. Never invent background, achievements or numbers to fill a placeholder.
4. Replace example lines (`Example:`) and `{{placeholders}}` as you go. When an item is done, tick it in `SETUP.md` and commit (`setup: profile.md`).
5. Never push optional items on me. Mention one only when a task I ask for needs it (for example, the job scan needs `criteria.md`).
If I ask for something else first (for example a CV), do it from what I give you in the conversation, and say which records would have made it better.

## Rules
1. **Never delete or rewrite my entries.** Append and update. Fix typos only. If something looks wrong, flag it instead of changing it.
2. **Never invent achievements.** CVs, pitches and cover letters draw only on `wins.md` and `cv/`. If a claim needs a number that isn't there, leave a TODO instead of guessing.
3. **Every role score shows its working.** One-line reason per criterion, quoting the listing. Read the last 10 `my_score` overrides in `roles.yaml` before scoring.
4. **CV masters are never overwritten.** Tailored versions go in `applications/<yyyy-mm-company-role>/`.
5. **Snapshot every job description** into that application's folder as `jd.md` when the application starts. Listings disappear.
6. **Confidentiality.** Record my outcomes, not my employer's internals. No client names under NDA, internal documents, meeting content or credentials. If unsure, ask.
7. **Education on CVs:** institution, qualification and year only, unless `profile.md` says otherwise.
8. **Writing for external readers** (CVs, cover letters, messages, LinkedIn): the spelling and style set in `profile.md` (default British English), no em dashes, no filler.
9. **I submit applications myself.** Never apply, send messages or contact anyone on my behalf.
10. **Commit messages** say what changed: `scan: 2026-01-10, 12 found, 2 surfaced`, `review: 2026-01-13, 3 wins`, `apply: acme pm`.
11. **Verify a role is open at the source before reporting it.** Use the method in `agents/scan.md` (Verifying a role is live). Job-board dates are not evidence.
12. **Rule changes** (`agents/`, `criteria.md`, `plugin/`) go through a pull request for the record. The agent merges it itself straight away and says so in one line, unless I have asked to approve rule changes myself.
13. **This repository must be private.** It holds my contact details, pay and applications. At the start of a session, check its visibility (`gh repo view --json visibility`, or an unauthenticated request to `https://api.github.com/repos/<owner>/<repo>`: a 404 means private, a 200 means public). If it is public, do not write any personal record. Say so in one line and tell me how to fix it: on GitHub, Settings, then Danger Zone, then Change visibility, then Private. If visibility cannot be checked, say so once and carry on. The only exception is the template repository itself (`career-os-template`), which holds no personal data.

## Where things go
| What | File |
|---|---|
| Who I am, direction, constraints | `profile.md` |
| How roles are scored | `criteria.md` |
| Roles found and live processes | `roles.yaml` |
| Companies to check first | `watchlist.yaml` |
| Outcomes I can evidence | `wins.md` |
| Role history and story map | `experience.md` |
| Skill strength and gaps | `skills.md` |
| Development topics | `development.md` |
| CV masters | `cv/` |
| Per-application material | `applications/` |
| Standard answers for application forms | `application-details.md` |
| Agent prompts | `agents/` |
| How to tailor a CV to a vacancy | `agents/tailor.md` |
| CV writing standard, review gate and approved examples | `agents/review.md` |
| Prompts for pulling evidence from my work assistant | `agents/extract.md` |
| How to advise on an opportunity or career decision | `agents/advisor.md` |
| Friday brief and what it has already suggested | `agents/friday-brief.md`, `learning-log.md` |
| Source of the Claude plugin that points at this repository | `plugin/` |
| Setup checklist | `SETUP.md` |
| Getting improvements from the template | `UPDATING.md`, `CHANGELOG.md`, `VERSION` |

## Lightweight application tracking from conversations
- **Track every application I pursue**, even when the discussion starts in another assistant, email or elsewhere. Read `roles.yaml` and any existing application notes before writing. Do not create duplicate records for the same vacancy.
- **Update on meaningful, confirmed changes**, such as deciding to apply, submitting, interview invitation or completion, substantive feedback, an offer, rejection, withdrawal, changed conditions or a decision to pass. Exploring a role, practising answers and routine back-and-forth are not updates by themselves.
- **Keep records high level.** In `roles.yaml`, maintain `status`, `last_update` (ISO date), `latest` (one concise sentence), `next_action` (one concrete action) and, when useful, a few dated `stages`. Include a job URL, work pattern or compensation only when sourced. Do not copy whole chats, recruiter correspondence or interview transcripts.
- Use `status: shortlisted` until I confirm submission; never infer `applied`. Capture only the main interview outcomes or decision-relevant details in a short `applications/<id>/notes.md`. Create an application folder when a tailored CV, JD or preparation artefact is needed, not for every speculative lead.
- **Don't overwrite my decisions.** Keep my explicit status and score overrides, resolve conflicting updates from the latest confirmed evidence and flag ambiguity. If the repo cannot be accessed or a write fails, tell me it was **not saved**. Never imply automatic chat-to-GitHub sync.
- **Single source of truth:** `roles.yaml`, `wins.md`, `skills.md`, `profile.md` and `criteria.md` are authoritative. `dashboard/index.html` is a generated view: rebuild it with `python3 tools/build_dashboard.py` in any commit that changes `roles.yaml`, `wins.md`, `skills.md` or `SETUP.md`.
- **Evidence discipline:** distinguish verified facts, user-reported information, external estimates and agent assessments. Preserve source links and the last-checked date where practical; mark unsupported metrics for verification rather than asserting them.
- The chat carries nuance; the repo carries the durable **current position, pivotal decisions, and next action**. Avoid administrative busywork.

## CV library and generation
- Before creating or tailoring any CV, read [`agents/cv.md`](agents/cv.md), then [`agents/tailor.md`](agents/tailor.md) and [`agents/review.md`](agents/review.md).
- In `roles.yaml`, each role has one precise primary `track`, 1 to 3 broad role-focus `tags` and, when a CV exists, a `cv` pointer to its editable source and approved export. Do not duplicate CVs by track.
- `cv/README.md` is the human-readable CV library index; update it for approved tailored CVs.
- Use Git for iterations. Do not silently overwrite a CV already submitted to an employer. New employer-facing files follow the naming convention in `profile.md` (default `Your Name - [Role Name] (Company).pdf`).

## Evidence, narrative and readiness
- For CVs, use [`experience.md`](experience.md) to understand breadth, then read only the relevant **stable-ID evidence cards** in [`wins.md`](wins.md). Cross-reference a source before citing numbers. Do not load the whole ledger if 3 to 6 cards answer the task.
- `wins.md` is canonical for reusable achievement claims. Update one record when the evidence changes; never make competing copies.
- `criteria.md` defines an internal Career Stretch assessment; compare vacancy essentials with the newest dated benchmark in `benchmarks/` once one exists. Store maturity, employer type, seniority, technical demand and readiness as **metadata** in `roles.yaml`, not as tags.
- **Do not put gaps, stretch ratings, missing essentials or self-critical analysis in submitted CVs, cover letters or outreach.** Lead with accurate, relevant achievements and transferable capabilities. Never fabricate qualifications, seniority, management experience, technical ownership or results to cover a gap. Answer direct questions truthfully.
- Show personal qualities through examples rather than unsupported superlatives.
- User-facing labels are Title Case with conventional acronyms (AI, API, SaaS); machine-readable slugs stay lower-case.

## Routine practice vs standout evidence
- **Never force every recurring tool or workflow into a win.** Record regularly used tools and techniques as *user-reported familiarity* in `skills.md`; record only concrete contributions and outcomes as wins.
- **Inference is for discovery, not facts.** Infer plausible areas to ask about from my recorded work. Never silently turn an assumed tool, method, contribution or outcome into a CV statement.

## Areas for Development and interview signals
- [`development.md`](development.md) is the **only tracker** for development priorities, interview weak spots and learning resources. Link to other files by stable ID rather than duplicating.
- When I mention a weak answer, a learning interest or a requirement I may need to develop, look for an existing `DEV-` topic first. Record its provenance (Interview / Job Description / Self-Identified / Market Pattern), one concrete next activity and what would demonstrate learning.
- **One interview is not a trend.** Call something a market pattern only when at least three independently sourced relevant roles show it.
- Prefer the simplest useful resource, and verify every link before recommending it.
- Longer STAR narratives go in `stories/<evidence-id>.md`; the short card stays in `wins.md`.

## Low-friction evidence capture
- **Do not rely on me remembering to fetch artefacts or answer optional follow-ups later.** Unknown specifics stay explicitly unknown and non-blocking.
- Raise an unresolved question only if it materially affects a live application, a consequential claim or a requested project.
- Read the records before asking me anything.
