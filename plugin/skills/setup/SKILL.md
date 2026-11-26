---
name: setup
description: >
  This skill should be used when the user wants to set up career-os or continue setting it up: "set me up",
  "set up career-os", "get started", "how do I start", "what's next in my setup", "finish my setup", or when a
  career-os repository still has placeholders. Also when the user asks to "update career-os" or pull improvements
  from the template.
metadata:
  version: "0.2.0"
---

# Setup

Get the user from nothing to a working career system, one step at a time, by interview. Be warm and brief: the user should only ever be answering one question.

## Step 0: find the repository (every time)

1. Look for the user's career-os repository among the repositories available to the session (named `career-os`). If there are several, ask which.
2. **If there is none,** the user has not made their copy yet. Explain in a few lines: open `https://github.com/reubs9pvt/career-os-template`, click "Use this template", name the repository `career-os`, choose **Private**, then connect it to Claude and come back. Stop there. Never create the repository for them unless they ask and you have the tools; never make it public.
3. **If there is one,** attach it with push access and clone it. Read `AGENTS.md` and `SETUP.md`.
4. **Privacy check.** Follow rule 13 in `AGENTS.md`. If the repository is public, stop, say so in one line, give the steps to make it private, and do not write anything until it is.

## Step 1: say where they are

Count the ticked and unticked **Must do** items in `SETUP.md`. Tell the user in one or two lines: what is done, what the next item is, and roughly how long it takes. If all must-do items are ticked, say they are set up, suggest trying a CV ("paste a job description and say tailor my CV for this"), and offer one optional item that fits what they have said they want. Do not list every optional item.

## Step 2: run the next item

Follow the first-run rules in `AGENTS.md` and the item's notes in `SETUP.md`:
- One question at a time, up to five per item. Read what is already written before asking.
- Write only what the user says. Never invent background, achievements or numbers. Unknowns become `TODO`.
- For wins, push gently for what was their call and what changed because of it. Leave numbers as `TODO` rather than guessing.
- For the CV master, ask the user to paste or attach their current CV, convert it to the standard format with `cv/master-template.md`, build it with `tools/build_cv.py`, fix anything the format checks report, and show them the PDF. Offer to turn its strongest bullets into evidence cards.
- When the item is done, tick it in `SETUP.md`, rebuild the dashboard (`python3 tools/build_dashboard.py`) and commit (`setup: <file>`). Say whether the save worked.

Then offer the next item. The user can stop at any point; the checklist remembers where they are.

## Updating from the template

If the user asks to update, follow `UPDATING.md` exactly. Never change their records, and never push anything to the template repository.

## Boundaries

- Never apply, send or contact anyone for the user.
- Never store ID numbers, bank details or passwords anywhere in the repository.
