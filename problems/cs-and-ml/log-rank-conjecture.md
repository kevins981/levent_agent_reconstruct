# Log-Rank Conjecture (Communication Complexity)

**Category:** CS & ML Frontier (1988)

## Problem

For any Boolean function $f: X \times Y \to \{0, 1\}$ with communication matrix $M_f$ of real rank $r = \operatorname{rank}_{\mathbb{R}}(M_f)$, determine whether the deterministic communication complexity satisfies $D(f) \le (\log_2 r)^c$ for some universal constant $c$.

## Known Frontier

- **Upper bound**: $D(f) = O(\sqrt{r} \log r)$ (Lovett 2014; slightly refined by Sudakov–Tomon / Lovett's monochromatic rectangle bounds).
- **Lower bound (best explicit separation)**: $D(f) = \Omega((\log r)^2)$ (Göös–Pitassi–Watson 2015, improving Kushilevitz's $1.631$ exponent).
- **Related**: The log-approximate-rank conjecture was *disproved* (Chattopadhyay–Mande–Sherif 2019), showing that any proof of the exact log-rank conjecture must genuinely use exact rank rather than approximate rank.

## Stepping Stones

- **Upper bound**: Beat $O(\sqrt{r} \log r)$—e.g., prove $D(f) = O(r^{1/2 - \varepsilon})$ or improve the monochromatic rectangle size lower bound in low-rank Boolean matrices.
- **Lower bound**: Construct an explicit Boolean matrix family with $D(f) = \Omega((\log r)^{2 + \varepsilon})$ (beating the quadratic separation).
- Prove a sharper equivalence or barrier between log-rank, chromatic number of low-rank graphs, and sensitivity/block-sensitivity parameters.

## Negative Controls

- **Approximate rank**: Any upper-bound proof that only uses approximate rank (rather than exact rank) must fail, because the log-approximate-rank conjecture is false (sink-of-DAG / cheated-index counterexamples).
- Test any monochromatic-rectangle or fooling-set bound on small explicit Boolean matrices ($n \le 64$) where exact rank and $D(f)$ can be computed directly in Python.

## Verification

- Upper bounds: explicit proof of the rectangle-size / protocol-depth recursion with all constants checked.
- Lower bounds: explicit matrix family + verified rank upper bound (via explicit factorization $M = U V^\top$) and verified communication lower bound (fooling set, corruption, or lifting theorem).
