#!/usr/bin/env python3
"""Build dashboard/index.html: a self-contained, read-only overview of the career-os records.

Usage:
    python3 tools/build_dashboard.py

Reads roles.yaml, wins.md, skills.md and SETUP.md and writes one HTML file with the data
inside it, so it opens in any browser with no server and no internet connection. Rebuild it
after records change; the page shows when it was built. Needs PyYAML (pip install pyyaml).
"""
import datetime, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dashboard", "index.html")
ACTIVE = ["offer", "final", "interviewing", "applied", "shortlisted"]
LABEL = {"offer": "Offer", "final": "Final stage", "interviewing": "Interviewing",
         "applied": "Applied", "shortlisted": "Shortlisted", "found": "Found"}


def read(name):
    p = os.path.join(ROOT, name)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def load_roles():
    try:
        import yaml
    except ImportError:
        raise SystemExit("PyYAML is needed: pip install pyyaml")
    data = yaml.safe_load(read("roles.yaml") or "{}") or {}
    roles = [r for r in (data.get("roles") or []) if isinstance(r, dict)]
    return [r for r in roles if not str(r.get("id", "")).startswith("2026-01-example")]


def load_wins():
    wins, cur, fenced = [], None, False
    for line in read("wins.md").split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            cur = {"title": line[3:].strip(), "id": "", "outcome": "", "evidence": "", "check": ""}
            wins.append(cur)
        elif cur is not None:
            m = re.match(r"-\s*(ID|Outcome|Evidence|Claim check):\s*(.*)", line.strip())
            if m:
                cur[{"ID": "id", "Outcome": "outcome", "Evidence": "evidence", "Claim check": "check"}[m.group(1)]] = m.group(2).strip()
    return [w for w in wins if w["id"] and not w["id"].startswith("EXAMPLE")]


def load_skills():
    rows = []
    for line in read("skills.md").split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) >= 4 and cells[0] not in ("Skill", "") and not set(cells[0]) <= set("-: ") and "{{" not in cells[0]:
            rows.append({"skill": cells[0], "strength": cells[1], "evidence": cells[2], "next": cells[3]})
    return rows


def load_setup():
    text = read("SETUP.md")
    must = text.split("## Optional")[0]
    items = re.findall(r"- \[( |x|X)\] (.+)", must)
    return [(done.strip().lower() == "x", re.sub(r"\*\*|`", "", label)) for done, label in items]


def e(x):
    return html.escape("" if x is None else str(x))


def table(headers, rows):
    if not rows:
        return '<p class="empty">Nothing yet.</p>'
    head = "".join("<th>%s</th>" % e(h) for h in headers)
    body = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return '<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, body)


def main():
    roles, wins, skills, setup = load_roles(), load_wins(), load_skills(), load_setup()
    active = sorted([r for r in roles if r.get("status") in ACTIVE], key=lambda r: ACTIVE.index(r["status"]))
    found = sorted([r for r in roles if r.get("status") == "found"], key=lambda r: -(r.get("score") or 0))[:10]
    weak = [w for w in wins if "TODO" in w["outcome"] or not w["outcome"] or (w["check"] and w["check"].lower() != "none")]
    done = sum(1 for d, _ in setup if d)

    tiles = [
        (len(active), "Live processes"),
        (sum(1 for r in active if r["status"] in ("final", "offer")), "At final stage or offer"),
        (len(wins), "Wins logged"),
        (len(weak), "Wins needing evidence"),
        ("%d/%d" % (done, len(setup)) if setup else "-", "Setup must-dos done"),
    ]
    tiles_html = "".join('<div class="tile"><span class="n">%s</span><span class="l">%s</span></div>' % (e(n), e(l)) for n, l in tiles)

    pipeline = table(["Company", "Role", "Status", "Latest", "Next action", "Updated"], [
        ['<b>%s</b>' % e(r.get("company")), e(r.get("title")), '<span class="pill">%s</span>' % e(LABEL.get(r["status"], r["status"])),
         e(r.get("latest")), e(r.get("next_action")), e(r.get("last_update"))] for r in active])
    found_html = table(["Priority", "Company", "Role", "Odds", "Verified"], [
        [e(r.get("score")), '<b>%s</b>' % e(r.get("company")), e(r.get("title")), e(r.get("odds")), e(r.get("verified"))] for r in found])
    skills_html = table(["Skill", "Strength", "Evidence", "Next proof point"], [
        ['<b>%s</b>' % e(s["skill"]), e(s["strength"]), e(s["evidence"]), e(s["next"])] for s in skills])
    weak_html = table(["Win", "ID", "Still needs"], [
        [e(w["title"]), e(w["id"]), e("Outcome" if ("TODO" in w["outcome"] or not w["outcome"]) else w["check"])] for w in weak])
    setup_left = [l for d, l in setup if not d]
    setup_html = ("<ul>%s</ul>" % "".join("<li>%s</li>" % e(l) for l in setup_left)) if setup_left else '<p class="empty">All must-do items are done.</p>'

    built = datetime.datetime.now().strftime("%d %b %Y, %H:%M")
    page = TEMPLATE % {"tiles": tiles_html, "pipeline": pipeline, "found": found_html, "skills": skills_html,
                       "weak": weak_html, "setup": setup_html, "built": e(built)}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(page)
    print("wrote", os.path.relpath(OUT, ROOT))


TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Career OS</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; background: #fff; color: #000; font: 15px/1.45 -apple-system, "Segoe UI", Inter, Arial, sans-serif; }
main { max-width: 1100px; margin: 0 auto; padding: 32px 20px 48px; display: flex; flex-direction: column; gap: 20px; }
h1 { font-size: 28px; margin: 0; }
.sub { color: #555; margin: 4px 0 0; font-size: 13px; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); border: 1px solid #000; border-radius: 8px; }
.tile { padding: 16px; border-left: 1px solid #ddd; display: flex; flex-direction: column; gap: 4px; }
.tile:first-child { border-left: 0; }
.n { font-size: 28px; font-weight: 600; font-variant-numeric: tabular-nums; }
.l { font-size: 13px; color: #555; }
.card { border: 1px solid #ddd; border-radius: 8px; padding: 18px; }
.card h2 { font-size: 17px; margin: 0 0 4px; }
.note { font-size: 13px; color: #555; margin: 0 0 12px; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 20px; }
.scroll { overflow-x: auto; }
table { width: 100%%; border-collapse: collapse; font-size: 14px; }
th { text-align: left; font-size: 12px; font-weight: 600; color: #555; border-bottom: 1px solid #000; padding: 0 10px 6px 0; white-space: nowrap; }
td { border-bottom: 1px solid #eee; padding: 8px 10px 8px 0; vertical-align: top; }
.pill { display: inline-block; border: 1px solid #000; border-radius: 999px; padding: 0 8px; font-size: 12px; white-space: nowrap; }
.empty { color: #555; margin: 0; }
ul { margin: 0; padding-left: 18px; }
</style></head><body><main>
<header><h1>Career OS</h1><p class="sub">Read-only view of the records. Built %(built)s; rebuild with <code>python3 tools/build_dashboard.py</code> after changes.</p></header>
<section class="tiles">%(tiles)s</section>
<section class="card"><h2>Pipeline</h2><p class="note">Live processes, closest to a decision first.</p>%(pipeline)s</section>
<section class="card"><h2>Top roles found</h2><p class="note">Unapplied roles from the scan, by priority.</p>%(found)s</section>
<div class="grid">
<section class="card"><h2>Skills by evidence</h2><p class="note">Strength comes from wins, not self-rating.</p>%(skills)s</section>
<section class="card"><h2>Wins needing evidence</h2><p class="note">A win without an outcome or with an open claim check is weaker on a CV.</p>%(weak)s</section>
</div>
<section class="card"><h2>Setup still to do</h2><p class="note">Must-do items from SETUP.md.</p>%(setup)s</section>
</main></body></html>
"""

if __name__ == "__main__":
    main()
