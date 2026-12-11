# Hadamard Conjecture (Order n = 668)

**Category:** Classic Open Conjecture (1893)

## Problem

Determine whether a Hadamard matrix of order $n = 668$ exists: a $668 \times 668$ matrix $H$ with entries in $\{-1, +1\}$ satisfying $H H^\top = 668 I$.

## Known Frontier

- Hadamard (1893) conjectured that a Hadamard matrix exists for every order $n$ divisible by $4$.
- After Kharaghani and Tayfeh-Rezaie constructed order $428$ in 2005, **$n = 668 = 4 \times 167$** is the smallest open order (followed by $716, 892, \dots$).
- Standard construction templates reduce the search space dramatically via circulant/block structures: **Goethals–Seidel arrays** (4 circulant blocks of size $167$), **Williamson-type**, **Turyn-type**, or **supplementary difference sets (SDS)** over $\mathbb{Z}_{167}$.

## Stepping Stones

- Construct an explicit $668 \times 668$ Hadamard matrix (instant resolution of the smallest open case).
- Discover a new algebraic reduction, PSD/spectral filter, or SAT/symmetry-breaking encoding that rules out or searches a previously unreachable family of $4$-block circulant / SDS parameters for $v = 167$.
- Prove a non-existence theorem for a concrete structured subclass (e.g., specific Williamson/Paley-type parameter sets at $v = 167$).

## Negative Controls

- Test any construction pipeline on **known orders** ($n = 4 \cdot 11 = 44$, $n = 4 \cdot 23 = 92$, $n = 4 \cdot 47 = 188$) as positive controls.
- Test any non-existence / spectral obstruction argument against $n = 428$ ($v = 107$, where a Goethals–Seidel / T-sequence construction *does* exist) and against impossible orders ($n \equiv 2 \pmod 4$, $n > 2$).

## Verification

- Direct 3-line Python check: `H.shape == (668, 668)`, `set(H.flatten()) <= {-1, 1}`, and `np.array_equal(H @ H.T, 668 * np.eye(668, dtype=int))`.
- For non-existence proofs in a subclass: independent enumeration/SAT verification on smaller prime $v \equiv 3 \pmod 4$.
