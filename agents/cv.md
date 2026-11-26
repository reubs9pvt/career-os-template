# CV production and library playbook

For any AI assistant (Claude, ChatGPT, Codex, Cursor). Read `AGENTS.md`, the role's record in `roles.yaml`, and this guide **before** preparing or updating a CV.

This guide holds the standing rules: storage, naming, format, and how the user is described. Three companion files hold the rest:

| Task | Also read |
|---|---|
| Tailoring a CV to a vacancy | [`tailor.md`](tailor.md), then [`review.md`](review.md) |
| Writing, editing or rating any CV text | [`review.md`](review.md) |
| Getting a fact out of the user's work environment | [`extract.md`](extract.md) |

## Storage model

- **Canonical evidence:** `wins.md`, the masters in `cv/`, and verified corrections from the user. Never fabricate results, tenure, technical depth, management, awards, certifications or role ownership.
- **One folder per application:** `applications/yyyy-mm-company-role/`. Never organise application folders by role type; a job can span several tracks.
- **One editable source per tailored CV:** `cv.md` in the application folder.
- **Outputs:** the approved, selectable-text PDF in the same folder; DOCX only when an employer asks or manual edits matter. Keep `jd.md` and a brief `notes.md` with it.
- **Index, don't duplicate:** the `roles.yaml` entry is authoritative for `track`, `tags`, `cv` paths and status. `cv/README.md` is a browsable index.
- **No premature "submitted":** CV `state: prepared` and application `status: shortlisted` until the user confirms submission; then preserve the exact submitted PDF.

## Two-level tagging

One primary `track` plus 1 to 3 broad `tags` per role in `roles.yaml`.

- **Tracks** name the primary role family, for example `product-management`, `data-analytics`, `software-engineering`, `operations`, `consulting`, `design`. Add tracks as the user's search needs them.
- **Tags** are broad focus categories, lower-case slugs, for example `ai`, `product`, `engineering`, `data`, `strategy`, `operations`. Overlap is intentional (`[ai, product]`). Do not tag tools, industries, company stage or working pattern; those go in other fields.

Example:

```yaml
- id: 2026-01-example-product-manager
  company: Example
  title: Product Manager
  track: product-management
  tags: [product]
  status: shortlisted
  cv:
    source: applications/2026-01-example-product-manager/cv.md
    pdf: "applications/2026-01-example-product-manager/Your Name - Product Manager (Example).pdf"
    state: prepared
```

## Naming conventions

- **Repository folder:** `yyyy-mm-company-role`, lower-case, hyphenated, stable once created.
- **Employer-facing PDF:** the convention in `profile.md` (default `Your Name - [Role Name] (Company).pdf`). Use the actual vacancy title, adjusting only characters the filesystem forbids. A Word file uses the same stem with `.docx`.
- Avoid `ChatGPT`, `AI_generated`, `final_FINAL`, `v7` or build notes in a submission filename.
- Use Git history for revisions; keep a separate copy only of the exact version actually submitted.

## Narrative construction and evidence selection

- Read the JD for the real responsibilities and employer context, then [`experience.md`](../experience.md) for the story map. Retrieve only the **3 to 6 most relevant cards** in `wins.md` plus the right master.
- Choose a clear through-line for the vacancy. Select examples by **contribution, decision or method, outcome**. Change emphasis, selection and order per application; never the facts.
- **Internal stretch assessments are not external copy.** Never mention gaps or stretch ratings in a CV, cover letter or message.
- Record the evidence IDs used in the application's `notes.md`, so another assistant can revise consistently.
- Keep confidential client information, internal process detail and unverified measurements out of submitted material.

## Drafting workflow and quality gate

1. Read the verified JD, `profile.md`, the relevant cards, the closest master and any application notes. Save a JD snapshot if the application is being pursued.
2. Choose the master by **substance**, not title. Tailor emphasis, order, wording and selection; do not clone a CV with swapped keywords.
3. Lead with the most relevant work and outcomes that can be substantiated. Distinguish contribution from ownership: coordinating engineers is not managing them; working on a product is not owning it.
4. Concise, scannable bullets, a brief profile and standard headings. Generally one and a half to two pages. Cut weak content before shrinking text.
5. Validate every employer, official title, date, skill and number against approved sources; mark uncertainty for review.
6. Export a *real text* PDF. Check every page by eye, selectable text and copy order, contact details, pagination and section breaks. Avoid image-only CVs, multi-column layouts, tables for experience, icons, and key details in headers or footers.
7. Ask the user to approve substantive claims and the final version. Record `cv.source`, `cv.pdf` and `cv.state` in `roles.yaml` and update `cv/README.md`. Never submit for the user.

## AI-assisted writing and ATS

- Common applicant tracking systems accept text-based PDF and DOCX; follow the actual form.
- There is no universal ATS rule that rejects a CV for its filename. The real risks are unparseable files, inconsistent dates, invented achievements, generic prose and poor fit.
- Before submission, check the file has the intended title and author properties and contains no prompts, comments, tracked changes or internal notes.

## Trusting the user's account

When the user says they did, owned or were responsible for something, take it as true and write it at that strength. Record it in `wins.md` as their firsthand account. Ask only when:
- the wording depends on a detail they have not given (what a feature does, what a figure counted), or
- their account conflicts with something already recorded; say what conflicts and ask which is right.

A figure still needs a stated basis before it goes into a submitted CV.

## Standard format

Every CV uses one format, set by `cv/master-template.md` and `tools/build_cv.py`.

- **Header:** the name, then the contact line directly under it. No tagline or headline under the name.
- **Name in title case**, typed that way in the source. Application forms autofill from the PDF text, so styled capitals carry through.
- **Sections, in order:** Profile, Core Capabilities, Professional Experience, any independent project section, Education.
- **Each role:** employer, official title and dates on one line; one italic line saying what the employer is; then bullets.
- **Build:** write `cv.md` in the application folder and run `python3 tools/build_cv.py cv.md "<file name per profile.md>.pdf"`. Add `--page letter` for a US employer (A4 is the default). The script keeps short roles together across a page break and refuses a tagline or an em dash. Do not hand-style a CV or use another generator.
- **Format checks:** the builder checks the format on every build. Errors stop it; warnings are printed. A CV is not ready while warnings remain, unless the user has accepted them, and the review report lists any accepted ones.
- **Delivering a CV:** always hand over the PDF under its naming-convention file name, never as `cv.pdf`.
- If the user prefers a different layout, record it here as a rule and adapt the template once, rather than styling each CV by hand.

## Contact line

Taken from "Contact line for CVs" in `profile.md`. If it includes LinkedIn, check before a CV is marked ready that its titles and dates do not contradict the LinkedIn profile; if that has not been checked, say so.

## Describing the user

Follow "Words never to use about me" in `profile.md`. Never imply a qualification, title or status the user does not hold.

## Titles, positioning and LinkedIn

- **Official titles are recorded exactly** as the employer would confirm them. Background screening checks this.
- **A descriptor goes on the line under the title, never in the title**, and only when it describes work actually done and the user approves the wording.
- **The profile is positioning.** It may name the target function as a capability but must not state or imply a title that was not held.
- **Emphasis is free; facts are not.**
- **A CV must not contradict LinkedIn** on employer, title or dates. When a tailored CV uses framing LinkedIn does not support, flag it and propose the LinkedIn edit for the user to make.
