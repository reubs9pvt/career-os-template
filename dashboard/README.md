# Career OS dashboard

`index.html` is a read-only overview of the records: live processes, top roles found, skills by evidence, wins that still need evidence, and setup items left. It is **not the source of truth**; it is generated from `roles.yaml`, `wins.md`, `skills.md` and `SETUP.md`.

## Building it

```
pip install pyyaml        # once
python3 tools/build_dashboard.py
```

This writes `dashboard/index.html` with the data inside it, so it opens in any browser with no server or internet connection. The page shows when it was built.

## Keeping it current

Rebuild after records change. Assistants rebuild it as part of any commit that changes `roles.yaml`, `wins.md`, `skills.md` or `SETUP.md`, so the copy in the repository matches the records. Never edit `index.html` by hand; change the records and rebuild.

## Privacy

The page contains your pipeline and evidence. Keep it in your private repository; do not publish it.
