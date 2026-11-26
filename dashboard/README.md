# Career OS dashboard

The browser dashboard in `index.html` is a presentation layer, **not the source of truth**. Canonical records live in:

- `roles.yaml` for every pursued role, major stages and latest status;
- `wins.md` for verified or pending career achievements;
- `skills.md` for the evidence-based skill map;
- `profile.md` and `criteria.md` for current direction and screening rules.

The files `applications.json`, `wins.json`, `skills.json` and `setup.json` are **derived snapshots**. Refresh the affected snapshot whenever an assistant successfully commits a canonical update. Otherwise, treat the snapshot as potentially stale and read the canonical file. Avoid hand-editing the dashboard instead of the source data.

The current `index.html` is designed for an artifact renderer using `dash.*` methods and platform CSS variables; it is **not yet a self-contained browser application**. Do not promise a live automatically synchronised dashboard without an implemented publishing/update mechanism.

## Planned filters and visual labels

The canonical `roles.yaml` fields support filters by **Role Focus** (broad tags), **Employer Type**, **Company Maturity**, **Seniority**, **Career Stretch** and **Application Status**. Dashboard JSON includes matching presentation snapshots but does not yet implement these interactive filters. Store machine-readable slugs (for example `ai`, `product`, `significant-stretch`) and display **AI**, **Product** and **Significant Stretch** in user-facing text. Use **Unassessed** when a JD or current benchmark is insufficient; do not silently invent readiness levels.

A future standalone interface should derive its views from canonical files and preserve privacy of the repository. Do not expose a private GitHub access token in frontend code or claim this artifact dashboard writes to GitHub.
