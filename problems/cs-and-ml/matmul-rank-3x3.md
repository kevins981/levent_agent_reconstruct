# 3x3 Matrix Multiplication Bilinear Rank

**Category:** CS & ML Frontier

## Problem

Determine the exact bilinear rank $R(\langle 3, 3, 3 \rangle)$ of $3 \times 3$ matrix multiplication over $\mathbb{R}$ or $\mathbb{Q}$. A bilinear algorithm writes $AB$ as a sum of terms, each a fixed output matrix times a product of one linear form in $A$ and one in $B$. The minimum number of such terms is the rank over the chosen field.

## Known Frontier

- **Rational and real rank**: Bläser’s lower bound is 19 and Laderman’s upper bound is 23. [Rank bounds and references](https://arxiv.org/abs/2610.11823)
- **Binary and integer coefficients**: Tomar’s 2026 preprint gives exact rank 23 over $\mathbb{F}_2$ with a Lean verification. Reduction modulo 2 rules out integer-coefficient schemes of rank at most 22. The reduction does not apply to arbitrary rational coefficients. [Tomar’s proof](https://arxiv.org/abs/2610.11823)
- **Complex border rank** is a separate target, with classical bounds $17 \le \underline{R} \le 20$. [Border-rank references](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/arithmetic-and-complexity/AC-03/README.md)
- Practical side frontier: minimizing **additive complexity** (additions/subtractions) and **numerical stability** (growth factor) at rank 23, or improving rank for rectangular tensors like $\langle 3, 3, 4 \rangle$ or $\langle 4, 4, 4 \rangle$ over $\mathbb{R}$.

## First Milestone & Scope

- **First milestone**: Build an exact algebraic tensor-rank verifier in Python (`sympy` / exact rationals), reproduce Strassen's rank-7 $\langle 2,2,2 \rangle$ and Laderman's rank-23 $\langle 3,3,3 \rangle$ schemes (or reproduce Bläser's rank-19 lower bound), and establish baseline additive count and stability constants.
- **Useful partial progress**: Find a rank $\le 22$ exact scheme for $\langle 3,3,3 \rangle$ over $\mathbb{R}$ or $\mathbb{Q}$; push the lower bound over $\mathbb{R}$ from $19$ to $20$; beat border rank $20$; or improve additive complexity / stability at rank 23.
- **Out of scope**: Approximate schemes with nonzero residual unless explicitly framed as border rank ($\varepsilon \to 0$) with a rigorous limit proof.
- **Pivot / stop**: Pivot if a new symmetry/flip-graph search or flattening lower bound beats a baseline and passes exact referee verification; pause once search saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verifier must accept Strassen's rank-7 scheme for $\langle 2,2,2 \rangle$ and Laderman's rank-23 scheme for $\langle 3,3,3 \rangle$ with exact zero residual.
- **Negative controls**:
  - *Lower-bound sanity*: Any lower-bound proof technique applied to $\langle 2,2,2 \rangle$ must yield $\le 7$ (never $\ge 8$, since Strassen achieves $7$).
  - *Search sanity*: Feed the verifier a six-term truncation of Strassen’s scheme and require an exact nonzero residual.

## Verification

- Upper bounds: exact algebraic verification in Python (exact rationals or an explicitly represented real algebraic field) that $\sum_{r=1}^R u_r \otimes v_r \otimes w_r = T_{\langle 3,3,3 \rangle}$ with zero residual, independently re-run by a referee.
- Lower bounds: self-contained linear-algebraic / algebraic-geometry proof with every flattening or substitution step checked on small tensors.
