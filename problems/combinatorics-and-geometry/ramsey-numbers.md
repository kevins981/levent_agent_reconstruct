# Ramsey Numbers (R(5,5) and Small Off-Diagonal Cases)

**Category:** Combinatorics & Geometry Frontier

## Problem

Tighten the known upper or lower bounds for classical two-color Ramsey numbers $R(s, t)$: the smallest $N$ such that every 2-coloring of the edges of $K_N$ contains either a red $K_s$ or a blue $K_t$.

## Known Frontier

- **$R(5,5) \in [43, 46]$** (lower bound 43 from Exoo 1989; upper bound tightened from 48 to 46 by Angeltveit & McKay 2024).
- **$R(4,6) \in [36, 40]$** and **$R(3,10) \in [40, 42]$** (and $R(4,7) \in [49, 58]$).
- Asymptotic diagonal Ramsey upper bound was improved in 2023 by Campos–Griffiths–Morris–Sahasrabudhe to $(4 - \varepsilon)^k$.

## Stepping Stones

- **Lower bound**: Construct a $K_s$-free, $\overline{K_t}$-free graph on $N$ vertices matching or beating the current record (e.g., $N = 43$ for $(5,5)$, $N = 36$ for $(4,6)$, or $N = 40$ for $(3,10)$).
- **Upper bound**: Tighten an SDP / flag-algebra / linear-programming upper bound on $R(s,t)$ or on the number of $(s,t)$-Ramsey graphs of a given order.
- Improve the explicit constant $\varepsilon$ in the exponential diagonal Ramsey upper bound $(4 - \varepsilon)^k$.

## Negative Controls

- Test any clique-checker or SAT/local-search pipeline on known exact Ramsey values: $R(3,3) = 6$, $R(3,4) = 9$, $R(4,4) = 18$ (must find a valid 17-vertex $(4,4)$-graph and fail to find an 18-vertex one).
- Test any SDP/LP upper-bound relaxation on $R(4,4) = 18$ and $R(3,5) = 14$: any relaxation returning a bound below the true Ramsey number has a bug.

## Verification

- Lower bounds: explicit adjacency matrix + independent Python clique-number check verifying $\omega(G) < s$ and $\alpha(G) < t$.
- Upper bounds: explicit dual SDP/LP certificate (rational or interval-verified) or formal proof.
