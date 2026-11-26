# career-os plugin

A thin Claude plugin over your private `career-os` repository. Every rule, piece of evidence and record lives in the repository, so the same system works with any AI tool. Each skill tells Claude which part of the repository to read.

## Skills

| Skill | Use it for |
|---|---|
| `setup` | Starting or continuing setup ("set me up"), and pulling updates from the template |
| `cv` | Tailoring a CV to a vacancy, writing or rating bullets, reviewing AI-written CV text, building the PDF in the standard format |
| `career-advisor` | Recruiter approaches, offers, internal role changes and any "should I" decision |
| `evidence-extraction` | Prompts for your work Claude or Copilot, and turning what comes back into evidence safely |
| `friday-brief` | The Friday brief on demand |
| `weekly-review` | The weekly review on demand, or logging a single win |

## Requirements

- A private GitHub repository made from the career-os template, available to Claude in the session, with push access for anything that changes records.
- Building a CV PDF needs Python 3 and Google Chrome or Chromium.

## Which repository the skills use

By default the skills look for a repository called `career-os` among the repositories you have connected, and ask if there is more than one. To pin it, replace `the user's career-os repository` in each `skills/*/SKILL.md` with `owner/career-os`.

## Installing

- **Claude Code:** `claude --plugin-dir ./plugin` for one session, or add the repository as a marketplace.
- **Claude app:** zip the `plugin` folder (with `.claude-plugin/` at the top level of the zip) and upload it where your plan allows custom plugins. If plugins are not available, each folder in `skills/` can be zipped and uploaded as a skill on its own.

## Scheduled tasks

The job scan, Friday brief and weekly review can also run as scheduled tasks that follow `agents/scan.md`, `agents/friday-brief.md` and `agents/weekly-review.md`. They read the same files, so changing a rule in the repository changes both.
