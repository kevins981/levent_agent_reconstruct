# Frankl's Union-Closed Sets Conjecture

**Category:** Classic Open Conjecture (1979)

## Problem

For any finite union-closed family $\mathcal{F}$ of finite sets (not consisting solely of $\emptyset$), prove that there exists an element $x$ belonging to at least $1/2$ of the sets in $\mathcal{F}$.

## Known Frontier

- Conjectured constant: $c = 1/2 = 0.5$.
- Justin Gilmer (2022) broke $c > 0$ with $c = 0.01$ via an entropy inequality $H(A \cup B) > c' H(A)$ for independent uniform $A, B \in \mathcal{F}$.
- Follow-ups (Alweiss–Huang–Sellke, Chase–Lovett, Sawin, Yu, Cambie) pushed the constant to $\approx 0.38234$ (just above $\frac{3-\sqrt{5}}{2} \approx 0.38197$), while showing that the basic 2-copy i.i.d. entropy inequality alone hits a ceiling near $\approx 0.38234$.

## First Milestone & Scope

- **First milestone**: Reproduce Gilmer's entropy proof and the $\frac{3-\sqrt{5}}{2}$ (and $\approx 0.38234$) barrier with an exact numerical optimizer in Python, isolating the tightest structural slack.
- **Useful partial progress**: Push the unconditional constant past $0.38234$ (e.g., via $k$-wise unions $A_1 \cup \dots \cup A_k$, non-uniform distributions on $\mathcal{F}$, or coupling entropy with lattice structure); prove a sharper barrier on a class of entropy inequalities; or prove $c = 1/2$ for a new subclass.
- **Out of scope**: Heuristic claims supported only by small-$n$ enumeration without a general proof.
- **Pivot / stop**: Pivot if a new inequality clears hostile adversarial optimization and proof review; stop for a human expert once internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify any proposed entropy inequality on small union-closed families (power sets, lattices, known extremal families) and confirm it recovers the known baseline constant.
- **Negative controls**:
  - *Extremal product distributions* ($\mathrm{Bernoulli}(p)$ with $p < 1/2$): any 2-copy i.i.d. entropy inequality must respect the $\frac{3-\sqrt{5}}{2}$ barrier on these distributions.
  - *Near-union-closed families* (missing a small fraction of unions) where the true max element frequency is $< 0.38$: if the proof still certifies $c > 0.38$, it has a hidden flaw.

## Verification

- Exact analytic proof of the new constant (or barrier), checked by blind hostile referees.
- Python numerical stress-tests ($10^5$ random + gradient-optimized adversarial distributions) attempting to violate every intermediate inequality.
