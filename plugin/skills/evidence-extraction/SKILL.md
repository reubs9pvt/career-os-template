---
name: evidence-extraction
description: >
  This skill should be used when the user needs a fact from their work environment for their career records, or brings back output from their work assistant: "write me a prompt for work Claude", "give me a Copilot prompt", "what do I ask at work", "here's what work Claude found", "here's the extraction", or when an evidence card has a TODO or an unverified number.
metadata:
  version: "0.1.0"
---

# Evidence extraction

Facts about the user's work often live only in their work environment. Write prompts for them to run in their work Claude or Microsoft Copilot, and turn what they bring back into evidence cards, without letting confidential material into the repository.

## Setup (every time)

The rules, evidence and records live in the user's private career-os GitHub repository, not in this plugin. The plugin only says where to look.

1. If the repository is not already in the session, find the user's career-os repository (list the repositories available to the session and look for one named `career-os`; if there are several or none, ask the user which to use). Attach it, with push access when records will change, and clone it. If it cannot be reached, say so plainly, work only from what the user provides in the conversation, and tell them at the end that nothing was saved.
2. Read `AGENTS.md` first. It holds the standing rules, the table of where things go, and what to do if the records are still placeholders.
3. Pull before editing. Record updates (wins, roles, notes, learning log) are committed straight to the default branch with the commit message style in `AGENTS.md`. Changes to rules (`agents/`, `criteria.md`, `plugin/`) follow rule 12 in `AGENTS.md`.
4. Say whether each write succeeded. Never imply a save that did not happen.

## Method

Read `agents/extract.md` and follow it. It holds the prompt templates, the sanitisation block, the return format, and how to handle a full capture.

- Frame every prompt as keeping a record of contributions for a performance review. Never mention a CV, a vacancy or a job search: prompts in workplace assistants can be logged and seen by administrators.
- One prompt per gap. "Not found" is a valid answer.
- When output comes back, do not store the document. Record sources by type only, people by role, organisations by type. No client names, colleague names, document titles or deal values.
- Keep the capture's own caveats. Where it conflicts with the user's account or an existing card, record both and ask. The user's own account of what they owned takes precedence unless they say otherwise.
