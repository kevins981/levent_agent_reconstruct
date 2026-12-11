# Hadwiger–Nelson Problem (Chromatic Number of the Plane)

**Category:** Classic Open Conjecture (1950)

## Problem

Determine the chromatic number $\chi(\mathbb{R}^2)$ of the unit-distance graph of the Euclidean plane: the minimum number of colors needed to color every point in $\mathbb{R}^2$ so that no two points at Euclidean distance $1$ share the same color.

## Known Frontier

- Currently pinned to **$\chi(\mathbb{R}^2) \in \{5, 6, 7\}$**.
- Upper bound $7$ comes from a hexagonal tiling of diameter $< 1$.
- Lower bound was stuck at $4$ (Moser spindle, 7 vertices) for over 60 years until Aubrey de Grey (2018) constructed a 1,581-vertex 5-chromatic unit-distance graph (later reduced to ~509 vertices by Heule and Polymath16).

## First Milestone & Scope

- **First milestone**: Build an exact-coordinate algebraic unit-distance graph generator + SAT coloring verifier in Python, reproduce a verified 4-chromatic (Moser spindle) and small 5-chromatic construction, and define a targeted search for either a smaller 5-chromatic graph, a 6-chromatic graph, or a 6-coloring tiling.
- **Useful partial progress**: Construct a 6-chromatic finite unit-distance graph; construct a valid 6-coloring of $\mathbb{R}^2$; beat the current smallest 5-chromatic vertex count (~509); or tighten measurable / fractional chromatic number bounds $\chi_f(\mathbb{R}^2)$.
- **Out of scope**: Floating-point near-unit-distance graphs without exact algebraic coordinates.
- **Pivot / stop**: Pivot if a new algebraic point set or coloring template beats a known record and survives hostile verification; pause once promising templates saturate.

## Positive Checks & Negative Controls

- **Positive check**: Pipeline must verify exact unit distances on the 7-vertex Moser spindle ($\chi = 4$) and certify non-3-colorability + valid 4-coloring via SAT.
- **Negative controls**:
  - *Moser spindle & known 4-colorable graphs*: solver must certify $\chi = 4$, never $5$.
  - *Perturbed / near-unit edges* ($1 \pm 10^{-6}$): exact symbolic verifier must reject any edge whose squared distance is not algebraically equal to $1$.

## Verification

- Lower bounds: exact coordinates over an explicit number field (e.g., $\mathbb{Q}(\sqrt{3}, \sqrt{11}, \dots)$), exact symbolic unit-distance check, and independent SAT UNSAT verification.
- Upper bounds: explicit geometric/periodic coloring + proof that no monochromatic pair has distance $1$.
