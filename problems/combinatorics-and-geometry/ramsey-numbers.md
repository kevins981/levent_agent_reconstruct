# Ramsey Numbers (R(5,5) and Small Off-Diagonal Cases)

**Category:** Combinatorics & Geometry Frontier

## Problem

Tighten the known upper or lower bounds for classical two-color Ramsey numbers $R(s, t)$: the smallest $N$ such that every 2-coloring of the edges of $K_N$ contains either a red $K_s$ or a blue $K_t$.

## Known Frontier

- **$R(5,5) \in [43, 46]$** (lower bound 43 from Exoo 1989; upper bound tightened from 48 to 46 by Angeltveit & McKay 2024).
- **$R(4,6) \in [36, 40]$**, **$R(3,10) \in [40, 41]$**, and **$R(4,7) \in [49, 58]$**. [Small Ramsey Numbers, revision 18](https://www.combinatorics.org/ds1)
- The asymptotic diagonal problem is separate from these finite cases. The first exponential improvement below base 4 was by Campos, Griffiths, Morris, and Sahasrabudhe. A December 2026 preprint reports base $3.4451$ for sufficiently large $k$. [Published breakthrough](https://annals.math.princeton.edu/2026/203-3/p04), [2026 preprint](https://arxiv.org/abs/2612.04894)

## First Milestone & Scope

- **First milestone**: Pick one concrete target (e.g., $R(4,6) \in [36, 40]$ or $R(5,5) \in [43, 46]$), implement an exact clique/independent-set verifier and either a symmetry-reduced graph search (lower bound) or an SDP/flag-algebra relaxation (upper bound), and reproduce a known benchmark bound.
- **Useful partial progress**: Construct a new record-breaking $(s,t)$-Ramsey graph (e.g., 43-vertex $(5,5)$-graph or 36-vertex $(4,6)$-graph); tighten an SDP/LP upper bound; or improve the asymptotic diagonal bound as a separately scoped target.
- **Out of scope**: Unverified heuristic clique counts or floating-point SDP bounds without rigorous dual certification.
- **Pivot / stop**: Pivot if a new symmetry family or SDP relaxation beats a baseline and survives hostile checking; pause when search/relaxation saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify the lower-bound witnesses for $R(3,3)=6$ (the 5-cycle), $R(3,4)=9$ (the 8-vertex Möbius ladder), and $R(4,4)=18$ (the 17-vertex Paley graph).
- **Negative controls**:
  - *Impossible orders*: Add a vertex to a valid 17-vertex $(4,4)$-graph or 8-vertex $(3,4)$-graph and require the verifier to find a forbidden clique or independent set.
  - *SDP/LP upper-bound sanity*: Any relaxation returning an upper bound below known exact values ($R(4,4) = 18$, $R(3,5) = 14$) has a formulation bug.

## Verification

- Lower bounds: explicit adjacency matrix + independent Python exact clique check verifying $\omega(G) < s$ and $\alpha(G) < t$.
- Upper bounds: explicit dual SDP/LP certificate verified in exact rational or interval arithmetic, or a formal proof audited by blind referees.
