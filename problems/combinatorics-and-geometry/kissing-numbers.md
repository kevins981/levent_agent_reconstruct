# Kissing Numbers in Low Dimensions

**Category:** Combinatorics & Geometry Frontier

## Problem

Determine or tighten the kissing number $\tau_d$: the maximum number of non-overlapping unit spheres in $\mathbb{R}^d$ that can simultaneously touch a central unit sphere (equivalently, the maximum number of unit vectors $x_1, \dots, x_N \in S^{d-1}$ with $\langle x_i, x_j \rangle \le 1/2$ for all $i \neq j$).

## Known Frontier

- Exact values are known only for $d \in \{1, 2, 3, 4, 8, 24\}$.
- Open low-dimensional intervals:
  - $d = 5$: **$\tau_5 \in [40, 44]$**
  - $d = 6$: **$\tau_6 \in [72, 78]$**
  - $d = 7$: **$\tau_7 \in [126, 134]$**
  - $d = 9$: **$\tau_9 \in [306, 363]$**
  - $d = 10$: **$\tau_{10} \in [510, 554]$**
- Upper bounds come from Delsarte linear programming and Bachoc–Vallentin / Mittelmann–Vallentin 3-point semidefinite programming (SDP) bounds.

## Stepping Stones

- **Lower bound**: Construct a spherical code in $S^{d-1}$ with minimum angle $\ge 60^\circ$ ($\max_{i \neq j} \langle x_i, x_j \rangle \le 1/2$) beating the current record (e.g., $N \ge 41$ in $d=5$ or $N \ge 307$ in $d=9$).
- **Upper bound**: Tighten an SDP / Gegenbauer-polynomial certificate in $d \in \{5, 6, 7, 9, 10\}$ to shave even 1 off the current upper bound.

## Negative Controls

- Test any SDP upper-bound code on known exact dimensions $d = 3$ ($\tau_3 = 12$), $d = 4$ ($\tau_4 = 24$), and $d = 8$ ($\tau_8 = 240$): the upper bound must never dip below the known exact value.
- For lower-bound packings, reject floating-point near-misses: require exact algebraic coordinates or rigorously verified interval arithmetic proving $\langle x_i, x_j \rangle \le 1/2$ strictly.

## Verification

- Lower bounds: exact/interval-verified pairwise inner-product check in Python (`max_dot <= 0.5`, `||x_i|| == 1`).
- Upper bounds: explicit polynomial/SDP dual certificate verified in exact or ball arithmetic (`mpmath` / `flint`).
