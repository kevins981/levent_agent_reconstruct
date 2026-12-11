# 3x3 Matrix Multiplication Bilinear Rank

**Category:** CS & ML Frontier

## Problem

Determine the exact bilinear rank $R(\langle 3, 3, 3 \rangle)$ of $3 \times 3$ matrix multiplication over $\mathbb{R}$ (or $\mathbb{Q}$ / $\mathbb{F}_2$): the minimum number of scalar multiplications needed to compute $C = AB$ for $A, B \in \mathbb{R}^{3 \times 3}$.

## Known Frontier

- **Upper bound**: **23** over $\mathbb{R}$ and $\mathbb{Z}$ (Laderman 1976; AlphaTensor also reached 23 over $\mathbb{F}_2$ and $\mathbb{Z}$, and 23 remains unbeaten over $\mathbb{R}$).
- **Lower bound**: **19** over any field (Bläser 2003); **20** over $\mathbb{F}_2$.
- **Border rank**: $\underline{R}(\langle 3, 3, 3 \rangle) \in [17, 20]$.
- Practical side frontier: minimizing **additive complexity** (additions/subtractions) and **numerical stability** (growth factor) at rank 23, or improving rank for rectangular tensors like $\langle 3, 3, 4 \rangle$ or $\langle 4, 4, 4 \rangle$ over $\mathbb{R}$.

## First Milestone & Scope

- **First milestone**: Build an exact algebraic tensor-rank verifier in Python (`sympy` / exact rationals), reproduce Strassen's rank-7 $\langle 2,2,2 \rangle$ and Laderman's rank-23 $\langle 3,3,3 \rangle$ schemes (or reproduce Bläser's rank-19 lower bound), and establish baseline additive count and stability constants.
- **Useful partial progress**: Find a rank $\le 22$ exact scheme for $\langle 3,3,3 \rangle$ over $\mathbb{R}$ or $\mathbb{F}_2$; push the lower bound over $\mathbb{R}$ from $19$ to $20$; beat border rank $20$; or improve additive complexity / stability at rank 23.
- **Out of scope**: Approximate schemes with nonzero residual unless explicitly framed as border rank ($\varepsilon \to 0$) with a rigorous limit proof.
- **Pivot / stop**: Pivot if a new symmetry/flip-graph search or flattening lower bound beats a baseline and passes exact referee verification; pause once search saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verifier must accept Strassen's rank-7 scheme for $\langle 2,2,2 \rangle$ and Laderman's rank-23 scheme for $\langle 3,3,3 \rangle$ with exact zero residual.
- **Negative controls**:
  - *Lower-bound sanity*: Any lower-bound proof technique applied to $\langle 2,2,2 \rangle$ must yield $\le 7$ (never $\ge 8$, since Strassen achieves $7$).
  - *Search sanity*: Numerical/flip-graph search on $\langle 2,2,2 \rangle$ at rank $6$ must fail to reach zero residual.

## Verification

- Upper bounds: exact algebraic verification in Python (`sympy` / exact rationals or $\mathbb{F}_2$) that $\sum_{r=1}^R u_r \otimes v_r \otimes w_r = T_{\langle 3,3,3 \rangle}$ with zero residual, independently re-run by a referee.
- Lower bounds: self-contained linear-algebraic / algebraic-geometry proof with every flattening or substitution step checked on small tensors.
