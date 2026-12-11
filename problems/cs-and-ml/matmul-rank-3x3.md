# 3x3 Matrix Multiplication Bilinear Rank

**Category:** CS & ML Frontier

## Problem

Determine the exact bilinear rank $R(\langle 3, 3, 3 \rangle)$ of $3 \times 3$ matrix multiplication over $\mathbb{R}$ (or $\mathbb{Q}$ / $\mathbb{F}_2$): the minimum number of scalar multiplications needed to compute $C = AB$ for $A, B \in \mathbb{R}^{3 \times 3}$.

## Known Frontier

- **Upper bound**: **23** over $\mathbb{R}$ and $\mathbb{Z}$ (Laderman 1976; AlphaTensor also found 23 over $\mathbb{F}_2$ and $\mathbb{Z}$, and 23 remains unbeaten over $\mathbb{R}$).
- **Lower bound**: **19** over any field (Bläser 2003); **20** over $\mathbb{F}_2$.
- **Border rank**: $\underline{R}(\langle 3, 3, 3 \rangle) \in [17, 20]$.
- Related practical frontier: minimizing **additive complexity** (number of additions/subtractions) and **numerical stability** (growth factor) at rank 23, or improving rank for rectangular tensors like $\langle 3, 3, 4 \rangle$ or $\langle 4, 4, 4 \rangle$ over $\mathbb{R}$.

## Stepping Stones

- Find a rank $\le 22$ exact decomposition of $\langle 3, 3, 3 \rangle$ over $\mathbb{R}$ or $\mathbb{F}_2$.
- Push the lower bound on $R(\langle 3, 3, 3 \rangle)$ over $\mathbb{R}$ from $19$ to $20$ (e.g., via substitution method, Koszul flattenings, or Young flattenings).
- Improve the border rank upper bound below $20$, or improve the additive complexity / numerical stability constant of a rank-23 scheme.

## Negative Controls

- Test any lower-bound proof technique on $\langle 2, 2, 2 \rangle$ (exact rank is $7$, Strassen 1969): any method claiming rank $\ge 8$ for $\langle 2, 2, 2 \rangle$ is broken.
- Test any numerical/gradient rank-search pipeline on $\langle 2, 2, 2 \rangle$ at rank $6$ (must fail to reach zero residual) and rank $7$ (must succeed).

## Verification

- Upper bounds: exact algebraic verification in Python (`sympy` or exact rational arithmetic) that $\sum_{r=1}^R u_r \otimes v_r \otimes w_r = T_{\langle 3,3,3 \rangle}$ with zero residual.
- Lower bounds: self-contained linear-algebraic / algebraic-geometry proof with every flattening or substitution step checked on small tensors.
