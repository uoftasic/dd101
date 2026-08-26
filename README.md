# DD101 — Intro to Digital Logic

Logic from first principles: yes/no, gates, and how they compose into anything.

The first course in the UofT ASIC Team digital track (`uoftasic`). Published docs live under `./docs`; runnable labs, scripts, notebooks, and data stay in the repo root. Zero build for GitHub Pages — Markdown, MathJax, and images work out of the box.

Org: [github.com/uoftasic](https://github.com/uoftasic)

## Live docs

**This course:** https://uoftasic.com/dd101/

**Education hub:** https://edu.uoftasic.com/

DD101 runs entirely in the browser — nandgame, CircuitVerse and Falstad CircuitJS. Nothing in
this repo needs to be installed to take the course; `labs/` holds the printable worksheets and
the offline truth-table checkers, which are also served from the site above.

## Template provenance

DD101 was created from [uoftasic/course-template](https://github.com/uoftasic/course-template).
The rest of this file is the template's own bootstrap documentation, kept for maintainers.

1. On [uoftasic/course-template](https://github.com/uoftasic/course-template), click **Use this template** → create a repo named after the course id (e.g. `dd103`, `serdes-lab`).
2. Clone and bootstrap:

```bash
python3 scripts/init-template.py \
  --id dd101 \
  --title "DD101 — Intro to Digital Logic" \
  --description "Logic from first principles: yes/no, gates, and how they compose into anything."
```

3. Enable **Settings → Pages → Deploy from a branch → `main` / `/docs`**.

See [TEMPLATE.md](TEMPLATE.md) for the checklist. Org is always `uoftasic` — only course id / title / description are filled in.

## Quick start

```bash
git clone https://github.com/uoftasic/dd101.git
cd dd101

# Docs (requires Node.js)
npx docsify-cli serve docs
# → http://localhost:3000

# Regenerate the offline truth-table checkers shipped in labs/
python3 scripts/build-truth-table-checkers.py
```

Tool-heavy courses that need IIC-OSIC-TOOLS / SKY130 should document the team workbench setup in-course rather than bundling Docker in every repo.

## Layout

| Path | On Pages? | Purpose |
|------|-----------|---------|
| `docs/` | **Yes** | Human-facing Docsify site |
| `docs/labs/` | Yes | Lab *writeups* (procedure, theory) |
| `labs/` | No | Runnable packages (HDL, Python, data, graders) |
| `scripts/` | No | Team utilities / automation |
| `notebooks/` | No | Exploratory / assignment notebooks |
| `data/`, `figures/` | No | Shared datasets / source figures |

## GitHub Pages

| Setting | Value |
|---------|--------|
| Source | Deploy from a branch |
| Branch | `main` |
| Folder | `/docs` |

No Actions deploy step is required for the baseline Docsify site.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) — Copyright UofT ASIC Team / `uoftasic`
