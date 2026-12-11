# Hadamard Matrix of Order 668

**Status (December 2026)** · Solved construction. Use this brief to test independent verification.

Alpöge, Voinov, and Reynolds-Haertle announced a real Hadamard matrix of order 668 in August 2026, along with constructions at the other previously unresolved orders below 2000. Egan, Kotsireas, London, and Ó Catháin independently checked those constructions. The general Hadamard conjecture remains open. [Independent verification and survey](https://arxiv.org/abs/2610.27175)

## Benchmark

Recover the announced 668-by-668 matrix from the construction data and verify it independently. Check the shape and all entries, then compute the row Gram matrix in exact integer arithmetic and require $HH^\top=668I$. Widen fixed-width integers before multiplication. [Construction data](https://epoch.ai/frontiermath/open-problems/hadamard), [Reconstructed matrix fixture](https://github.com/nreff/hadamard-search/blob/main/fixtures/known/hm-668/matrix.txt)

- **Positive control** · Verify a known small Hadamard matrix before checking the 668 construction.
- **Negative controls** · Flip one entry of a valid matrix and require rejection. Test a malformed matrix and one with a zero entry.
- **Deliverable** · Record the data version or checksum, the verification code, and the outcome of each check.
