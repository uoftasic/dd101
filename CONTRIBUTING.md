# Contributing

Thanks for improving materials for the **UofT ASIC Team**.

## After creating a course from this template

1. Run `scripts/init-template.py` with `--id`, `--title`, and `--description` (org is always `uoftasic`).
2. Enable GitHub Pages with **Settings → Pages → Source: GitHub Actions**, so that `.github/workflows/site.yml` can build and deploy the site.
3. Prefer repo names that match course ids (`dd103`, `ic101`, …).

See [TEMPLATE.md](TEMPLATE.md).

## Placeholders

These three tokens are the only placeholders, and `scripts/init-template.py` fills them in:

| Token | Example |
|-------|---------|
| `dd101` | `dd103` |
| `DD101 — Intro to Digital Logic` | `DD103 — RTL on FPGAs & ASICs` |
| `Build logic circuits in browser simulators, from a single NAND gate up to a full adder.` | `RTL synthesis intro with Yosys` |

## Conventions

| Item | Convention |
|------|------------|
| Org | `uoftasic` |
| Default branch | `main` |
| Docs pages | kebab-case `.md` under `docs/` |
| Lab IDs | `lab-NN-short-name` |
| Adding a doc page | add `.md` under `docs/`, add it to the sidebar in `docs/_quarto.yml` and the chapters in `docs/_quarto-pdf.yml` |
| Adding a lab | `labs/<id>/` + `docs/labs/<id>-overview.md` + a row in the Course path table on `docs/index.md` + sidebar entry in `docs/_quarto.yml` (and a chapter in `docs/_quarto-pdf.yml`) in the same order |
| Course path rows | columns `\| # \| \| What \| Time \|`; plain Read / Do; Do rows are `[Lab NN: Title](labs/...)` plus one sentence on what the student does; row times add up to the course total on the home page |
| Lab titles | `# Lab NN: Title` in the writeup, and the same text in the sidebar (`docs/_quarto.yml`) and the Course path |
| Binaries | small images in `docs/assets/`; large data → Git LFS or external |

## Docs vs labs

- **`docs/`**: the published site. Guide pages in `docs/guide/` are reading only; every hands-on step lives in a lab *writeup* in `docs/labs/`. Each writeup ends with Finishing (You're done when, Questions with collapsed answers, Submit), then Going further (optional), then the "Next on the Course path" line. Troubleshooting tables and message catalogues go on the reference pages in `docs/reference/`.
- **`labs/`**: lab packages (here, worksheets and offline checkers). Each `labs/<id>/README.md` links to its writeup on the site.
- **`scripts/`**: utilities; list entry points in `scripts/README.md`.

Do not put grades, solution keys, or PII under `docs/`, because everything there is published. Put solution keys in `labs/**/solutions/` instead, and gitignore them on student forks when needed.

## Local docs preview

```bash
quarto preview docs
```

This serves a live preview of the site at http://localhost:4200.

## Pull requests

Keep each pull request focused on one change. For a doc-only PR, check the navigation and the math in a local preview when you can. A pull request that changes `docs/` runs two checks in CI:

- `.github/workflows/site.yml` renders the site with Quarto and runs `scripts/check_site.py` on it, which checks that every local link, image and `#anchor` resolves.
- `.github/workflows/docs-link-check.yml` runs lychee over the Markdown under `docs/`, which also checks external links, and checks that every image a page references exists on disk.
