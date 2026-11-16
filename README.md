# DD101 — Intro to Digital Logic

Build logic circuits in browser simulators, from a single NAND gate up to a full adder.

DD101 is the first course in the UofT ASIC Team's digital track (`uoftasic`). The site students read is built from `docs/` with Quarto and published on GitHub Pages, and the lab packages, scripts, notebooks and data are in the repo root.

Org: [github.com/uoftasic](https://github.com/uoftasic)

## Live docs

**This course:** https://uoftasic.com/dd101/

**Education hub:** https://edu.uoftasic.com/

DD101 runs entirely in the browser, in nandgame, CircuitVerse and Falstad CircuitJS. Nothing in
this repo needs to be installed to take the course. `labs/` holds the printable worksheets and
the offline truth-table checkers; the site serves copies of the checkers from `docs/check/`.

The course home page, `docs/index.md`, has a numbered Course path that alternates guide pages
(`docs/guide/`, reading only) with labs (`docs/labs/`, where all the hands-on steps are). The
sidebar in `docs/_quarto.yml` and the course PDF's chapters in `docs/_quarto-pdf.yml` list the
pages in the same order.

## Quick start

```bash
git clone https://github.com/uoftasic/dd101.git
cd dd101

# Docs (requires Quarto 1.11: https://quarto.org/docs/get-started/)
quarto preview docs                            # → http://localhost:4200
quarto render docs --profile pdf --to typst    # whole course as one PDF in docs/_book/

# Regenerate the offline truth-table checkers shipped in labs/
python3 scripts/build-truth-table-checkers.py
```

Tool-heavy courses that need IIC-OSIC-TOOLS / SKY130 should document the team workbench setup in-course rather than bundling Docker in every repo.

## Layout

| Path | On Pages? | Purpose |
|------|-----------|---------|
| `docs/` | **Yes** | Human-facing Quarto site (`docs/_quarto.yml`) |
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
| Source | GitHub Actions |

On every push to `main` that changes `docs/`, `.github/workflows/site.yml` renders the site with Quarto, checks its links and anchors with `scripts/check_site.py`, and deploys `docs/_site`. The deployed site includes a PDF of every page and the whole course as one PDF (`dd101-course.pdf`, linked from the navbar). Pull requests get the same build and check, without the deploy.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) — Copyright UofT ASIC Team / `uoftasic`
