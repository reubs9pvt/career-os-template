# Evidence extraction prompts

For any AI assistant working in this repository. Read `AGENTS.md` first.

## Purpose

Some facts needed for a CV exist only in the user's work environment: the basis of a number, the date of a decision, who proposed what. The user should not have to recall these from memory, and nothing confidential should enter this repository. So the assistant working here writes a prompt, the user runs it in their **work** assistant (Claude or Microsoft Copilot), and pastes back a short sanitised answer.

Use this when a `wins.md` card has a `TODO`, an outstanding claim check, or when the tailoring protocol in [`tailor.md`](tailor.md) finds a signal that the user believes they can evidence but has not recorded.

## Rules

1. **One prompt per gap.** A prompt that asks for everything returns a summary of nothing. Name the card and the single fact wanted.
2. **The user decides what leaves work.** They read the output before copying it out, and their employer's policies govern what may be taken. Never ask them to paste raw output, documents, transcripts or screenshots here.
3. **Every prompt carries the sanitisation block below, unchanged.**
4. **"Not found" is a valid answer.** The prompt must tell the work assistant to say so rather than estimate.
5. **Extraction is not independent verification.** Record the result in `wins.md` with its basis, as "user-reported, sourced via work assistant from <source type>, <date>". A number may be used in a submitted CV once its basis is stated (what was measured, on what set, before and after) and the user confirms it. It stays user-reported, not independently verified.
6. **Do not send these prompts anywhere.** The user runs them. This repository's assistant never contacts the work environment.
7. **Assume the employer can read the prompt.** Prompts and responses in workplace assistants are typically logged and available to administrators. Frame every prompt as keeping a record of contributions for performance review. That framing is accurate: the same record feeds reviews and the internal progression case, and only facts that would belong in a review should be requested this way. Never mention a CV, a vacancy, an employer being applied to, or a job search.

## How the two work assistants differ

- **Microsoft Copilot (Microsoft 365)** can search the user's own email, Teams chats, meetings and files. Ask it to search those, to name the *type* and *date* of each source it used, and to say when it finds nothing. It tends to summarise broadly, so ask for one fact and a fixed format.
- **Work Claude** sees only what is connected to it or pasted into it. Ask it to state which sources it actually used. If it has no access to the relevant material, the user will need to open the source document and paste the relevant part into the work chat (never into a personal one).

If it is unclear which assistant can reach the material, write the Copilot version first for anything that lives in email, Teams or documents, and the Claude version for anything that lives in a repository, evaluation run or project the user has worked on with Claude.

## Sanitisation block (include in every prompt)

```
Rules for your answer:
- Describe only my own contribution and its outcome.
- Do not include client or customer names, names of colleagues, deal values, pricing agreed with customers, internal document titles, file paths, links, credentials or quoted text from documents or messages.
- Refer to sources by type and month only, for example "evaluation results spreadsheet, March 2026".
- If you cannot find the answer, write NOT FOUND and say what you searched. Do not estimate or infer a figure.
- Keep the answer under 150 words per item, in the format given.
```

## Return format (include in every prompt)

```
CARD: <ID>
FOUND: yes / partly / no
FACT: <the fact, one or two sentences>
BASIS: <what was measured or decided, on what, before and after if relevant>
MY ROLE: proposed / decided / owned end to end / contributed / unclear
SOURCE TYPE AND DATE: <for example "team channel thread, April 2026">
CAVEATS: <anything that weakens the claim>
```

## Templates

Fill the angle-bracket fields from the card. Keep the description of the work generic enough that the prompt itself contains nothing confidential.

### A. Verify a number

Use when a card has a figure with an outstanding claim check.

```
I am updating my record of contributions for my performance review and need to check one claim about my own work.
Claim: <figure and what it describes, for example "per-token model cost fell by about 70% after a model migration I evaluated">.
Find the basis for this number: what exactly was compared, the before and after values, the date, and whether the comparison was like for like.
<Copilot: Search my email, Teams messages, meeting notes and files from <period>.>
<Claude: Use only the material in this project or conversation, and tell me which items you used.>
[sanitisation block]
[return format]
```

### B. Recover an outcome

Use when a card records the action but the outcome is `TODO`.

```
I am updating my record of contributions for my performance review.
I worked on <generic description of the work> around <period>.
Find what happened as a result: was it shipped, adopted, approved or rejected, by when, and is there any measure of its effect (usage, time saved, errors reduced, a decision it enabled)?
Report only outcomes that the sources state. Do not infer impact.
[search line for Copilot or Claude]
[sanitisation block]
[return format]
```

### C. Clarify my role

Use when it is unclear whether the user proposed, decided, owned or contributed.

```
I am updating my record of contributions for my performance review.
For <generic description of the work> around <period>, establish my personal role from the record.
Who first proposed it? Who made the decision to go ahead? Which parts did I carry out myself, and which were done by others? Refer to other people by role only (for example "an engineer", "the CTO").
[search line for Copilot or Claude]
[sanitisation block]
[return format]
```

### D. Find evidence for a signal

Use when a vacancy needs a capability that is not yet recorded in `wins.md` and the user thinks examples exist.

```
I am updating my record of contributions for my performance review. I am looking for examples from my own work in the last <N> months of: <capability in plain words, for example "deciding the priority order of features and explaining the trade-off to stakeholders">.
List up to three specific instances. For each: what the situation was, what I did, and what resulted. Skip anything where my part was minor.
[search line for Copilot or Claude]
[sanitisation block]
Use the return format once per instance, with CARD: NEW.
```

## After the user pastes a result

1. Check it against the sanitisation rules. If it contains a name, a deal value or quoted internal text, do not store it; ask the user for a cleaned version.
2. Update the card: replace the `TODO`, record the basis and source type, and revise the claim check line. Keep the user's existing wording elsewhere in the card.
3. If the answer is NOT FOUND, leave the `TODO`, note the date it was looked for, and soften or remove the claim in any CV that depends on it.
4. If the result changes a number already used in a tailored CV, flag which applications are affected.

## Worked example

Card `EXAMPLE-002` carries a 40% reduction in report preparation time with the claim check "basis of the time saving not recorded". Template A, Copilot version:

```
I am updating my record of contributions for my performance review and need to check one claim about my own work.
Claim: preparation time for the weekly operations report fell by about 40% after an automation I built in 2026.
Find the basis for this number: how long preparation took before and after, how it was measured, over how many weeks, and the dates.
Search my email, Teams messages, meeting notes and files from January to June 2026.
Rules for your answer:
- Describe only my own contribution and its outcome.
- Do not include client or customer names, names of colleagues, deal values, pricing agreed with customers, internal document titles, file paths, links, credentials or quoted text from documents or messages.
- Refer to sources by type and month only, for example "evaluation results spreadsheet, March 2026".
- If you cannot find the answer, write NOT FOUND and say what you searched. Do not estimate or infer a figure.
- Keep the answer under 150 words per item, in the format given.
CARD: EXAMPLE-002
FOUND: yes / partly / no
FACT:
BASIS:
MY ROLE: proposed / decided / owned end to end / contributed / unclear
SOURCE TYPE AND DATE:
CAVEATS:
```

## A full capture from the work assistant

The user may also run a wider capture in their work assistant, covering a period of weeks or months and returning many items at once in the card format used in `wins.md` (ID, Role, Source, What, Outcome, Evidence, Skills, Visibility, Claim check), followed by "Needs my confirmation", "Updates to existing cards" and "Patterns".

Handle it as follows:

1. **Do not store the document itself**, and do not copy its Source lines. Captures often hold client names, colleague names, internal document titles and deal values in those lines. Record sources by type only ("work tracker item", "sent email", "company chat post"). Numeric tracker IDs may be kept as pointers.
2. **Refer to people by role** (the CTO, the Product Manager, a developer) and to organisations by type (an enterprise customer, a technology partner).
3. **Keep the capture's own claim checks.** They are the most valuable part: where it says a decision was someone else's, or that a figure is another person's measurement, carry that into the card.
4. **Where the capture conflicts with the user's account or with an existing card, record both and ask.** Do not silently pick one.
5. **List the "Needs my confirmation" items** in `wins.md` and raise only the ones that affect a live application.
6. **Think before using an employer's internal failure rates or defect figures on an external CV.** They may be true and the user's findings, but they describe weaknesses in the employer's product. Prefer the design of the test, the decision it changed, or the result after the fix.

**Ask the user to change the capture at source** so that the part they carry out contains no names, document titles or deal values at all, with any private source index kept in the work environment. The sanitisation block above gives the wording.
