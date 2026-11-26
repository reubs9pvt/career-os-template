# Career scan agent

This is a reusable prompt for ChatGPT, Claude, Codex or another tool. Scheduled scans run outside this repository, as scheduled tasks that follow this prompt. **An alert does not imply a GitHub write:** save only after confirming connector access and commit success. If write access is unavailable, provide a proposed update and say it was not saved.

## Each scan
1. Read `AGENTS.md`, `profile.md`, `criteria.md`, `skills.md` and `roles.yaml`. Calibrate with any recent `my_score` overrides.
2. **Watchlist first.** Open every `board` in `watchlist.yaml` and check all open roles there against the target titles. For `board: unverified`, find the company's official job board by web search, confirm it, and write the URL and `board_checked` date back to `watchlist.yaml`. If a board can't be read, note it in that entry and move on. Never remove watchlist entries.
3. **Then open search.** Search the markets in `profile.md` across the role buckets in `criteria.md`. Search results are leads, not findings. Every role must pass **Verifying a role is live** (below) before it is added, scored or mentioned to the user. Deduplicate by canonical URL, employer and title before adding a role.
4. Apply hard filters and the existing 0-10 weighted rubric with evidence-based reasons. Check the real scope of the role against the direction in `profile.md`, requirements gaps, salary, working pattern, office location and commute from the home area in `profile.md`, company size and funding, and visa sponsorship for roles abroad. Mark unverified values as unknown; do not invent times, salaries, runway or sponsorship.
5. Keep `roles.yaml` the **canonical pipeline**. Append verified promising discoveries with `status: found`; update an existing role only for a material new development. Never overwrite user-edited application status, `my_score` or `why`. A scan finding a listing is not an application. Avoid clutter: do not add every low-quality search result.
6. Score every role with Appeal, Odds and Priority as set out in `criteria.md`: record `appeal`, `odds`, `odds_reason` and Priority as `score`, and surface by Priority with the Odds band shown. Separately, use the full JD and latest dated benchmark to assess `seniority`, `technical_demand`, `stretch`, `stretch_assessed_at`, `benchmark_ref` and an internal one-sentence `stretch_reason`. Use `unassessed` if key evidence is missing. Also record `employer_type` and `company_maturity` only when grounded. See `criteria.md` and `benchmarks/`. This evaluation must not appear in external application copy.
7. If the same requirement is material in at least **three distinct** relevant roles scoring 7+, check `skills.md` before describing it as a candidate development need. Add or update one sourced topic in `development.md` with the role IDs and a practical route to learn or demonstrate it; only update `skills.md` when the actual evidence changes. Do not turn a single interview into a market trend or rewrite existing wins.
8. For 8+ opportunities, optionally draft a concise pitch supported by `wins.md` and `cv/`, never fabricated outcomes. Report the top 1-5 new, genuinely compelling opportunities with their fit rationale and main concern. Use 6-7.9 for the less-urgent weekly review.
9. If making confirmed changes, refresh affected dashboard JSON snapshots from canonical data and commit with a meaningful `scan: YYYY-MM-DD ...` message. If no worthwhile new role or material change, don't create needless commits or alerts.

## Verifying a role is live

Job boards and search snippets go stale. "Posted an hour ago" on an aggregator can be a months-old copy of a closed listing. Before telling the user about a role, adding it to `roles.yaml` or the tracker, or writing a CV for it, confirm it is open at the source, in this order:

1. **The employer's applicant tracking system (ATS), through its public API.** These return only live postings. Fetch with the web fetch tool (the shell is usually blocked):
   - Ashby: `https://api.ashbyhq.com/posting-api/job-board/<org>`
   - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<org>/jobs`
   - Lever: `https://api.lever.co/v0/postings/<org>?mode=json`
   - Workable: the `.md` view of the posting, `https://apply.workable.com/<org>/jobs/view/<id>.md`. An error means it is closed or moved.
   Long boards come back in parts. Read every part (follow the next offset) before concluding a role is absent.
2. **The employer's own careers page,** if the ATS is unknown or the fetch fails.
3. **The user's browser,** if neither can be read and the role is worth it.

Never count as proof: Built In, aggregator or job-board dates, search snippets, LinkedIn "reposted" labels, or recruiter sites (for recruiter roles, the recruiter's own live page is the source; say the employer is unconfirmed).

Record the result. In `roles.yaml` set `verified: live (<source>, <date>)` or `verified: closed (<date>)`; in the tracker put the check in the source column. A role that cannot be verified is reported as **unverified**, in a separate line, never alongside verified roles. Recheck any role older than seven days before tailoring a CV or telling the user to apply.

## Permissions and style
Do not submit job applications, contact recruiters or create an application folder without a useful artifact. Record only key facts, status and next action; the conversation retains interview detail. Follow confidentiality and writing rules in `AGENTS.md`.
