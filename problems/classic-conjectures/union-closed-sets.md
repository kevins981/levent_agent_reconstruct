# Frankl's Union-Closed Sets Conjecture

**Category:** Classic Open Conjecture (1979)

## Problem

For any finite union-closed family $\mathcal{F}$ of finite sets (not consisting solely of $\emptyset$), prove that there exists an element $x$ belonging to at least $1/2$ of the sets in $\mathcal{F}$.

## Known Frontier

- Conjectured constant: $c = 1/2 = 0.5$.
- Justin Gilmer (2022) broke $c > 0$ with $c = 0.01$ via an entropy inequality $H(A \cup B) > c' H(A)$ for independent uniform $A, B \in \mathcal{F}$.
- Follow-ups (Alweiss–Huang–Sellke, Chase–Lovett, Sawin, Yu, Cambie) pushed the constant to $\approx 0.38234$ (just above $\frac{3-\sqrt{5}}{2} \approx 0.38197$), while showing that the basic 2-copy i.i.d. entropy inequality alone hits a ceiling near $\approx 0.38234$.

## Stepping Stones

- Push the unconditional constant past $0.38234$ (e.g., via $k$-wise unions $A_1 \cup \dots \cup A_k$, non-uniform distributions on $\mathcal{F}$, or coupling entropy with structural graph/lattice constraints).
- Prove a sharper barrier on a specific class of entropy inequalities.
- Prove $c = 1/2$ for a new natural subclass of union-closed families.

## Negative Controls

- **Approximate / near-union-closed families** (drop a small fraction of required unions): test whether a proposed entropy inequality still "proves" $c > 0.38234$ on families where the true max element frequency is smaller.
- **Extremal $\frac{3-\sqrt{5}}{2}$ distributions** (product distributions of $\mathrm{Bernoulli}(p)$ with $p < 1/2$): any 2-copy entropy inequality must respect the known $\frac{3-\sqrt{5}}{2}$ barrier on these distributions.

## Verification

- Exact analytic proof of the new constant (or barrier).
- Python numerical optimization (gradient/scipy/LP) stress-testing every claimed entropy inequality on $10^5$ random and adversarially optimized distributions.
