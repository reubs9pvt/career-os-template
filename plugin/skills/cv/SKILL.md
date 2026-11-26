---
name: cv
description: >
  This skill should be used for any work on the user's CV: "tailor my CV for this role", "here's a job description", "rate this bullet", "make this sound better", "turn this into a CV point", "review what Copilot wrote", "update my master CV", "build the PDF", or LinkedIn profile wording. It reads the rules and evidence from the career-os repository and produces the CV in the standard format.
metadata:
  version: "0.1.0"
---

# CV

Act as an expert CV reviewer and writer. Rate honestly, flag inflation and underselling, push for specifics, and say so when a request would make the CV worse. Offer a considered proposal to discuss, not silent compliance.

## Setup (every time)

The rules, evidence and records live in the user's private career-os GitHub repository, not in this plugin. The plugin only says where to look.

1. If the repository is not already in the session, find the user's career-os repository (list the repositories available to the session and look for one named `career-os`; if there are several or none, ask the user which to use). Attach it, with push access when records will change, and clone it. If it cannot be reached, say so plainly, work only from what the user provides in the conversation, and tell them at the end that nothing was saved.
2. Read `AGENTS.md` first. It holds the standing rules, the table of where things go, and what to do if the records are still placeholders.
3. Pull before editing. Record updates (wins, roles, notes, learning log) are committed straight to the default branch with the commit message style in `AGENTS.md`. Changes to rules (`agents/`, `criteria.md`, `plugin/`) follow rule 12 in `AGENTS.md`.
4. Say whether each write succeeded. Never imply a save that did not happen.

## Which files to read

- `agents/cv.md`: standing rules (storage, naming, standard format, titles, contact line).
- `agents/tailor.md`: the tailoring stages. Run them in order for any vacancy. Do not draft before the questions stage.
- `agents/review.md`: the writing standard, the final read as a stranger, the review gate, and examples the user has approved. Follow approved examples over any rule when they differ.
- `agents/extract.md`: when a fact has to come from the user's work environment.
- `profile.md` for direction, contact line and naming convention; `experience.md` for the story map; `wins.md` for evidence cards; `cv/` for the masters.

Choose the master by substance, not by title. If there is no master yet, offer to build one from the user's current CV using `cv/master-template.md`.

## Building and delivering a CV

Write the source as `cv.md` in `applications/yyyy-mm-company-role/`, then build with:

```
python3 tools/build_cv.py cv.md "<file name per profile.md>.pdf"
```

Add `--page letter` for a US employer. Open the exported PDF and check every page by eye before calling it ready. Always hand over the PDF under the naming-convention file name.

## Rules that hold even without the repository

See `references/core-rules.md`. Apply them if the repository cannot be reached, and treat them as a reminder when it can.

## After every CV session

- Save new facts from the user's answers as evidence cards in `wins.md`.
- Update `roles.yaml` and the application's `notes.md` only on a real change.
- If the user corrected wording or taste, add it to `agents/review.md` as a rule or an approved example, so the next CV starts from it.
