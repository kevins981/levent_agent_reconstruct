# Hadamard Conjecture (Order n = 668)

**Category:** Classic Open Conjecture (1893)

## Problem

Determine whether a Hadamard matrix of order $n = 668$ exists: a $668 \times 668$ matrix $H$ with entries in $\{-1, +1\}$ satisfying $H H^\top = 668 I$.

## Known Frontier

- Hadamard (1893) conjectured that a Hadamard matrix exists for every order $n$ divisible by $4$.
- After Kharaghani and Tayfeh-Rezaie constructed order $428$ in 2005, **$n = 668 = 4 \times 167$** is the smallest open order (followed by $716, 892, \dots$).
- Standard construction templates reduce the search space via circulant/block structures: **Goethals–Seidel arrays** (4 circulant blocks of size $167$), **Williamson-type**, **Turyn-type**, or **supplementary difference sets (SDS)** over $\mathbb{Z}_{167}$.

## First Milestone & Scope

- **First milestone**: Implement and verify a clean PSD / autocorrelation + Goethals–Seidel / SDS search-and-filter pipeline on smaller prime orders ($v = 11, 23, 47$), then map the exact algebraic constraints and feasible parameter space at $v = 167$.
- **Useful partial progress**: Construct an explicit $668 \times 668$ Hadamard matrix; discover a new algebraic reduction or spectral/SAT filter reaching previously unsearched $v = 167$ families; or prove non-existence for a concrete structured subclass at $v = 167$.
- **Out of scope**: Unverified approximate orthogonality or claims without an explicit matrix / formal obstruction proof.
- **Pivot / stop**: Stop immediately if a verified $668 \times 668$ matrix is found; otherwise pivot on new algebraic reductions or pause after exhausting promising templates.

## Positive Checks & Negative Controls

- **Positive check**: Pipeline must successfully construct verified Hadamard matrices at known prime-multiple orders $n = 44$ ($v=11$), $n = 92$ ($v=23$), and $n = 188$ ($v=47$).
- **Negative controls**:
  - *Impossible orders* ($n \equiv 2 \pmod 4$, $n > 2$, e.g., $n = 6, 10, 14$): any construction or existence argument must fail here.
  - *Known hard order $n = 428$ ($v = 107$)*: any proposed non-existence / spectral obstruction argument for $v \equiv 3 \pmod 4$ must not falsely rule out $n = 428$, where a construction exists.

## Verification

- Existence: exact Python check `H.shape == (668, 668)`, `set(H.flatten()) <= {-1, 1}`, and `np.array_equal(H @ H.T, 668 * np.eye(668, dtype=int))`, independently re-run by a referee.
- Non-existence in a subclass: formal proof + independent SAT/enumeration check on smaller $v \equiv 3 \pmod 4$.
