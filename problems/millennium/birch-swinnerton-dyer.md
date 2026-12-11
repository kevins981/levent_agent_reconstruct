# Birch and Swinnerton-Dyer Conjecture

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

For an elliptic curve $E/\mathbb{Q}$, prove that the algebraic rank of its Mordell–Weil group $E(\mathbb{Q})$ equals the analytic rank $\operatorname{ord}_{s=1} L(E, s)$, and that the leading Taylor coefficient at $s=1$ matches the BSD formula (including finiteness of the Tate–Shafarevich group $\text{Ш}(E/\mathbb{Q})$).

## Known Frontier

- Known for analytic rank $0$ and $1$ (Gross–Zagier, Kolyvagin, Wiles–Taylor et al.).
- Completely open for analytic rank $\ge 2$: no general mechanism proves $\operatorname{rank}_{\mathrm{alg}}(E) \ge 2$ from $\operatorname{ord}_{s=1} L(E, s) \ge 2$.
- Average rank of all elliptic curves over $\mathbb{Q}$ is bounded above by $0.885$ (Bhargava–Shankar); positive proportions have rank $0$ and rank $1$.

## First Milestone & Scope

- **First milestone**: Reproduce a baseline analytic rank bound (via Weil's explicit formula for $L(E, s)$) or a $p$-Selmer average-rank bound in a concrete family, with explicit constants and numerical checks on explicit curves.
- **Useful partial progress**: Improve unconditional upper bounds on average rank or proportions of rank-0/rank-1 curves in a natural family (e.g., quadratic twists); tighten $\text{Ш}(E/\mathbb{Q})[p]$ bounds; or sharpen explicit-formula rank bounds.
- **Out of scope**: Conditional results assuming GRH unless explicitly marked as conditional baselines.
- **Pivot / stop**: Pivot if a new unconditional family-average or explicit-formula bound survives hostile review; pause for a human number theorist if internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify any rank-bounding formula numerically in Python against known elliptic curves of rank $0, 1, 2, 3$ (e.g., standard Cremona/LMFDB conductors).
- **Negative controls**:
  - *Rank 0 and 1 curves*: must agree with Gross–Zagier / Kolyvagin values without over-certifying rank.
  - *Fake $L$-functions / Dirichlet series* with functional equation and root number $\pm 1$ but no modularity/Euler-product integrality: any purely analytic argument claiming algebraic rank consequences must fail here.
  - *Curves with nontrivial $\text{Ш}$*: check that Selmer-rank arguments distinguish true Mordell–Weil rank from $\text{Ш}[p]$.

## Verification

- Self-contained analytic or algebraic proof with every assumption (unconditional vs. GRH) audited by blind hostile referees.
- Reproducible Python scripts verifying explicit curves, conductors, and explicit-formula test functions.
