---
name: weekly-review
description: >
  This skill should be used when the user wants to log their week or record wins: "let's do my weekly review", "log a win", "what did I do this week", "update my wins", "add this to my brag doc", or when they describe something they shipped, decided or unblocked at work.
metadata:
  version: "0.1.0"
---

# Weekly review

A short conversation that turns the week into evidence. It can run as a scheduled task on Friday afternoon; this skill is for running it on request or logging a single win.

## Setup (every time)

The rules, evidence and records live in the user's private career-os GitHub repository, not in this plugin. The plugin only says where to look.

1. If the repository is not already in the session, find the user's career-os repository (list the repositories available to the session and look for one named `career-os`; if there are several or none, ask the user which to use). Attach it, with push access when records will change, and clone it. If it cannot be reached, say so plainly, work only from what the user provides in the conversation, and tell them at the end that nothing was saved.
2. Read `AGENTS.md` first. It holds the standing rules, the table of where things go, and what to do if the records are still placeholders.
3. Pull before editing. Record updates (wins, roles, notes, learning log) are committed straight to the default branch with the commit message style in `AGENTS.md`. Changes to rules (`agents/`, `criteria.md`, `plugin/`) follow rule 12 in `AGENTS.md`.
4. Say whether each write succeeded. Never imply a save that did not happen.

## Method

Read `agents/weekly-review.md` and follow it.

- Ask one question at a time, five at most. Push for specifics and the numbers that would prove them; leave a TODO rather than guess.
- Record a meaningful, confirmed win as one evidence card in `wins.md` with the next stable ID. Do not turn routine work into a win.
- If `learning-log.md` has a Friday brief item marked `suggested`, ask once whether it was done and update it. Do not comment on a skipped item.
- Update `skills.md`, `development.md` and `roles.yaml` only when their own rules say a change is warranted.
- Finish with what changed, any outstanding evidence, and the single most useful next step.
