# Setup checklist

Work through **Must do** first: that is everything needed for a good tailored CV and useful career advice. **Optional** items add features and can wait until you want them.

Claude ticks items off here as they are done (`- [x]`), so you can see where you are. To start or continue, say **"set me up"** to Claude (with the plugin installed), or: **"Read AGENTS.md and SETUP.md, then help me with the next setup item."**

Time estimates assume Claude is interviewing you; you only answer questions.

## Must do

### 1. Get your own copy (5 minutes, done by you)
- [ ] Create your own **private** repository from this template, named `career-os` ("Use this template" on GitHub). It must be private: assistants will refuse to save personal records to a public one.
- [ ] Connect it to Claude (add the repository to your Claude session or project, with write access).
- [ ] Install the plugin from the `plugin/` folder (see `plugin/README.md`). Optional for Claude Code users, who can work in the repository directly.

### 2. Profile (15 minutes) → `profile.md`
- [ ] Current role, background and education.
- [ ] Direction: the roles you want next, what you would consider, what you have ruled out.
- [ ] Constraints: locations, working pattern, salary target.
- [ ] Contact line for CVs, spelling (British or American) and CV file name.

Claude will ask things like: *What do you want your next role to let you do that your current one does not? What would make you turn an offer down? What is the lowest salary you would seriously consider, and is that a hard line?*

### 3. Experience (15 minutes) → `experience.md`
- [ ] Every role: employer, official title, dates, what the employer does, what you owned.

Claude will ask: *What exactly is your title on paper? How would you explain what this company does to someone who has never heard of it?*

### 4. First five wins (30 minutes) → `wins.md`
- [ ] At least five evidence cards: your strongest achievements, with outcomes where you know them.

This is the step that makes CVs good. Claude will ask: *Which parts were your idea or your decision? What changed because of it? How do you know?* Unknown numbers are left as TODO, not guessed.

### 5. A CV master (15 minutes) → `cv/`
- [ ] Give Claude your current CV and ask it to turn it into a master in the standard format. See `cv/example/` for what the output looks like.

**You are now set up.** Try it: paste a job description and say "tailor my CV for this".

## Optional

### Better role scoring
- [ ] **Scoring criteria** → `criteria.md`: hard filters and what makes a role appealing. Needed before the job scan is useful. (15 minutes)
- [ ] **Decision inputs** → "Decision inputs" in `profile.md`: salary floor, how you rank trade-offs, equity. Makes the career advisor's recommendations sharper. (10 minutes)

### Finding roles automatically
- [ ] **Watchlist** → `watchlist.yaml`: companies whose job boards should be checked first. (10 minutes)
- [ ] **Job scan as a scheduled task**: ask Claude to "create a scheduled task that runs agents/scan.md every weekday". Needs criteria filled in first.

### Weekly habits
- [ ] **Weekly review as a scheduled task** (`agents/weekly-review.md`): a short Friday conversation that logs your wins while you still remember them.
- [ ] **Friday brief as a scheduled task** (`agents/friday-brief.md`): one focused thing to learn or do each weekend.

### Applications
- [ ] **Application form details** → `application-details.md`: standard answers so Claude can help fill forms. (5 minutes)
- [ ] **Inbox check** (`agents/inbox.md`): needs your email connected to Claude. Tracks replies from employers and drafts follow-ups for you to send.

### Deeper evidence
- [ ] **Skills map** → `skills.md`: built from your wins once you have ten or more.
- [ ] **Work-assistant prompts** (`agents/extract.md`): for pulling facts from your work email or documents through your work Claude or Copilot.
- [ ] **First capability benchmark** → `benchmarks/`: once wins and skills are filled in.
- [ ] **Interview stories** → `stories/`: longer write-ups of your best wins, when you have interviews coming.
- [ ] **Dashboard** → `dashboard/index.html`: a read-only overview page you open in any browser. Ask Claude to "rebuild the dashboard", or run `python3 tools/build_dashboard.py` yourself.

## Using a different AI assistant

The system is plain files, so any assistant that can read and write a GitHub repository works (ChatGPT with GitHub connected, Codex, Cursor, Claude Code). Point it at the repository and say "Read AGENTS.md and follow it." The plugin is Claude-only; the rules it points to are not.
