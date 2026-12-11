# Hadwiger–Nelson Problem (Chromatic Number of the Plane)

**Category:** Classic Open Conjecture (1950)

## Problem

Determine the chromatic number $\chi(\mathbb{R}^2)$ of the unit-distance graph of the Euclidean plane: the minimum number of colors needed to color every point in $\mathbb{R}^2$ so that no two points at Euclidean distance $1$ share the same color.

## Known Frontier

- Currently pinned to **$\chi(\mathbb{R}^2) \in \{5, 6, 7\}$**.
- Upper bound $7$ comes from a hexagonal tiling of diameter $< 1$.
- Lower bound was stuck at $4$ (Moser spindle, 7 vertices) for over 60 years until Aubrey de Grey (2018) constructed a 1,581-vertex 5-chromatic unit-distance graph (later reduced to ~509 vertices by Heule and Polymath16).

## Stepping Stones

- Construct a 6-chromatic finite unit-distance graph in $\mathbb{R}^2$ (pushes lower bound to $6$).
- Construct a valid 6-coloring of $\mathbb{R}^2$ (pushes upper bound to $6$).
- Construct a smaller 5-chromatic unit-distance graph (beating the current vertex-count record) or tighten measurable / fractional chromatic number bounds $\chi_f(\mathbb{R}^2)$.

## Negative Controls

- Test any SAT/coloring pipeline on the **Moser spindle** (must certify $\chi = 4$, not $5$) and on known 4-colorable subgraphs of de Grey's graph.
- Verify exact algebraic coordinates (not floating-point approximations): a graph with edges at distance $1 \pm 10^{-6}$ is invalid—require exact symbolic verification over a number field (e.g., $\mathbb{Q}(\sqrt{3}, \sqrt{11}, \dots)$).

## Verification

- For lower bounds: exact algebraic coordinates + verified unit distances + independent SAT UNSAT proof (DRAT/LRAT) that the graph is not $k$-colorable.
- For upper bounds: explicit periodic/geometric coloring + proof that no monochromatic pair has distance $1$.
