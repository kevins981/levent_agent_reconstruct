# Log-Rank Conjecture (Communication Complexity)

**Category:** CS & ML Frontier (1988)

## Problem

For any Boolean function $f: X \times Y \to \{0, 1\}$ with communication matrix $M_f$ of real rank $r = \operatorname{rank}_{\mathbb{R}}(M_f)$, determine whether $D(f) \le C(\log_2(2+r))^c$ for universal constants $C,c>0$, where $D(f)$ is deterministic communication complexity.

## Known Frontier

- **Upper bound**: Sudakov and Tomon proved $D(f)=O(\sqrt r)$, removing Lovett’s logarithmic factor. Google Research’s November 2026 preprint reports $O(r^{1/2-\varepsilon})$ for $\varepsilon=5\times10^{-6}$. The polylogarithmic conjecture remains open. [Sudakov–Tomon](https://arxiv.org/abs/2311.18524), [Google Research preprint](https://github.com/google-research/google-research/blob/master/cogentic_research_papers/logrank_conjecture/paper.pdf)
- **Lower bound**: Göös, Pitassi, and Watson obtained a near-quadratic separation. Song’s 2026 preprint reports $D(f)=\Omega((\log r)^2/\log\log r)$ on an explicit family. [Song’s preprint and earlier bounds](https://arxiv.org/abs/2608.01812)
- **Key barrier**: The log-approximate-rank conjecture was *disproved* (Chattopadhyay–Mande–Sherif 2019), so any proof of the exact log-rank conjecture cannot establish the analogous general bound using approximate rank alone. [Counterexample](https://eccc.weizmann.ac.il/report/2018/176/)

## First Milestone & Scope

- **First milestone**: Reproduce Lovett's $O(\sqrt{r} \log r)$ monochromatic-rectangle proof (or the Kushilevitz / GPW separation construction) with explicit constants and a Python testbed computing exact rank, monochromatic rectangle size, and $D(f)$ on small Boolean matrices.
- **Useful partial progress**: Improve the reported exponent $1/2-5\times10^{-6}$ or sharpen a monochromatic-rectangle bound beyond the corresponding preprint baseline; construct an explicit Boolean matrix family with $D(f) = \Omega((\log r)^{2 + \varepsilon})$; or tighten a barrier on discrepancy / approximate-rank methods.
- **Out of scope**: Heuristic separations verified only on tiny $n$ without an asymptotic family and proof.
- **Pivot / stop**: Pivot if a new rectangle-finding lemma or explicit lifting construction beats the current exponent and survives hostile review; pause once internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify any rectangle-size or fooling-set bound in Python on small explicit Boolean matrices (identity, disjointness, equality, the verified Kushilevitz example) where exact rank and $D(f)$ are known.
- **Negative controls**:
  - *Approximate-rank barrier*: Test the analogous polylogarithmic upper-bound claim on the Sink-XOR counterexample.
  - *Rank implementation*: Verify that the $n\times n$ identity has rank $n$ and that an exact rank routine preserves rank when a row is duplicated.

## Verification

- Upper bounds: self-contained proof of the rectangle-size / protocol-depth recursion with explicit constants audited by blind hostile referees.
- Lower bounds: explicit matrix family + verified exact factorization $M = U V^\top$ (upper-bounding rank) + verified communication lower bound (for example, a lifting theorem).
