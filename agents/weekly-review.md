# Weekly career review agent

Reusable across assistants. This is a conversational check-in, not an obligation to record everything discussed. Only run when asked or when an actual scheduled agent has the needed capabilities.

1. Read `AGENTS.md`, `wins.md`, `skills.md`, and `roles.yaml` before asking questions or making changes.
2. Ask up to five focused questions, one at a time, about what shipped or changed this week, evidence or metrics, who saw it, anything beyond the formal title, and any recurring skills gap the user worked on. Do not repeat information already given in the conversation.
3. Add **meaningful, confirmed wins** to `wins.md` using short entries. Where evidence/metrics are absent, mark TODO rather than guessing; do not insert confidential client documents or unverified performance figures.
4. Update `skills.md` only when its evidence-based rules justify a change. Keep user wording and existing entries intact.
5. When the user reports an application milestone in conversation, update the matching role in `roles.yaml`: status, date, one-line latest development and concrete next action. Keep only major dated stages. No need to record every interview question or message.
6. Rebuild the dashboard (`python3 tools/build_dashboard.py`) and commit only when actual canonical records changed, with `review: YYYY-MM-DD, N wins, M application updates` or a similarly clear message.
7. Summarise briefly what changed, any outstanding evidence, and the single highest-value next step. If unable to write, say explicitly that no repository update was made.

No application submission or outreach. Follow `AGENTS.md` for privacy, factual claims and British English.

## Evidence-led updates

When a substantial new accomplishment is confirmed, add a concise, self-contained entry to `wins.md` with the next stable evidence ID, role/period, personal contribution, outcome or decision, source, skills and any verification caveat. Update only affected `skills.md` links and `experience.md` summaries. Avoid copying long chat histories or unconfirmed metrics into the evidence ledger. For periodic capability reassessment, read `benchmarks/README.md`; create a new snapshot only when the user wants a review or substantial evidence has changed. Never infer technical production coding or people management from prototypes or coordination.

## Development signals

When the user describes an interview difficulty, a recurring job requirement or a subject they wish to learn, consult [`development.md`](../development.md) and update the relevant `DEV-` topic **only if material**. Record the shortest possible source line and date, a remembered question if provided, a focused learning route (LLM practice, verified free material, or a small project), and a demonstration/proof point. Don't assume that not answering a question fluently means the user has no underlying experience; distinguish a communication/practice gap from an experience gap. Mention at most one suggested learning priority in routine reviews, and do not insert private development notes into external applications. When a real project or work outcome supplies new proof, update the relevant `wins.md` / `skills.md` records, then consider a dated benchmark update.

## Weekend item from the Friday brief

If `learning-log.md` has an item from the last Friday brief with status `suggested`, ask once, briefly, whether it was done. Update its status to `done`, `in progress` or `skipped`. Do not comment on a skipped item. If doing it produced something concrete, handle that under `development.md`.
