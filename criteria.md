# Role scoring criteria

Treat this like an eval rubric: hard filters are pass/fail, then weighted criteria scored 0 to 2 with a one-line reason each, quoting the listing. Fill in the `{{placeholders}}`; the example criteria below are a starting point, so edit, add or remove rows to match what you want.

## Hard filters (fail any: score 0, log the reason, don't surface)
- Location: {{markets, and whether relocation is acceptable}}
- Not centred on: {{role types you have ruled out}}
- Seniority not below: {{your current level}}
- Compensation: {{target range}}. Unknown salary is **unknown**, not a failure or an invented estimate. See "Decision inputs" in `profile.md`.
- {{Any other pass/fail rule, for example visa sponsorship for roles abroad}}

## Scoring: Appeal, Odds and Priority

Every role gets two separate judgements and one number to rank by. They are kept apart so that a very senior or very attractive role does not score highly just because it is attractive, when the chance of being hired is low.

### Appeal: how much the job matches what I want (0 to 10)

| Criterion | Weight | 2 | 1 | 0 |
|---|---|---|---|---|
| {{Core thing you want to own or do}} | 3 | Core of the role | Shared or partial | Peripheral |
| {{A skill or depth you want valued}} | 2 | Named responsibility | Mentioned | Absent |
| Uses my edge ({{your differentiators}}) | 2 | Two or more | One | None |
| Growth: the next rung for me | 2 | {{titles that are the right next step}} | Two or more rungs up, or a sideways move with some growth | Dead end |
| Working pattern, including commute | 1 | {{best case}} | {{acceptable}} | {{poor}} |
| Company quality (funding, team, traction) | 1 | Strong signals | Mixed | Weak |

Appeal = (sum of weight × points) / (2 × total weight) × 10, rounded to one decimal. With the weights above the divisor is 22. Appeal says nothing about my chances.

### Odds: whether the employer would see me as meeting their bar today

My experience counts as about {{N}} years of relevant work ({{how you count it}}). Judge from the listing's own requirements, not the title alone, and quote the deciding requirement in `odds_reason`. Odds orders and labels roles; it never excludes them.

- **In reach:** no years stated, or up to {{N + 1}}; other essentials met directly or by close equivalents.
- **Stretch:** {{N + 2}} to {{N + 3}} years stated, or one essential I clearly lack.
- **Long shot:** more than that; a level well above mine confirmed in the requirements; or two stretch factors together.

### Priority: the number to rank by

Priority = Appeal × 1.0 (in reach), 0.85 (stretch) or 0.6 (long shot), rounded to one decimal. Store it as `score`, with `appeal`, `odds` and `odds_reason` beside it. Show it as one line, for example "6.8 · Appeal 6.8 · in reach".

## Surfacing thresholds
- Thresholds use Priority. Every role is shown with its Odds band; long shots are listed lower down and labelled, never hidden.
- **8+:** surface immediately, draft a tailored pitch from `wins.md`.
- **6 to 7.9:** include in the weekly digest.
- **Below 6:** log only, for gap analysis.

## Calibration
When I disagree with a score, I write `my_score` and `why` on the role in `roles.yaml`. The scan reads the last 10 disagreements before scoring, and I revise weights here when a pattern shows.

## Role buckets and sourcing
1. {{Primary role family, with example titles}}
2. {{Second family}}
3. {{Adjacent family, if any}}

## Mandatory diligence for shortlisted roles
- Live employer application URL, date last checked, exact advertised salary (or **not disclosed**), equity or bonus if stated.
- Verified working pattern, required office days and office location. Estimate commute from {{home area}} with stated assumptions; never invent travel times.
- Company business, approximate headcount, stage and funding; separate verified evidence from unknowns. Do not guess runway.
- Fit: strong, stretch or poor; real authority in the role; long-term prospects; specific gaps.
- Keep the rubric above stable for comparability. Do not silently change existing scores.

## Career stretch assessment (internal only)

Separate from Priority. Record on the role in `roles.yaml`:
- **Seniority:** `junior`, `mid`, `senior`, `lead` or `unknown`, from the actual job description, not the title alone.
- **Technical demand:** `low`, `moderate`, `high` or `unknown`.
- **Career stretch:** `in-range`, `stretch`, `significant-stretch` or `unassessed`, compared with the newest dated benchmark in `benchmarks/`.

### Evidence method
Read the full vacancy and the latest benchmark. Check the material essentials in five areas when relevant: (1) ownership and seniority, (2) technical depth, (3) scope, (4) domain, stakeholder and commercial work, (5) people responsibility. For each, is the evidence **direct**, **transferable**, **not yet evidenced** or **unknown**?

- **In Range:** most essentials demonstrated directly or through close analogues.
- **Stretch:** credible transferable evidence with one or two material jumps.
- **Significant Stretch:** several essentials materially exceed demonstrated scope, or a formal hard requirement is missing. Still a valid intentional application.
- **Unassessed:** not enough information. Do not invent a label.

The label is not a rejection or a ceiling. Reassess when the benchmark changes.

### Minimal role metadata
- `employer_type`: for example `technology-vendor`, `financial-services`, `consultancy`, `public-sector`, `other`, `unknown`.
- `company_maturity`: `startup`, `scaleup`, `established`, `unknown`.
- `seniority`, `technical_demand`, `stretch`, plus `stretch_assessed_at`, `benchmark_ref` and a one-sentence internal `stretch_reason` when assessed.

### Internal vs external
**Never expose the stretch label, missing essentials or gap commentary in a CV, cover letter or message.** External materials choose truthful, relevant accomplishments and transferable work instead.
