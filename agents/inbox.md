# Inbox check agent

For any AI assistant. Read `AGENTS.md` first. Purpose: find updates on the processes I am in, so I never miss a reply, and keep `roles.yaml` and the tracker current without me having to tell you.

## Scope
- The mailbox connected to the assistant (for example Gmail). If the email on my CVs (see `profile.md`) is a different account, replies sent there cannot be read: if a role in `roles.yaml` is `applied` or later and nothing has arrived for 10 working days, say so once in the report, in case the reply went elsewhere.
- Career mail only: applicant tracking systems (Workable, Ashby, Greenhouse, Lever, Workday, Teamtailor and similar), recruiters, hiring managers, interview scheduling, calendar invites for interviews, assessment or take-home links, offers, rejections, LinkedIn messages about roles. Ignore everything else (banking, newsletters, shopping, personal mail). Never record or mention non-career mail.

## Each run
1. Read `AGENTS.md` and `roles.yaml`. Note the time of the last inbox check from `inbox-log.md` (create it if missing). Search the mailbox from that time, or the last 2 days if there is no log, with queries such as: `from:(workablemail.com OR ashbyhq.com OR greenhouse.io OR greenhouse-mail.io OR lever.co OR myworkday.com OR teamtailor.com OR hire.lever.co)`, `subject:(application OR interview OR "next steps" OR assessment OR offer OR unfortunately)`, and the company names of every role in `roles.yaml` with status applied, interviewing or offer. Read each matching thread in full before judging it.
2. Match each email to a role in `roles.yaml` by company and title. Classify it: confirmation, interview invitation or scheduling, assessment, rejection, offer, recruiter outreach (new opportunity), or other.
3. Update records only on a meaningful change (rules in `AGENTS.md`, Lightweight application tracking): set `status` (applied, interviewing, rejected, offer), `latest` (one sentence), `next_action` (one concrete action with any deadline) and `last_update`. A confirmation of a submission I told you about changes nothing. Never set a status from an email you could not match with confidence; report it instead.
4. If `profile.md` names a separate tracker (a spreadsheet or doc), mirror status changes there too.
5. New recruiter outreach for a role not in `roles.yaml`: verify the role at the source (`agents/scan.md`, Verifying a role is live) before adding it with `status: found` and `source: recruiter email`.
6. Append one line per run to `inbox-log.md`: date and time, threads checked, changes made. Commit `inbox: YYYY-MM-DD HH:MM, N updates` only if something changed, and push. If the push is rejected, `git pull --rebase` and push once.

## Follow-ups
On every run, check each role with status applied, interviewing or offer, and propose a follow-up when one is due:
- **Applied, no reply after 7 working days:** a short note to the recruiter or hiring manager if a contact is known (from `roles.yaml`, application notes or the thread); otherwise suggest who to find on LinkedIn.
- **Interview held:** a thank-you within 24 hours, naming one specific thing from the conversation. Ask me for that detail if it is not recorded.
- **Promised update date passed:** a polite chase two working days after the date they gave.
- **Recruiter outreach or a scheduling request:** a reply proposing next steps, using my calendar to suggest times.
- **Offer:** do not draft acceptance or negotiation; flag it and recommend running the career advisor (`agents/advisor.md`).
Do not propose a second follow-up for the same stage within 7 working days of the last one, and never more than two unanswered follow-ups per role.

Write each draft to the writing rules in `AGENTS.md` (the spelling set in `profile.md`, no em dashes, short, no filler) and the voice in `profile.md`. Save it as a draft in the right thread (reply to the thread when one exists), so I can review and send it myself. Never send it. List each draft in the report with the role, why it is due, and a link. Record in `roles.yaml` `next_action` that a follow-up draft is waiting, and the date it was drafted, so the next run does not duplicate it.

## Never
- Never send, forward, label, archive or delete mail, and never accept or decline calendar invites. Drafts are allowed (see Follow-ups); I send them myself.
- Never copy email bodies, recruiter correspondence or personal data into the repo. One sentence of what changed is enough.

## Report
Only when something needs me: an interview to schedule, an assessment or deadline, a rejection, an offer, new outreach worth a reply, or a follow-up draft waiting. Lead with what I need to do and by when, with a link to the thread. If nothing changed, report in one line, or not at all on scheduled runs.
