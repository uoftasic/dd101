# DD101 — Intro to Digital Logic

Logic from first principles: yes/no, gates, and how they compose into anything.

The first course in the UofT ASIC Team digital track (`uoftasic`). Published docs live under `./docs`; lab packages, scripts, notebooks and data stay in the repo root. GitHub Pages needs no build step: Markdown, MathJax and images work as they are.

Org: [github.com/uoftasic](https://github.com/uoftasic)

## Live docs

**This course:** https://uoftasic.com/dd101/

**Education hub:** https://edu.uoftasic.com/

DD101 runs entirely in the browser, in nandgame, CircuitVerse and Falstad CircuitJS. Nothing in
this repo needs to be installed to take the course. `labs/` holds the printable worksheets and
the offline truth-table checkers; the site serves copies of the checkers from `docs/check/`.

The course home page, `docs/README.md`, has a numbered Course path that alternates guide pages
(`docs/guide/`, reading only) with labs (`docs/labs/`, where all the hands-on steps are).
`docs/_sidebar.md` lists the pages in the same order.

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
| `docs/guide/` | Yes | Guide pages: concepts and worked examples, no hands-on steps |
| `docs/labs/` | Yes | Lab *writeups*: the numbered steps and checks |
| `docs/check/` | Yes | Published copies of the lab checkers (`check.html`) |
| `labs/` | No | Lab packages (worksheets, offline checkers) |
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
