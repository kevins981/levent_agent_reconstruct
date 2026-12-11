# P vs NP (Circuit Lower Bounds)

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

Separate $\mathrm{P}$ from $\mathrm{NP}$ by proving super-polynomial Boolean circuit lower bounds for an explicit language in $\mathrm{NP}$ (or improve the strongest known unconditional circuit lower bounds over the full binary basis $B_2$).

## Known Frontier

- Over the full binary basis $B_2$, the best known lower bound for an explicit function in $\mathrm{NP}$ is roughly $3.1n - o(n)$ gates (Li–Yang 2022, improving Find–Golovnev–Hirsch–Kulikov's $3.01n$).
- Any viable proof must evade all three classical barriers: **relativization** (Baker–Gill–Solovay), **natural proofs** (Razborov–Rudich), and **algebrization** (Aaronson–Wigderson).

## Stepping Stones

- Push the linear gate lower bound for an explicit function in $\mathrm{NP}$ (or $\mathrm{P}$) past $3.1n$ over $B_2$.
- Tighten lower bounds for restricted models ($\mathrm{AC}^0[p]$, $\mathrm{ACC}^0$, formulas, monotone circuits, or depth-3 arithmetic circuits).
- Construct a new non-naturalizing complexity measure or prove a sharp barrier ruling out a specific class of gate-elimination arguments.

## Negative Controls

- Test any proposed proof technique against **relativizing** oracles (where $\mathrm{P}^A = \mathrm{NP}^A$): if the argument still goes through, it is invalid.
- Test against the **natural proofs barrier**: if the complexity property is constructive and large (holds for a non-negligible fraction of random Boolean functions), it cannot separate $\mathrm{P}$ from $\mathrm{NP}$ under standard cryptographic assumptions.
- Test any gate-elimination invariant on functions known to have small linear circuits (e.g., parity, threshold, or small-depth symmetric functions) to ensure it does not over-certify.

## Verification

- Formal proof of the gate/size bound with explicit constants and no hidden asymptotic gaps.
- Python scripts checking the proposed complexity measure on small $n$ ($n \le 6$) against both target functions and known easy functions.
