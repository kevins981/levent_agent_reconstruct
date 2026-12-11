# Frankl's Union-Closed Sets Conjecture

**Category:** Classic Open Conjecture (1979)

## Problem

For any finite union-closed family $\mathcal{F}$ of finite sets (with at least one nonempty member), prove that there exists an element $x$ belonging to at least $1/2$ of the sets in $\mathcal{F}$.

## Known Frontier

- Conjectured constant: $c = 1/2 = 0.5$.
- Gilmer proved $c \ge 0.01$ by deriving $H(A \cup B)>H(A)$ under a small-marginal hypothesis and positive entropy for independent uniform $A,B$. Union closure and the entropy maximum of the uniform distribution give the contradiction. [Gilmer’s proof](https://arxiv.org/abs/2211.09055)
- The original independent two-copy entropy approach has a sharp threshold at $(3-\sqrt{5})/2\approx0.381966$. Coupled and weighted entropy arguments go further. Costa and Sadhu report a bound above $0.38288$, and a December 2026 aiXiv preprint claims a bound above $0.3850905$ with a Lean proof of the family-wise statement. The conjectured $1/2$ remains open. [Costa–Sadhu preprint](https://arxiv.org/abs/2610.02295), [December preprint](https://aixiv.online/abs/2612.01716)

## First Milestone & Scope

- **First milestone**: Reproduce Gilmer’s entropy argument and the independent-copy threshold. Use numerical optimization to identify candidate extremizers and certify any claimed threshold analytically or by rigorous computation.
- **Useful partial progress**: Push the unconditional constant past the strongest verified baseline after auditing the recent preprints (e.g., via $k$-wise unions $A_1 \cup \dots \cup A_k$, non-uniform distributions on $\mathcal{F}$, or coupling entropy with lattice structure); prove a sharper barrier on a class of entropy inequalities; or prove $c = 1/2$ for a new subclass.
- **Out of scope**: Heuristic claims supported only by small-$n$ enumeration without a general proof.
- **Pivot / stop**: Pivot if a new inequality clears hostile adversarial optimization and proof review; stop for a human expert once internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify any proposed entropy inequality on small union-closed families (power sets, lattices, known extremal families) and confirm it recovers the known baseline constant.
- **Negative controls**:
  - *Extremal product distributions* ($\mathrm{Bernoulli}(p)$ with $p < 1/2$): for Bernoulli marginals, compare $h(2p-p^2)$ with $h(p)$ on both sides of $p=(3-\sqrt{5})/2$, where $h$ is binary entropy. This tests the independent-copy inequality for arbitrary distributions.
  - *Failure of union closure*: on the three-singleton family the maximum element frequency is $1/3$. Check where the proof needs the union of two sampled sets to stay in the family.

## Verification

- Exact analytic proof of the new constant (or barrier), checked by blind hostile referees.
- Python numerical stress-tests ($10^5$ random + gradient-optimized adversarial distributions) attempting to violate every intermediate inequality.
