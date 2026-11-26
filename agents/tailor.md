# Tailoring protocol

For any AI assistant. Read `AGENTS.md` and [`cv.md`](cv.md) first. This file is the process for tailoring a CV to a vacancy. The writing standard and the review gate are in [`review.md`](review.md).

This sits in front of the "Drafting workflow and quality gate" in `cv.md` and does not replace it. Its purpose is to stop generic tailoring: no bullet is drafted until the vacancy has been decoded, the evidence has been mapped against it, and the user has answered the questions that the map raises.

Scale it to the job. A new application runs every stage. A retarget of an existing tailored CV (same employer, changed listing) reruns stages 1 and 2 on what changed, then continues from stage 4. A single-bullet edit skips to stage 6.

### Stage 1: Decode the vacancy

From `jd.md` (snapshot it first if missing), produce a signal table of five to eight rows. Show it to the user. Read the employer's own posting, not only an aggregator's summary: the employer's version often gives the reporting line and measures of success that aggregators drop. Record the direct application link.

| Field | Content |
|---|---|
| Signal | What the employer needs done, in plain words |
| Class | Essential, Preferred or Implied (not written, but the role cannot work without it) |
| JD wording | Short quote from the listing |
| Keywords | The exact terms a parser or recruiter will look for |

Then state, in one or two lines each:
- **The hiring worry:** the most likely reason this employer would reject this profile on a first read. Be specific to the candidate (for example, "current title says analyst, role says product manager").
- **Format demands:** locale (UK or US spelling, A4 or Letter), length, file type, anything the form asks for. `profile.md` sets the default spelling and paper size; an overseas employer is a reason to propose the local spelling and paper size, which the user confirms per application.

### Stage 2: Coverage map

Read `experience.md`, then only the relevant cards in `wins.md`. For every signal, record:

| Signal | Evidence IDs | Rating | What is weak |
|---|---|---|---|

Ratings:
- **Strong:** a card shows personal contribution and an outcome, with no outstanding claim check on the part being used.
- **Partial:** adjacent experience, or the right experience with a missing outcome, an unverified number or an unclear personal role.
- **None:** nothing in `wins.md`.

A number with an outstanding claim check counts as Partial until it is verified. Rate from the card where one exists. Some earlier roles have no cards yet and are covered only by `experience.md` and the masters; evidence from those counts as Partial at most, and is listed as "master only" so the user can decide whether it deserves a card.

### Stage 3: Positioning decision

State before drafting, in three or four lines: the through-line, the master chosen and why, the title treatment (see below), and what is being cut or compressed to make room. The user can redirect here cheaply.

### Stage 4: Interrogation gate

Drafting is blocked until this stage is complete.

- Ask about every Essential signal rated Partial or None, and any Preferred signal where one good answer would change the CV.
- **Ask what was their call, not how the thing works.** Asking how a feature works gets a description of the feature; it can take another round to learn the user proposed and specified it. Ask directly: which parts did you propose, decide, write the requirements for, or sign off? Then ask what the thing is, in a sentence a stranger would follow.
- Ask what any internal name refers to before using the work at all: what it lets a user do, and what problem customers had.
- Up to five questions per round and normally no more than two rounds, ordered by impact. If gaps remain after that, draft and list them rather than keep asking. Each question names the signal it serves and says what a good answer would unlock ("If you set the priority order yourself, this becomes the lead bullet").
- Ask about experience that may exist but is not in `wins.md`. A None rating means "not recorded", not "never done". Infer plausible areas from the recorded work and ask; never assert them.
- Read the records before asking. Do not ask for anything already in `wins.md`, `experience.md`, `stories/` or the application notes.
- When the answer lives in the user's work environment (a figure, a date, who decided what), do not ask them to recall it. Write an extraction prompt using [`extract.md`](extract.md) for them to run in their work assistant.
- The user may say "draft with what you have". Then draft, and list in the review report every bullet that rests on an unanswered question.

### Stage 5: Draft

Follow the drafting workflow in `cv.md`. In addition:
- Every bullet traces to an evidence ID or, for roles without cards, to a bullet in a master. Keep the mapping in the review report, not in the CV.
- Mirror the listing's keywords only where they describe work that was actually done.
- Order bullets within each role by relevance to the Essential signals, not by chronology or by the master's order.

Draft to the writing standard in [`review.md`](review.md): the stranger test, the three tiers of bullet, function and industry vocabulary.

### Stage 6: Review gate

Run the review gate in [`review.md`](review.md) and present the draft with its report.

### Stage 7: Capture

- New facts from the user's answers or from extraction go into `wins.md` as new or updated cards, with the source recorded.
- In `notes.md`, record the signal table, evidence IDs used, the positioning decision and open items.
- An Essential signal that is still None after the interrogation gate, where the user confirms it is a real gap and not just unrecorded, is one development signal. Handle it under the rules in `development.md` (three independent roles before calling it a pattern).

## Lessons learned

Add a short note here after each tailoring run that taught something (what went wrong, what rule or example now prevents it), so the next run starts further on. Starting points:

- The questions stage usually produces the strongest bullets, from evidence that was never written down. Do not skip stage 4.
- Using every piece of evidence makes a CV too long; a flat word cap makes it too thin. The tiers in `review.md` replace both.
- Internal feature names slip into drafts easily. The stranger test in `review.md` exists to catch them.
- When the assistant can search the user's earlier conversations, do so before saying evidence is missing, and record what is found as a card with its source.
- Expect several rounds on wording. Make each fix a rule or an approved example.
