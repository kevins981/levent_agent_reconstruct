# P vs NP (Circuit Lower Bounds)

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

Separate $\mathrm{P}$ from $\mathrm{NP}$ by proving super-polynomial Boolean circuit lower bounds for an explicit language in $\mathrm{NP}$, or push the strongest known unconditional circuit lower bounds over the full binary basis $B_2$.

## Known Frontier

- Over the full binary basis $B_2$, the best known lower bound for an explicit function in $\mathrm{NP}$ is roughly $3.1n - o(n)$ gates (Li–Yang 2022, improving Find–Golovnev–Hirsch–Kulikov's $3.01n$).
- Any viable separation must evade three classical barriers: **relativization** (Baker–Gill–Solovay), **natural proofs** (Razborov–Rudich), and **algebrization** (Aaronson–Wigderson).

## First Milestone & Scope

- **First milestone**: Reproduce a known gate-elimination or restricted-model lower bound (e.g., $3n - o(n)$ over $B_2$ or a clean $\mathrm{AC}^0[p]$ / monotone separation), map its exact obstruction, and isolate one concrete avenue to beat it.
- **Useful partial progress**: Push the explicit $B_2$ linear lower bound past $3.1n$; tighten lower bounds for $\mathrm{AC}^0[p]$, $\mathrm{ACC}^0$, formulas, or monotone circuits; or prove a sharp barrier ruling out a class of gate-elimination invariants.
- **Out of scope**: Conditional separations assuming unproved cryptographic or derandomization hypotheses (unless clearly labeled as context).
- **Pivot / stop**: Pivot if a side result improves a restricted circuit class and survives hostile review; pause for a human expert if internal review saturates on a claimed barrier evasion.

## Positive Checks & Negative Controls

- **Positive check**: Verify any proposed complexity measure or gate-elimination step on small $n$ ($n \le 6$) in Python against known hard functions and verify it reproduces a known bound (e.g., Blum's $3n - o(n)$).
- **Negative controls**:
  - *Relativization*: If the proof works unchanged with an arbitrary oracle (where $\mathrm{P}^A = \mathrm{NP}^A$ exists), it fails.
  - *Natural proofs*: If the property is constructive and large on random Boolean functions, it cannot separate $\mathrm{P}$ from $\mathrm{NP}$ under standard cryptographic assumptions.
  - *Easy functions*: Check that the measure does not over-certify parity, threshold, or small-depth symmetric functions.

## Verification

- Self-contained proof with explicit constants and every barrier evasion step checked by blind hostile referees.
- Reproducible Python scripts verifying all finite-case checks and complexity-measure bounds.
