# Birch and Swinnerton-Dyer Conjecture

**Category:** Millennium Prize Problem (US$1,000,000 prize)

## Problem

For an elliptic curve $E/\mathbb{Q}$, prove that the algebraic rank of its Mordell–Weil group $E(\mathbb{Q})$ equals the analytic rank $\operatorname{ord}_{s=1} L(E, s)$, and that the leading Taylor coefficient at $s=1$ matches the BSD formula (including finiteness of the Tate–Shafarevich group $\text{Ш}(E/\mathbb{Q})$).

## Known Frontier

- Gross–Zagier and Kolyvagin, together with modularity, give rank equality and finiteness of the Tate–Shafarevich group when analytic rank is $0$ or $1$. The full leading-coefficient formula is a separate assertion. Rank equality remains open in general in analytic rank $\ge 2$. [Clay problem statement](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)
- Bhargava and Shankar showed that the average algebraic rank is below $0.885$ when curves over $\mathbb{Q}$ are ordered by height. Positive proportions have rank $0$ and rank $1$. [Average rank theorem](https://arxiv.org/abs/1312.7859)

## First Milestone & Scope

- **First milestone**: Reproduce a baseline analytic rank bound (via Weil's explicit formula for $L(E, s)$) or a $p$-Selmer average-rank bound in a concrete family, with explicit constants and numerical checks on explicit curves.
- **Useful partial progress**: Improve unconditional upper bounds on average rank or proportions of rank-0/rank-1 curves in a natural family (e.g., quadratic twists); tighten $\text{Ш}(E/\mathbb{Q})[p]$ bounds; or sharpen explicit-formula rank bounds.
- **Out of scope**: Conditional results assuming GRH unless explicitly marked as conditional baselines.
- **Pivot / stop**: Pivot if a new unconditional family-average or explicit-formula bound survives hostile review; pause for a human number theorist if internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Check the implementation on LMFDB curves with independently certified algebraic ranks $0, 1, 2, 3$. State whether each bound is on analytic or algebraic rank.
- **Negative controls**:
  - *Root-number controls*: use certified curves with equal root number and different ranks to catch arguments that infer exact rank from parity alone.
  - *Curves with nontrivial $\text{Ш}$*: check that Selmer-rank arguments distinguish true Mordell–Weil rank from $\text{Ш}[p]$.

## Verification

- Self-contained analytic or algebraic proof with every assumption (unconditional vs. GRH) audited by blind hostile referees.
- Reproducible Python scripts verifying explicit curves, conductors, and explicit-formula test functions.
