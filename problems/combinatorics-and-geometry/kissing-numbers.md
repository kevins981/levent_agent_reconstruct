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

## First Milestone & Scope

- **First milestone**: Pick one target dimension (e.g., $d = 5$ or $d = 9$), reproduce the Delsarte LP upper bound and the known lattice/record lower bound in Python with exact/interval verification, and measure the exact slack.
- **Useful partial progress**: Construct a rigorously verified spherical code beating the current lower bound (e.g., $N \ge 41$ in $d = 5$ or $N \ge 307$ in $d = 9$); or tighten an SDP/polynomial upper-bound certificate by at least $1$ in $d \in \{5, 6, 7, 9, 10\}$.
- **Out of scope**: Uncertified floating-point packings with $\max_{i \neq j} \langle x_i, x_j \rangle = 0.5 + 10^{-7}$ or unverified numerical SDP outputs.
- **Pivot / stop**: Pivot if a new symmetry ansatz or higher-point SDP bound improves a frontier and survives hostile ball-arithmetic verification; pause when search/SDP size saturates.

## Positive Checks & Negative Controls

- **Positive check**: Reproduce known optimal packings and matching Delsarte/SDP bounds in $d = 3$ ($\tau_3 = 12$), $d = 4$ ($\tau_4 = 24$, $D_4$ roots), and $d = 8$ ($\tau_8 = 240$, $E_8$ roots).
- **Negative controls**:
  - *Upper-bound validity*: Any LP/SDP relaxation returning $< 12$ ($d=3$), $< 24$ ($d=4$), or $< 240$ ($d=8$) is buggy.
  - *Tolerance check*: Verifier must reject any packing where $\langle x_i, x_j \rangle > 1/2$ even by $10^{-12}$.

## Verification

- Lower bounds: exact algebraic coordinates or rigorous ball-arithmetic (`mpmath`) check proving $\|x_i\| = 1$ and $\max_{i \neq j} \langle x_i, x_j \rangle \le 1/2$, independently re-run by a referee.
- Upper bounds: explicit polynomial/SDP dual certificate verified in exact rational or ball arithmetic.
