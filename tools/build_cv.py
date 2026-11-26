#!/usr/bin/env python3
"""Render a CV written in Markdown to the standard CV format (HTML, then PDF via headless Chrome).

Usage:
    python3 tools/build_cv.py SOURCE.md "Your Name - Role Name (Company).pdf" [--page a4|letter]

Source format (see cv/master-template.md):
    # Name (title case, e.g. # Your Name)
    contact line (items separated by " • " or " | ")
    ## SECTION HEADING
    plain paragraph, or **Label:** text
    ### Employer | Job Title | Dates
    *one line saying what the employer is*
    - bullet

There is no tagline under the name: the contact line follows the name directly.
"""
import html, re, subprocess, sys, tempfile, os, shutil

CSS = """
@page { size: %(page)s; margin: 0.6in 0.65in; }
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { font-family: "Inter", Arial, sans-serif; font-size: 9.6pt; line-height: 1.38; color: #000; background: #fff; margin: 0; }
h1 { font-size: 21pt; font-weight: 700; letter-spacing: 0.04em; margin: 0 0 3pt; }
.contact { color: #333; font-size: 9pt; margin-bottom: 8pt; }
.contact a { color: inherit; text-decoration: none; }
h2 { font-size: 9.6pt; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; border-bottom: 1px solid #000; padding-bottom: 2pt; margin: 11pt 0 5pt; break-after: avoid; }
p { margin: 0 0 4pt; }
.role { display: flex; justify-content: space-between; font-weight: 700; margin: 7pt 0 1pt; break-after: avoid; }
.role .dates { font-weight: 400; color: #333; white-space: nowrap; }
.desc { font-style: italic; color: #333; margin-bottom: 2pt; break-after: avoid; }
ul { margin: 2pt 0 0; padding-left: 13pt; }
li { margin-bottom: 2.5pt; }
li, .role { break-inside: avoid; }
.job { break-inside: avoid; }
.cap b { font-weight: 700; }
"""

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", t)
    return t

def render(md, page):
    lines = [l.rstrip() for l in md.split("\n")]
    out, in_ul, seen_name, seen_contact = [], False, False, False
    job_at = [None]
    def close():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>"); in_ul = False
    def close_job():
        # Keep a short role together on one page; a long role is allowed to break between bullets.
        if job_at[0] is not None:
            block = out[job_at[0]:]
            if sum(1 for x in block if x.startswith("<li>")) <= 4:
                out.insert(job_at[0], '<div class="job">'); out.append("</div>")
            job_at[0] = None
    for l in lines:
        s = l.strip()
        if not s or s.startswith("<!--"):
            continue
        if s.startswith("# "):
            close(); out.append("<h1>%s</h1>" % inline(s[2:])); seen_name = True; continue
        if seen_name and not seen_contact and not s.startswith("#"):
            if re.fullmatch(r"\*\*[^:]+\*\*", s):
                raise SystemExit("Tagline under the name found; remove it. The contact line follows the name directly.")
            parts = [p.strip() for p in re.split(r"\s[•|]\s", s)]
            parts = ['<a href="https://www.%s/">%s</a>' % (p, p) if p.startswith("linkedin.com/") else inline(p) for p in parts]
            out.append('<div class="contact">%s</div>' % " &nbsp;•&nbsp; ".join(parts)); seen_contact = True; continue
        if s.startswith("## "):
            close(); close_job(); out.append("<h2>%s</h2>" % inline(s[3:])); continue
        if s.startswith("### "):
            close(); close_job(); job_at[0] = len(out)
            parts = [p.strip() for p in s[4:].split(" | ")]
            dates = parts.pop() if len(parts) > 1 else ""
            out.append('<div class="role"><span>%s</span><span class="dates">%s</span></div>' % (" &nbsp;|&nbsp; ".join(inline(p) for p in parts), inline(dates))); continue
        if s.startswith("- "):
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append("<li>%s</li>" % inline(s[2:])); continue
        close()
        if re.fullmatch(r"\*[^*].*[^*]\*", s):
            out.append('<div class="desc">%s</div>' % inline(s[1:-1])); continue
        cls = ' class="cap"' if s.startswith("**") else ""
        out.append("<p%s>%s</p>" % (cls, inline(s)))
    close(); close_job()
    name = re.search(r"<h1>(.*?)</h1>", "\n".join(out))
    title = (name.group(1).title() if name else "CV") + " CV"
    return '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>%s</title>\n<style>%s</style></head><body>\n%s\n</body></html>\n' % (title, CSS % {"page": page}, "\n".join(out))

def main():
    argv = sys.argv[1:]
    page = "letter" if any(a.lower() in ("letter", "--page=letter") for a in argv) else "A4"
    args, skip = [], False
    for a in argv:
        if skip:
            skip = False
            continue
        if a == "--page":
            skip = True
            continue
        if not a.startswith("--"):
            args.append(a)
    if len(args) != 2:
        raise SystemExit(__doc__)
    src, pdf = args
    text = "\n".join(l for l in open(src).read().split("\n") if not l.strip().startswith("<!--"))
    if "—" in text:
        raise SystemExit("Em dash found in %s; remove it." % src)
    doc = render(text, page)
    tmp = tempfile.mkdtemp()
    h = os.path.join(tmp, "cv.html"); open(h, "w").write(doc)
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        out_html = os.path.splitext(pdf)[0] + ".html"; shutil.copy(h, out_html)
        raise SystemExit("Chrome not found. Wrote %s; open it and print to PDF." % out_html)
    subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + os.path.abspath(pdf), h], check=True, capture_output=True)
    print("wrote", pdf)

if __name__ == "__main__":
    main()
