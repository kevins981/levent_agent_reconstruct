# P vs NP (Circuit Lower Bounds)

**Category:** Millennium Prize Problem (US$1,000,000 prize)

## Problem

Separate $\mathrm{P}$ from $\mathrm{NP}$ by proving super-polynomial Boolean circuit lower bounds for an explicit language in $\mathrm{NP}$, or improve explicit lower bounds for fan-in-two circuits over the full binary basis $B_2$. A superpolynomial lower bound for a language in NP would establish the stronger statement $\mathrm{NP} \not\subseteq \mathrm{P/poly}$.

## Known Frontier

- P vs NP remains open. [Clay problem statement](https://www.claymath.org/millennium/p-vs-np/)
- For an explicit function in P, Mishra and Santhanam’s revised 2026 preprint reports a $4n-O(\log n)$ lower bound over $B_2$, improving the $3.5n-o(n)$ bound in the original version. [Revised preprint](https://eccc.weizmann.ac.il/report/2026/260/revision/1)
- Check which hypotheses of the classical barriers apply to the proposed proof: **relativization** (Baker–Gill–Solovay), **natural proofs** (Razborov–Rudich), and **algebrization** (Aaronson–Wigderson).

## First Milestone & Scope

- **First milestone**: Reproduce a known gate-elimination or restricted-model lower bound (e.g., $3n - o(n)$ over $B_2$ or a clean lower bound for $\mathrm{AC}^0[p]$ with fixed prime $p$, or for monotone circuits), map its exact obstruction, and isolate one concrete avenue to beat it.
- **Useful partial progress**: Push the explicit $B_2$ linear lower bound past the reported $4n-O(\log n)$ bound; tighten lower bounds for $\mathrm{AC}^0[p]$, $\mathrm{ACC}^0$, formulas, or monotone circuits; or prove a sharp barrier ruling out a class of gate-elimination invariants.
- **Out of scope**: Conditional separations assuming unproved cryptographic or derandomization hypotheses (unless clearly labeled as context).
- **Pivot / stop**: Pivot if a side result improves a restricted circuit class and survives hostile review; pause for a human expert if internal review saturates on a claimed barrier evasion.

## Positive Checks & Negative Controls

- **Positive check**: Test local gate-elimination rules on small explicit circuits in Python. Reproduce an asymptotic baseline, such as Blum’s $3n-o(n)$ bound, with a separate proof.
- **Negative controls**:
  - *Relativization*: If the proof works unchanged with an arbitrary oracle (where $\mathrm{P}^A = \mathrm{NP}^A$ exists), it fails.
  - *Natural proofs*: Under the Razborov–Rudich pseudorandomness assumption, a property that is constructive, large, and useful against the relevant general circuit class is ruled out. Check all three conditions.
  - *Easy functions*: Check that the measure does not over-certify parity, threshold, or small-depth symmetric functions.

## Verification

- Self-contained proof with explicit constants and every barrier evasion step checked by blind hostile referees.
- Reproducible Python scripts verifying all finite-case checks and complexity-measure bounds.
