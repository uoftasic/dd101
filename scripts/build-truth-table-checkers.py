#!/usr/bin/env python3
"""Generate the DD101 offline truth-table checkers.

DD101 is a browser course: there is no container, no Python, no `make`. The
verdict mechanism therefore has to be a file a student can double-click. This
script writes one self-contained `check.html` into each lab package that needs
one — no network, no CDN, no build step, opens from `file://`.

    python3 scripts/build-truth-table-checkers.py

Every table below is generated from arithmetic, not typed by hand, so the
reference answers cannot drift from the ones printed in `docs/labs/`.
Re-run this script after editing and commit the result.
"""

from __future__ import annotations

import itertools
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# Reference logic. Everything a student is asked to fill in is computed here.
# ---------------------------------------------------------------------------

def rows(n: int) -> list[list[int]]:
    return [list(bits) for bits in itertools.product([0, 1], repeat=n)]


def spec(sid, title, inputs, outputs, fn, why=None, note=None):
    combos = rows(len(inputs))
    expect = [list(fn(*c)) for c in combos]
    s = {
        "id": sid,
        "title": title,
        "inputs": inputs,
        "outputs": outputs,
        "rows": combos,
        "expect": expect,
    }
    if note:
        s["note"] = note
    s["why"] = [why(c, e) if why else "" for c, e in zip(combos, expect)]
    return s


NAND = spec("nand", "Nand Gate (given — this one is a warm-up)",
            ["a", "b"], ["out"],
            lambda a, b: (1 - (a & b),),
            why=lambda c, e: "Nand is 0 only when both inputs are 1.")

NOT_ = spec("not", "Not, built from Nand Gates",
            ["a"], ["out"],
            lambda a: (1 - a,))

AND_ = spec("and", "And, built from Nand Gates",
            ["a", "b"], ["out"],
            lambda a, b: (a & b,))

OR_ = spec("or", "Or, built from Nand Gates",
           ["a", "b"], ["out"],
           lambda a, b: (a | b,))

XOR_ = spec("xor", "Xor, built from Nand Gates",
            ["a", "b"], ["out"],
            lambda a, b: (a ^ b,),
            why=lambda c, e: "Xor is 1 when the two inputs differ.")

XOR_SUB = spec("xor", "Xor (your XOR subcircuit)",
               ["a", "b"], ["out"],
               lambda a, b: (a ^ b,),
               why=lambda c, e: "Xor is 1 when the two inputs differ.")


def _half(a, b):
    return (a & b, a ^ b)


def _half_why(c, e):
    a, b = c
    return (f"{a} + {b} = {a + b}, which is {a + b:02b} in binary: "
            f"carry={e[0]}, sum={e[1]}.")


HALF = spec("half-adder", "Half adder",
            ["a", "b"], ["carry", "sum"],
            _half, why=_half_why,
            note="Read carry and sum together, carry first, as a two-bit "
                 "binary number. That number is a + b.")


def _full(a, b, cin):
    total = a + b + cin
    return (total >> 1, total & 1)


def _full_why(c, e):
    a, b, cin = c
    total = a + b + cin
    return (f"{a} + {b} + {cin} = {total}, which is {total:02b} in binary: "
            f"cout={e[0]}, sum={e[1]}.")


FULL = spec("full-adder", "Full adder",
            ["a", "b", "cin"], ["cout", "sum"],
            _full, why=_full_why,
            note="Read cout and sum together, cout first, as a two-bit "
                 "binary number. That number is a + b + cin. All eight rows.")


LABS = {
    "lab-02-gates-from-one-gate": {
        "heading": "DD101 Lab 02 — every gate, from one gate",
        "blurb": "Fill in what your CircuitVerse circuit actually did. "
                 "Toggle each input combination, read the Output, type it here.",
        "tables": [NAND, NOT_, AND_, OR_, XOR_],
    },
    "lab-03-half-adder": {
        "heading": "DD101 Lab 03 — the half adder",
        "blurb": "Two tables. The second one is the first piece of arithmetic "
                 "you have ever built out of switches.",
        "tables": [XOR_SUB, HALF],
    },
    "lab-04-full-adder": {
        "heading": "DD101 Lab 04 — the full adder",
        "blurb": "Eight rows. This is the table you carry into DD102, so get "
                 "it from your circuit rather than from your memory.",
        "tables": [FULL],
    },
}


# ---------------------------------------------------------------------------
# The page. One <style>, a short <script> that picks light or dark, the checker's
# own <script>, and no external anything.
# ---------------------------------------------------------------------------

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__HEADING__</title>
<script>
  // Light or dark: follow the course site's toggle, which Quarto keeps in localStorage as
  // "quarto-color-scheme" ("alternate" is the dark theme, "default" the light one), and the
  // system setting when the toggle has never been used (or storage is blocked, as it can be
  // for a file opened from disk). The body gets the same quarto-dark / quarto-light class the
  // site's pages carry. Nothing is written.
  (function () {
    var stored = null;
    try { stored = window.localStorage.getItem("quarto-color-scheme"); } catch (e) {}
    var dark = stored === "alternate" ? true : stored === "default" ? false
             : window.matchMedia("(prefers-color-scheme: dark)").matches;
    document.documentElement.classList.toggle("dark", dark);
    document.addEventListener("DOMContentLoaded", function () {
      document.body.classList.add(dark ? "quarto-dark" : "quarto-light");
    });
  })();
</script>
<style>
  :root { color-scheme: light;
          --bg:#fbfbfa; --fg:#1c1c1a; --line:#d6d4cd; --card:#fff;
          --ok:#1d6b3f; --okbg:#e3f3e9; --bad:#8a5200; --badbg:#fdf0d9;
          --muted:#5f5d57; }
  :root.dark { color-scheme: dark;
               --bg:#16171a; --fg:#e9e8e4; --line:#35373c; --card:#1e2024;
               --ok:#7fd1a0; --okbg:#17301f; --bad:#e8b46a; --badbg:#332611;
               --muted:#a3a29c; }
  * { box-sizing:border-box; }
  body { margin:0; padding:1.5rem 1rem 4rem; background:var(--bg); color:var(--fg);
         font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
  main { max-width:46rem; margin:0 auto; }
  h1 { font-size:1.35rem; margin:0 0 .3rem; }
  h2 { font-size:1.05rem; margin:0 0 .6rem; }
  p.blurb { color:var(--muted); margin:0 0 1.4rem; }
  #tally { font-weight:600; margin:0 0 1.4rem; padding:.5rem .75rem;
           border:1px solid var(--line); border-radius:.4rem; background:var(--card); }
  section { border:1px solid var(--line); border-radius:.5rem; background:var(--card);
            padding:1rem; margin:0 0 1.25rem; }
  table { border-collapse:collapse; width:100%; margin:.5rem 0; }
  th,td { border:1px solid var(--line); padding:.3rem .45rem; text-align:center;
          font-variant-numeric:tabular-nums; }
  th { font-weight:600; background:color-mix(in srgb, var(--line) 30%, transparent); }
  td.given { color:var(--muted); }
  input { width:2.4rem; text-align:center; font:inherit; padding:.15rem;
          border:1px solid var(--line); border-radius:.25rem;
          background:var(--bg); color:var(--fg); }
  tr.wrong td { background:var(--badbg); }
  tr.right td { background:var(--okbg); }
  .note { color:var(--muted); font-size:.92rem; margin:.2rem 0 .6rem; }
  .verdict { margin:.7rem 0 0; padding:.55rem .75rem; border-radius:.35rem;
             border:1px solid var(--line); font-weight:600; white-space:pre-wrap; }
  .verdict.pass { color:var(--ok); background:var(--okbg); border-color:var(--ok); }
  .verdict.fail { color:var(--bad); background:var(--badbg); border-color:var(--bad); }
  .verdict ul { font-weight:400; margin:.5rem 0 0; padding-left:1.2rem; }
  .verdict li { margin:.2rem 0; }
  button { font:inherit; padding:.35rem .8rem; margin:.35rem .35rem 0 0;
           border:1px solid var(--line); border-radius:.3rem;
           background:var(--bg); color:var(--fg); cursor:pointer; }
  button.primary { border-color:var(--fg); font-weight:600; }
  footer { color:var(--muted); font-size:.9rem; max-width:46rem; margin:2rem auto 0; }
  @media print { button, #tally { display:none; } body { padding:0; } }
</style>
</head>
<body>
<main>
  <h1>__HEADING__</h1>
  <p class="blurb">__BLURB__</p>
  <p id="tally"></p>
  <div id="tables"></div>
  <footer>
    <p>This page runs entirely in your browser. Nothing is uploaded, nothing is
    stored, and it works with the network off. Reload to start over.</p>
    <p>It counts tables finished. It does not score you, and there is no
    passing mark to reach.</p>
  </footer>
</main>
<script>
"use strict";
var SPECS = __SPECS__;

/* Pure logic — no DOM. checkTable(spec, answers) -> verdict object. */
function checkTable(spec, answers) {
  var out = { blank: 0, rows: [] , ok: false };
  for (var i = 0; i < spec.rows.length; i++) {
    var got = answers[i] || [];
    var bad = [], blank = false;
    for (var j = 0; j < spec.outputs.length; j++) {
      var v = String(got[j] === undefined ? "" : got[j]).trim();
      if (v === "") { blank = true; continue; }
      if (v !== "0" && v !== "1") { bad.push(spec.outputs[j] + "='" + v + "' is not 0 or 1"); continue; }
      if (Number(v) !== spec.expect[i][j]) {
        bad.push("you wrote " + spec.outputs[j] + "=" + v +
                 "; the reference says " + spec.outputs[j] + "=" + spec.expect[i][j]);
      }
    }
    if (blank) out.blank++;
    out.rows.push({ blank: blank, ok: !blank && bad.length === 0, problems: bad });
  }
  out.wrong = out.rows.filter(function (r) { return !r.blank && !r.ok; }).length;
  out.ok = out.blank === 0 && out.wrong === 0;
  return out;
}

function inputsLabel(spec, i) {
  return spec.inputs.map(function (n, j) { return n + "=" + spec.rows[i][j]; }).join(" ");
}

function render() {
  var host = document.getElementById("tables");
  SPECS.forEach(function (spec, si) {
    var sec = document.createElement("section");
    sec.id = "sec-" + si;
    var h = document.createElement("h2");
    h.textContent = spec.title;
    sec.appendChild(h);
    if (spec.note) {
      var n = document.createElement("p");
      n.className = "note";
      n.textContent = spec.note;
      sec.appendChild(n);
    }
    var t = document.createElement("table");
    var head = document.createElement("tr");
    spec.inputs.concat(spec.outputs).forEach(function (name) {
      var th = document.createElement("th");
      th.textContent = name;
      head.appendChild(th);
    });
    t.appendChild(head);
    spec.rows.forEach(function (combo, ri) {
      var tr = document.createElement("tr");
      combo.forEach(function (bit) {
        var td = document.createElement("td");
        td.className = "given";
        td.textContent = bit;
        tr.appendChild(td);
      });
      spec.outputs.forEach(function (name, oi) {
        var td = document.createElement("td");
        var inp = document.createElement("input");
        inp.type = "text";
        inp.inputMode = "numeric";
        inp.maxLength = 1;
        inp.setAttribute("aria-label", spec.title + " " + inputsLabel(spec, ri) + " " + name);
        inp.dataset.s = si; inp.dataset.r = ri; inp.dataset.o = oi;
        td.appendChild(inp);
        tr.appendChild(td);
      });
      t.appendChild(tr);
    });
    sec.appendChild(t);

    var check = document.createElement("button");
    check.className = "primary";
    check.textContent = "Check this table";
    check.onclick = function () { runCheck(si); };
    sec.appendChild(check);

    var fail = document.createElement("button");
    fail.textContent = "Show me a FAIL";
    fail.onclick = function () { loadWrong(si); runCheck(si); };
    sec.appendChild(fail);

    var clear = document.createElement("button");
    clear.textContent = "Clear";
    clear.onclick = function () { setValues(si, null); clearVerdict(si); };
    sec.appendChild(clear);

    var v = document.createElement("div");
    v.className = "verdict";
    v.id = "verdict-" + si;
    v.style.display = "none";
    sec.appendChild(v);
    host.appendChild(sec);
  });
  tally();
}

function cells(si) {
  return Array.prototype.slice.call(
    document.querySelectorAll('input[data-s="' + si + '"]'));
}

function readAnswers(si) {
  var spec = SPECS[si], a = spec.rows.map(function () { return []; });
  cells(si).forEach(function (c) { a[+c.dataset.r][+c.dataset.o] = c.value; });
  return a;
}

function setValues(si, table) {
  cells(si).forEach(function (c) {
    c.value = table === null ? "" : String(table[+c.dataset.r][+c.dataset.o]);
  });
}

/* Rule 7: let them read a FAIL they caused on purpose. This flips exactly one
   output bit on exactly one row, which is the shape of a real wiring mistake. */
function wrongTable(spec) {
  var t = spec.expect.map(function (r) { return r.slice(); });
  var ri = spec.rows.length - 1, oi = spec.outputs.length - 1;
  t[ri][oi] = 1 - t[ri][oi];
  return t;
}

function loadWrong(si) { setValues(si, wrongTable(SPECS[si])); }

function clearVerdict(si) {
  var v = document.getElementById("verdict-" + si);
  v.style.display = "none";
  v.className = "verdict";
  document.querySelectorAll('#sec-' + si + ' tr').forEach(function (tr) {
    tr.className = "";
  });
  tally();
}

function runCheck(si) {
  var spec = SPECS[si];
  var res = checkTable(spec, readAnswers(si));
  var trs = document.querySelectorAll("#sec-" + si + " tr");
  res.rows.forEach(function (r, i) {
    trs[i + 1].className = r.blank ? "" : (r.ok ? "right" : "wrong");
  });
  var v = document.getElementById("verdict-" + si);
  v.innerHTML = "";
  v.style.display = "";
  if (res.ok) {
    v.className = "verdict pass";
    v.textContent = "PASS \\u2014 all " + spec.rows.length +
      " rows match the reference. This table is finished.";
    v.dataset.done = "1";
  } else {
    v.className = "verdict fail";
    v.removeAttribute("data-done");
    var head = document.createElement("div");
    head.textContent = "FAIL \\u2014 " +
      (res.wrong === 1 ? "1 row disagrees" : res.wrong + " rows disagree") +
      ", " + res.blank + " still blank.";
    v.appendChild(head);
    var ul = document.createElement("ul");
    res.rows.forEach(function (r, i) {
      if (r.blank || r.ok) return;
      var li = document.createElement("li");
      li.textContent = "row " + (i + 1) + " (" + inputsLabel(spec, i) + "): " +
        r.problems.join("; ") + (spec.why[i] ? ".  " + spec.why[i] : ".");
      ul.appendChild(li);
    });
    if (ul.children.length) v.appendChild(ul);
  }
  tally();
}

function tally() {
  var done = 0;
  for (var i = 0; i < SPECS.length; i++) {
    var v = document.getElementById("verdict-" + i);
    if (v && v.dataset.done === "1" && v.style.display !== "none") done++;
  }
  document.getElementById("tally").textContent =
    "Tables finished: " + done + " of " + SPECS.length + ".";
}

if (typeof document !== "undefined") render();
if (typeof module !== "undefined") module.exports = { checkTable: checkTable, SPECS: SPECS, wrongTable: wrongTable };
</script>
</body>
</html>
"""


def build() -> list[pathlib.Path]:
    written = []
    for lab, cfg in LABS.items():
        out = ROOT / "labs" / lab / "check.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        html = (TEMPLATE
                .replace("__HEADING__", cfg["heading"])
                .replace("__BLURB__", cfg["blurb"])
                .replace("__SPECS__", json.dumps(cfg["tables"], indent=2)))
        out.write_text(html, encoding="utf-8")
        written.append(out)
    return written


if __name__ == "__main__":
    for p in build():
        print(f"wrote {p.relative_to(ROOT)}  ({p.stat().st_size} bytes)")
