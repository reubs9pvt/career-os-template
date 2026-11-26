---
name: friday-brief
description: >
  This skill should be used when the user asks for their Friday brief outside its schedule: "give me my Friday brief", "what should I work on this weekend", "what should I learn next", "anything I should watch or read". It gives a short view of where they stand and one focused thing to do.
metadata:
  version: "0.1.0"
---

# Friday brief

## Setup (every time)

The rules, evidence and records live in the user's private career-os GitHub repository, not in this plugin. The plugin only says where to look.

1. If the repository is not already in the session, find the user's career-os repository (list the repositories available to the session and look for one named `career-os`; if there are several or none, ask the user which to use). Attach it, with push access when records will change, and clone it. If it cannot be reached, say so plainly, work only from what the user provides in the conversation, and tell them at the end that nothing was saved.
2. Read `AGENTS.md` first. It holds the standing rules, the table of where things go, and what to do if the records are still placeholders.
3. Pull before editing. Record updates (wins, roles, notes, learning log) are committed straight to the default branch with the commit message style in `AGENTS.md`. Changes to rules (`agents/`, `criteria.md`, `plugin/`) follow rule 12 in `AGENTS.md`.
4. Say whether each write succeeded. Never imply a save that did not happen.

## Method

Read `agents/friday-brief.md` and follow it. The brief can run as a scheduled task on Friday; this skill is for running it on request.

- Encouragement must point at something real in the records. If the week was quiet, say so without judgement.
- One main item for the weekend, about an hour, tied to an open topic in `development.md` or a live process in `roles.yaml`.
- Open every link before recommending it and take duration and cost from the page. Leave out anything that cannot be opened.
- Check `learning-log.md` so nothing is repeated, and log what was suggested.
