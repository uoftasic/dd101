# Scripts

Utilities for **DD101 — Intro to Digital Logic** under the UofT ASIC org (`uoftasic`).

## Entry points

| Script | Purpose |
|--------|---------|
| `hello.py` | Smoke-check that Python runs in this clone |
| `init-template.py` | Fill `dd101` / title / description after using the template |
| `build-truth-table-checkers.py` | Writes the offline `check.html` checker into each lab package (`labs/*/check.html`). Re-run it after editing and commit the output. It does not write `docs/check/`; copy each file there too, because that is the copy the site serves. |
| `check-gate-card.py` | Checks the wiring lists and gate counts on `docs/reference/the-gates.md`: simulates all seven NAND constructions on all four rows, and finds the minimum NAND count for each gate by exhaustive search. Standard library only. `--break` mis-wires the XOR on purpose so students can read a FAIL. |

## Usage

```bash
# From repo root
python3 scripts/hello.py

# Regenerate labs/*/check.html — every reference answer is computed, not typed
python3 scripts/build-truth-table-checkers.py

# Check the gate card. Exit 0 and "PASS ..." means the card matches.
python3 scripts/check-gate-card.py
python3 scripts/check-gate-card.py --break     # exit 1, one MISMATCH, on purpose

python3 scripts/init-template.py \
  --id dd103 \
  --title "DD103 — RTL on FPGAs & ASICs" \
  --description "RTL on FPGAs and open-source ASIC flows"
```

## Conventions

- Prefer Python; HDL tooling belongs in `labs/` or the shared workbench.
- No secrets in the repo; use `.env.example` if configuration is needed.
- Document new scripts here when you add them.
