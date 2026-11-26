# CV library

Start here to browse the masters and approved tailored CVs. This is a **human-readable index**, not a second store of the files. Application status, track and tags live in [`roles.yaml`](../roles.yaml). Drafting, naming and format rules are in [`agents/cv.md`](../agents/cv.md).

## See a finished example

[`example/`](example/) holds a complete CV for an invented person: the Markdown source ([`cv.md`](example/cv.md)) and the PDF it builds ([Jordan Example - Product Manager (Example Co).pdf](<example/Jordan Example - Product Manager (Example Co).pdf>)). Every CV this system produces uses that layout. It also shows the writing rules in practice: a line under each employer saying what it is, lead bullets that carry the case, shorter bullets for less relevant roles.

## Masters (never overwrite when tailoring)

A master is your best general CV for one kind of role. Most people need one to three. Each is a Markdown file in the standard format (see `master-template.md`), built to PDF with `tools/build_cv.py`.

| Master | For | Source |
|---|---|---|
| {{name, for example "Product"}} | {{role families}} | {{file.md}} |

To create your first master: give an assistant your current CV and say "turn this into a master in the standard format, using cv/master-template.md". It should also propose evidence cards for `wins.md` from the bullets.

## Tailored CVs

| Employer / role | Track | Tags | CV | Application |
|---|---|---|---|---|

The approved tailored CV stays beside its vacancy in `applications/`. Link it here once approved.

## Naming and output

Application folder: `yyyy-mm-company-role/` (lower-case, hyphenated, stable). Submission PDF: the convention in `profile.md` (default `Your Name - [Role Name] (Company).pdf`), with a matching `.docx` only if an employer asks for one.
