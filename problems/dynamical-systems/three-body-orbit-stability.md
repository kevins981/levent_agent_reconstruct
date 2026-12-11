# KAM Stability of a Planar Three-Body Orbit

**Category** · Celestial mechanics and dynamical systems

## Problem

For the planar Newtonian three-body equations with equal masses, certify Kolmogorov–Arnold–Moser (KAM) stability near a specific collision-free periodic orbit whose KAM stability has yet to be established. State the reductions used and the precise conclusion, such as the existence of nearby invariant tori in the reduced phase space.

## Known Frontier

Kapela and Simó proved KAM stability for the figure-eight orbit and two rotating-eight orbits. Hristov, Hristova, and Tanikawa report 971 initial conditions for linearly stable collision-free periodic orbits in the equal-mass, zero-angular-momentum planar problem. Use their catalogue to select a candidate and check for prior nonlinear results on that orbit. [KAM proof and method](https://arxiv.org/abs/1105.3235), [Orbit catalogue](https://www.sciencedirect.com/science/article/pii/S1384107626000114)

## First Milestone & Scope

- Reproduce a published certificate step for the figure eight. For the new target, pin the catalogue entry, initial-condition convention, period, and symmetry or reduction assumptions.
- Certify a fixed point of a reduced Poincaré return map with validated integration and root enclosures. Record a certified separation from collisions. This is useful partial progress even if the KAM step remains open.
- Bound the needed return-map derivatives and check the nonresonance and normal-form nondegeneracy conditions of a specific KAM theorem.

## Positive Checks & Negative Controls

- Use the published figure-eight proof and its computations as a positive control. [Verification programs](https://ww2.ii.uj.edu.pl/~kapela/papers/KAM/)
- Test that the checks flag an enclosure admitting a collision or a resonance forbidden by the chosen theorem. An inconclusive enclosure leaves the proof obligation open.

## Verification

Provide the equations, section and coordinates, interval enclosures, and reproducible code. Have a referee audit the reduction, numerical error bounds, and each hypothesis of the KAM theorem. Linear stability and long numerical integrations are exploratory evidence.
