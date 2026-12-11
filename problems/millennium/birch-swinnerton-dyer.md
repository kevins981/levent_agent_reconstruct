# Birch and Swinnerton-Dyer Conjecture

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

For an elliptic curve $E/\mathbb{Q}$, prove that the algebraic rank of its Mordell–Weil group $E(\mathbb{Q})$ equals the analytic rank $\operatorname{ord}_{s=1} L(E, s)$, and that the leading Taylor coefficient at $s=1$ matches the BSD formula (including finiteness of the Tate–Shafarevich group $\Sha(E/\mathbb{Q})$).

## Known Frontier

- Known for analytic rank $0$ and $1$ (Gross–Zagier, Kolyvagin, Wiles–Taylor et al.).
- Completely open for analytic rank $\ge 2$ (no single general mechanism proves $\operatorname{rank}_{\mathrm{alg}}(E) \ge 2$ from $\operatorname{ord}_{s=1} L(E, s) \ge 2$).
- Average rank of all elliptic curves over $\mathbb{Q}$ is bounded above by $0.885$ (Bhargava–Shankar); a positive proportion have rank $0$ and a positive proportion have rank $1$.

## Stepping Stones

- Improve unconditional upper bounds on the average rank or proportion of rank-0 / rank-1 elliptic curves in a natural family (e.g., quadratic twists).
- Establish new unconditional bounds on the size of $p$-Selmer groups or $\Sha(E/\mathbb{Q})[p]$ in concrete families.
- Identify a computable obstruction or explicit-formula bound relating zero distribution of $L(E,s)$ near $s=1$ to analytic rank (analogous to the Weil explicit-formula methods for $\zeta(s)$).

## Negative Controls

- **Curves of analytic rank 0 and 1**: any rank-bounding formula must agree with known Gross–Zagier / Kolyvagin values without over-certifying.
- **Fake $L$-functions / Dirichlet series** satisfying a functional equation with root number $+1$ or $-1$ but lacking modularity/Euler-product integrality: any analytic argument claiming algebraic rank consequences must fail here.
- **High-rank curves with large $\Sha$** (e.g., from LMFDB): numerical sanity checks against known conductor/rank/regulator tables.

## Verification

- Explicit, unconditional analytic or algebraic proofs with every dependency (modularity, GRH vs. unconditional) stated clearly.
- Python/Sage-style numerical verification on explicit elliptic curves and quadratic-twist families.
