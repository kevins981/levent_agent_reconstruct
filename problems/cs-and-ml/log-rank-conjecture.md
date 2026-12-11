# Log-Rank Conjecture (Communication Complexity)

**Category:** CS & ML Frontier (1988)

## Problem

For any Boolean function $f: X \times Y \to \{0, 1\}$ with communication matrix $M_f$ of real rank $r = \operatorname{rank}_{\mathbb{R}}(M_f)$, determine whether the deterministic communication complexity satisfies $D(f) \le (\log_2 r)^c$ for some universal constant $c$.

## Known Frontier

- **Upper bound**: $D(f) = O(\sqrt{r} \log r)$ (Lovett 2014; refined monochromatic-rectangle bounds via Sudakov–Tomon).
- **Lower bound (best explicit separation)**: $D(f) = \Omega((\log r)^2)$ (Göös–Pitassi–Watson 2015, improving Kushilevitz's $1.631$ exponent).
- **Key barrier**: The log-approximate-rank conjecture was *disproved* (Chattopadhyay–Mande–Sherif 2019), so any proof of the exact log-rank conjecture must genuinely exploit exact rank rather than approximate rank.

## First Milestone & Scope

- **First milestone**: Reproduce Lovett's $O(\sqrt{r} \log r)$ monochromatic-rectangle proof (or the Kushilevitz / GPW separation construction) with explicit constants and a Python testbed computing exact rank, monochromatic rectangle size, and $D(f)$ on small Boolean matrices.
- **Useful partial progress**: Beat $O(\sqrt{r} \log r)$ (e.g., $O(r^{1/2 - \varepsilon})$ or sharper monochromatic rectangle size); construct an explicit Boolean matrix family with $D(f) = \Omega((\log r)^{2 + \varepsilon})$; or tighten a barrier on discrepancy / approximate-rank methods.
- **Out of scope**: Heuristic separations verified only on tiny $n$ without an asymptotic family and proof.
- **Pivot / stop**: Pivot if a new rectangle-finding lemma or explicit lifting construction beats the current exponent and survives hostile review; pause once internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify any rectangle-size or fooling-set bound in Python on small explicit Boolean matrices (identity, disjointness, equality, Kushilevitz's 6-variable gadget) where exact rank and $D(f)$ are known.
- **Negative controls**:
  - *Approximate-rank barrier*: Any upper-bound proof that still works if exact rank is replaced by $\varepsilon$-approximate rank is invalid (refuted by sink-of-DAG / cheated-index counterexamples).
  - *Random / high-rank matrices*: Check that lower-bound constructions actually have low exact rank via explicit factorization $M = U V^\top$.

## Verification

- Upper bounds: self-contained proof of the rectangle-size / protocol-depth recursion with explicit constants audited by blind hostile referees.
- Lower bounds: explicit matrix family + verified exact factorization $M = U V^\top$ (upper-bounding rank) + verified communication lower bound (fooling set, corruption, or lifting theorem).
