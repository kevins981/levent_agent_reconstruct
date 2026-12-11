# Hadwiger–Nelson Problem (Chromatic Number of the Plane)

**Category:** Classic Open Conjecture (1950)

## Problem

Determine the chromatic number $\chi(\mathbb{R}^2)$ of the unit-distance graph of the Euclidean plane: the minimum number of colors needed to color every point in $\mathbb{R}^2$ so that no two points at Euclidean distance $1$ share the same color.

## Known Frontier

- The established bounds are $5 \le \chi(\mathbb{R}^2) \le 7$. A 2026 OpenAI preprint reports a formally verified lower bound of 6, which would leave $\{6,7\}$. Its argument gives no explicit finite witness. The exact value remains open. [Preprint and formalization](https://github.com/openai/math/tree/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026)
- The classical upper bound uses a periodic seven-coloring of small hexagons, with same-colored tiles separated by more than unit distance.
- Lower bound was stuck at $4$ (Moser spindle, 7 vertices) for over 60 years until Aubrey de Grey (2018) constructed a 1,581-vertex 5-chromatic unit-distance graph. Parts later gave a 509-vertex witness. Heule and Przybocki report a 449-vertex witness in their 2026 preprint. [449-vertex construction](https://arxiv.org/abs/2611.28518)

## First Milestone & Scope

- **First milestone**: Build an exact-coordinate algebraic unit-distance graph generator + SAT coloring verifier in Python, reproduce a verified 4-chromatic (Moser spindle) and small 5-chromatic construction, and define a targeted search for either a smaller 5-chromatic graph, an explicit graph requiring at least six colors, or a six-coloring of the plane.
- **Useful partial progress**: Construct an explicit finite unit-distance graph requiring at least six colors, construct a valid six-coloring of the plane, or beat the reported 449-vertex five-chromatic benchmark.
- **Out of scope**: Floating-point near-unit-distance graphs without a rigorous certificate of all claimed unit distances.
- **Pivot / stop**: Pivot if a new algebraic point set or coloring template beats a known record and survives hostile verification; pause once promising templates saturate.

## Positive Checks & Negative Controls

- **Positive check**: Pipeline must verify exact unit distances on the 7-vertex Moser spindle ($\chi = 4$) and certify non-3-colorability + valid 4-coloring via SAT.
- **Negative controls**:
  - *Moser spindle & known 4-colorable graphs*: verify the four-coloring. Certify non-three-colorability only for controls known to need four colors.
  - *Perturbed / near-unit edges* ($1 \pm 10^{-6}$): exact symbolic verifier must reject any edge whose squared distance is not algebraically equal to $1$.

## Verification

- Lower bounds: exact coordinates over an explicit number field (e.g., $\mathbb{Q}(\sqrt{3}, \sqrt{11}, \dots)$), exact symbolic unit-distance check, and an independently checked UNSAT certificate for the color count being excluded. To claim an exact chromatic number, also provide a coloring at that number.
- Upper bounds: explicit geometric/periodic coloring + proof that no monochromatic pair has distance $1$, including tile boundaries.
