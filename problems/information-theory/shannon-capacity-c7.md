# Zero-Error Shannon Capacity of the Seven-Cycle

**Category** · Information theory

## Problem

Determine the zero-error Shannon capacity $\Theta(C_7)=\sup_{n\ge1}\alpha(C_7^{\boxtimes n})^{1/n}$. A code in the $n$th strong power consists of distinct words over $\mathbb Z/7\mathbb Z$. Every distinct pair must differ by a nonzero, nonadjacent residue in at least one coordinate, so the two words can be distinguished without error.

## Known Frontier

The exact capacity remains open. Finite independent sets give lower bounds and the Lovász theta function gives an upper bound. The bounds ledger lists recent constructions, including a formally verified finite code. [Current bounds and certificates](https://teorth.github.io/optimizationproblems/constants/9a.html)

## First Milestone & Scope

- Verify a small construction from the ledger with an independent checker. Pin the strongest current lower-bound certificate and use its normalized rate as the benchmark.
- Search for a larger code at a fixed length, or a smaller code with a better rate. A finite code improves the global lower bound only if its normalized rate beats the current one. An upper-bound route needs a bound on capacity, for example a certified bound uniform in block length.

## Positive Checks & Negative Controls

- Verify $\alpha(C_7)=3$ in one coordinate. On $C_5$, check that the five words $(i,2i)$ modulo 5 form a length-two code, giving the known rate $\sqrt{5}$.
- Reject duplicate words and the pair $(0,0),(1,6)$ for $C_7$. Every coordinate in that pair is equal or adjacent modulo 7, so the words are confusable.

## Verification

For a lower bound, give explicit codewords or a compact construction with a proof of its size and that every pair is distinguishable. Check the resulting rate with exact integer comparisons or rigorous enclosures. For an upper bound, show why the certificate bounds the asymptotic capacity.
