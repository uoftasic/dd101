# Contributing

Thanks for improving materials for the **UofT ASIC Team**.

## After creating a course from this template

1. Run `scripts/init-template.py` with `--id`, `--title`, and `--description` (org is always `uoftasic`).
2. Enable GitHub Pages: branch `main`, folder `/docs`.
3. Prefer repo names that match course ids (`dd103`, `ic101`, …).

See [TEMPLATE.md](TEMPLATE.md).

## Placeholders

Only these three are fillable:

| Token | Example |
|-------|---------|
| `dd101` | `dd103` |
| `DD101 — Intro to Digital Logic` | `DD103 — RTL on FPGAs & ASICs` |
| `Logic from first principles: yes/no, gates, and how they compose into anything.` | `RTL synthesis intro with Yosys` |

## Conventions

| Item | Convention |
|------|------------|
| Org | `uoftasic` |
| Default branch | `main` |
| Docs pages | kebab-case `.md` under `docs/` |
| Lab IDs | `lab-NN-short-name` |
| Adding a doc page | add `.md` under `docs/`, link in `docs/_sidebar.md` |
| Adding a lab | `labs/<id>/` + `docs/labs/<id>-overview.md` + a row in the Course path table on `docs/README.md` + sidebar entry in the same order |
| Course path rows | columns `\| # \| \| What \| Time \|`; plain Read / Do; Do rows are `[Lab NN: Title](labs/...)` plus one sentence on what the student does; row times add up to the course total on the home page |
| Lab titles | `# Lab NN: Title` in the writeup, and the same text in the sidebar and the Course path |
| Binaries | small images in `docs/assets/`; large data → Git LFS or external |

## Docs vs labs

- **`docs/`**: the published site. Guide pages in `docs/guide/` are reading only; every hands-on step lives in a lab *writeup* in `docs/labs/`. Each writeup ends with Finishing (You're done when, Questions with collapsed answers, Submit), then Going further (optional), then the "Next on the Course path" line. Troubleshooting tables and message catalogues go on the reference pages in `docs/reference/`.
- **`labs/`**: lab packages (here, worksheets and offline checkers). Each `labs/<id>/README.md` links to its Docsify writeup.
- **`scripts/`**: utilities; list entry points in `scripts/README.md`.

Do not put grades, solution keys, or PII under `docs/`. Prefer `labs/**/solutions/` and gitignore them on student forks when needed.

## Local docs preview

```bash
npx docsify-cli serve docs
```

## Pull requests

Keep changes focused. For doc-only PRs, check navigation and math locally when practical. Optional CI may link-check `docs/**`.
