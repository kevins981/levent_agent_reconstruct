# Kissing Numbers in Low Dimensions

**Category:** Combinatorics & Geometry Frontier

## Problem

Determine or tighten the kissing number $\tau_d$: the maximum number of non-overlapping unit spheres in $\mathbb{R}^d$ that can simultaneously touch a central unit sphere (equivalently, the maximum number of unit vectors $x_1, \dots, x_N \in S^{d-1}$ with $\langle x_i, x_j \rangle \le 1/2$ for all $i \neq j$).

## Known Frontier

- Exact values are known only for $d \in \{1, 2, 3, 4, 8, 24\}$.
- Open low-dimensional intervals:
  - $d = 5$: **$\tau_5 \in [40, 43]$**
  - $d = 6$: **$\tau_6 \in [72, 76]$**
  - $d = 7$: **$\tau_7 \in [126, 132]$**
  - $d = 9$: **$\tau_9 \in [306, 363]$**
  - $d = 10$: **$\tau_{10} \in [510, 552]$**
- The improved upper endpoints in dimensions 5–7 and 10 are from 2026 preprints. Upper bounds use linear programming or semidefinite relaxations, including higher levels of the Lasserre hierarchy. [Cohn’s bounds table](https://cohn.mit.edu/kissing-numbers/), [Dimensions 5–7 preprint](https://doi.org/10.5281/zenodo.23638108), [Dimension 10 preprint](https://doi.org/10.5281/zenodo.24187437)

## First Milestone & Scope

- **First milestone**: Pick one target dimension (e.g., $d = 5$ or $d = 9$), verify a record lower-bound construction and reproduce a certified upper bound. Label any simpler Delsarte LP result as a baseline and compare it with the strongest reported upper bound.
- **Useful partial progress**: Construct a rigorously verified spherical code beating the current lower bound (e.g., $N \ge 41$ in $d = 5$ or $N \ge 307$ in $d = 9$); or tighten an SDP/polynomial upper-bound certificate by at least $1$ in $d \in \{5, 6, 7, 9, 10\}$.
- **Out of scope**: Uncertified floating-point packings with $\max_{i \neq j} \langle x_i, x_j \rangle = 0.5 + 10^{-7}$ or unverified numerical SDP outputs.
- **Pivot / stop**: Pivot if a new symmetry ansatz or higher-point SDP bound improves a frontier and survives hostile ball-arithmetic verification; pause when search/SDP size saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify known optimal configurations and test the upper-bound implementation against established values in $d = 3$ ($\tau_3 = 12$), $d = 4$ ($\tau_4 = 24$, $D_4$ roots), and $d = 8$ ($\tau_8 = 240$, $E_8$ roots).
- **Negative controls**:
  - *Upper-bound validity*: Any LP/SDP relaxation returning $< 12$ ($d=3$), $< 24$ ($d=4$), or $< 240$ ($d=8$) is buggy.
  - *Tolerance check*: Verifier must reject a certified above-threshold pair, even by $10^{-12}$. Treat an enclosure straddling $1/2$ as inconclusive.

## Verification

- Lower bounds: prove $\|x_i\|=1$ algebraically or by exact normalization. Certify $\langle x_i,x_j\rangle\le 1/2$ for each distinct pair using exact algebra or outward-rounded interval arithmetic, with an independent referee rerun.
- Upper bounds: explicit polynomial/SDP dual certificate verified in exact rational or ball arithmetic.
