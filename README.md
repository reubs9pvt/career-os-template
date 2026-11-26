# career-os

A personal career system that works with any AI assistant. Plain files in a private Git repository are the source of truth; Claude, ChatGPT, Codex and other tools are interfaces that read and write them, not databases.

This is a blank template. Nothing in it is about a real person: every personal file is a placeholder for you to fill in, ideally by having an assistant interview you (see Getting started).

## The loop

```
  wins.md ──► skills.md ──► profile.md ──► criteria.md ──► roles.yaml
  (what I did)  (evidence per    (who I am,     (how a role     (what the
                skill, gaps)     what I want)   is scored)      scan found)
       ▲                                                            │
       └──────────── gaps from roles feed back into skills.md ──────┘
```

- **Inward:** log wins weekly. Each win is tagged to skills. Skills with thin evidence are gaps.
- **Outward:** a scan scores new roles against `criteria.md`. Requirements that keep showing up in good-fit roles but sit in your gaps become things to build or evidence.
- **Output:** CV bullets, promotion cases and interview stories are generated from `wins.md`, never written from scratch.

## Getting started

The full checklist, split into **must do** and **optional**, is in [`SETUP.md`](SETUP.md). In short:

1. **Make your own private copy.** On GitHub, click "Use this template", or create a new **private** repository called `career-os` and push these files to it. Keep it private: it will hold your compensation, employer detail and contact information.
2. **Install the Claude plugin** from the `plugin/` folder (see `plugin/README.md`). The skills find your repository by name, so call it `career-os`.
3. **Fill in your records.** Open a conversation with Claude, attach the repository and say: "Read AGENTS.md, then interview me to fill in my career-os records." Work through the files in this order:
   1. `profile.md`: who you are, direction, constraints, contact line.
   2. `criteria.md`: what you want from a role and how roles should be scored.
   3. `experience.md`: your role history.
   4. `wins.md`: your best achievements as evidence cards (start with five or six; add more weekly).
   5. `skills.md`: built from the wins.
   6. `cv/`: paste in your current CV and have it turned into a master in the standard format.
   7. `watchlist.yaml`: companies whose job boards you want checked first.
4. **Optional scheduled tasks.** The job scan, Friday brief and weekly review can run on a schedule. Ask Claude to create scheduled tasks that follow `agents/scan.md`, `agents/friday-brief.md` and `agents/weekly-review.md`.

Anything in `{{double braces}}` is a placeholder. Lines starting `Example:` show the shape of an answer and should be replaced.

## Files

| File | Owner | Purpose |
|---|---|---|
| `AGENTS.md` | you | Standing rules for every assistant. Read first |
| `SETUP.md` | you + assistant | Setup checklist: must do and optional |
| `profile.md` | you | Background, target roles, constraints, decision inputs, contact line |
| `criteria.md` | you | Hard filters and the scoring rubric for roles |
| `experience.md` | you + assistant | Role history and the story map |
| `wins.md` | you + weekly review | Evidence cards: what you did, outcome, source, skills |
| `skills.md` | weekly review | Skill to evidence map, strength rating, gaps |
| `development.md` | assistant | Development topics with sources and learning routes |
| `roles.yaml` | scan + you | Pipeline of roles found, scored, and their status |
| `watchlist.yaml` | you + scan | Companies whose job boards the scan checks first |
| `application-details.md` | you | Standard answers for application forms |
| `cv/` | you + assistant | CV masters and the library index |
| `applications/` | assistant | One folder per pursued vacancy: JD snapshot, tailored CV, notes |
| `benchmarks/` | assistant | Dated snapshots of demonstrated capability |
| `stories/` | assistant | Longer STAR write-ups for interview prep |
| `agents/` | you | Prompts for each workflow (scan, CV, advisor, reviews) |
| `tools/build_cv.py` | | Builds a CV PDF from Markdown in the standard format |
| `dashboard/` | | Optional read-only dashboard over derived JSON snapshots |
| `plugin/` | | Source of the Claude plugin that points at this repository |

## Rules

- Agents append and update; they never delete your entries.
- Every score in `roles.yaml` carries a one-line reason per criterion, so you can audit the scorer.
- CV masters are never overwritten; tailored versions live with the application.
- You submit applications yourself. Assistants never apply, send or contact anyone for you.

## Working across assistants

- **A conversation is the workspace; GitHub is the durable record.** Capture only application status changes, pivotal decisions, evidence-backed achievements and the next action.
- An assistant must **read before updating**, commit confirmed changes and say whether the write succeeded. There is no automatic chat-to-repo sync.
- The dashboard's JSON files are snapshots derived from the canonical Markdown and YAML files. See `dashboard/README.md`.

## Evidence architecture

- `profile.md` is the short career summary; `experience.md` maps role history and narrative options.
- `wins.md` is the **canonical ledger of atomic achievements**, each with a stable ID (such as `ACME-001`). `skills.md` references those IDs.
- Tailored CVs are built from **3 to 6 relevant evidence cards**, not from the whole ledger.
- `development.md` tracks actionable growth topics. It is internal and never a CV source.
