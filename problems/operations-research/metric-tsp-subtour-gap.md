# The 4/3 Conjecture for the Metric TSP Subtour LP

**Category** · Operations research

## Problem

For symmetric metric traveling salesman instances, prove that the optimal Hamiltonian tour costs at most $4/3$ times the optimum of the subtour elimination linear program, or give a metric instance violating the bound. The LP requires degree two at every vertex and weight at least two across every nontrivial cut, with edge variables in $[0,1]$.

## Known Frontier

Known families give a lower bound of $4/3$ on the worst-case ratio. Karlin, Klein, and Oveis Gharan proved an upper bound strictly below $3/2$. A 2026 preprint reports a larger explicit improvement over $3/2$, leaving the $4/3$ conjecture open. [Gap theorem](https://arxiv.org/abs/2105.10043), [Sharper explicit bound](https://arxiv.org/abs/2609.34600)

## First Milestone & Scope

- Reproduce a small tour optimum and subtour LP optimum in exact arithmetic. Then verify a known lower-bound construction approaching $4/3$.
- Prove a rounding or structural lemma for a precisely specified subclass with no known matching theorem. Alternatively, search for a rational counterexample and verify it independently.

## Positive Checks & Negative Controls

- On a four-vertex cycle metric with unit cycle edges and diagonals of cost two, recover tour and LP optima of four.
- Reject an LP solution consisting of two disjoint triangles, even though every vertex has degree two. Also reject a distance matrix violating the triangle inequality.

## Verification

For a counterexample, certify the metric, give a feasible rational LP solution, and prove that every tour costs more than $4/3$ times its value. For an exact ratio, certify both optima. For a universal or subclass upper bound, give a proof that applies to every instance in the stated class and measures cost against the subtour LP.
