# Updating your copy from the template

Your copy was made from `reubs9pvt/career-os-template` and does not receive later improvements automatically. To update, say to Claude: **"Update career-os from the template."** The assistant follows the steps below. You can also follow them yourself.

## Which files are which

Updates touch only the **framework**. Your **records** are never changed by an update.

| Kind | Files | How an update treats them |
|---|---|---|
| Records (yours) | `profile.md`, `criteria.md` values, `wins.md`, `skills.md`, `experience.md`, `development.md`, `roles.yaml`, `watchlist.yaml`, `application-details.md`, `learning-log.md`, `inbox-log.md`, `cv/` masters, `applications/`, `stories/` entries, `benchmarks/` snapshots | Never touched |
| Framework you may have customised | `AGENTS.md`, `README.md`, `agents/*.md` (especially the approved examples in `agents/review.md` and lessons in `agents/tailor.md`), the structure of `criteria.md` and `SETUP.md` | Merged by hand: template changes are added, your own edits and ticks are kept |
| Framework you normally leave alone | `tools/`, `plugin/`, `cv/master-template.md`, `cv/example/`, the `README.md` files inside folders, `VERSION`, `CHANGELOG.md`, `UPDATING.md` | Replaced with the template version, unless you changed them (check `git log` for the file); then merged by hand |
| Generated | `dashboard/index.html` | Rebuilt after the update |

## Steps for the assistant

1. Pull the user's repository and check `git status` is clean.
2. Add the template as a remote if it is not there, and fetch it:
   `git remote add template https://github.com/reubs9pvt/career-os-template` then `git fetch template main`.
3. Compare `VERSION` with `git show template/main:VERSION`. If they match, say the copy is up to date and stop.
4. Read `git show template/main:CHANGELOG.md` and summarise for the user, in a few lines, what changed since their version.
5. List the framework files that differ: `git diff --stat HEAD template/main -- AGENTS.md README.md SETUP.md UPDATING.md CHANGELOG.md VERSION agents tools plugin cv/master-template.md cv/example dashboard/README.md stories/README.md benchmarks/README.md applications/README.md`. (The histories are unrelated, so compare files, never `git merge`.)
6. For each file, apply the update as the table says. To replace: `git checkout template/main -- <path>`. To merge by hand: read both versions, add the template's new or changed rules, and keep every edit, example, lesson and tick the user made. When a template change conflicts with a rule the user set, keep the user's rule and tell them.
7. Delete files the changelog says were removed, but only if they are framework files.
8. Set `VERSION` to the template's version, run `python3 tools/build_dashboard.py`, and run `python3 tools/build_cv.py` on one existing CV source to check nothing broke.
9. Commit on a branch as `update: template <version>` and open a pull request (rule 12 in `AGENTS.md`), then report what changed and anything that needs the user's decision.

Never copy anything from the user's records into the template, and never push to the template repository.
