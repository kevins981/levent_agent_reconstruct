# 3D Navier–Stokes Existence and Smoothness

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

Determine whether smooth, divergence-free initial data with finite energy on $\mathbb{R}^3$ (or $\mathbb{T}^3$) always produces a globally smooth solution to the 3D incompressible Navier–Stokes equations, or whether finite-time blowup can occur.

## Known Frontier

- **Global regularity** is open; supercritical scaling means $L^2$ energy and $\dot{H}^1$ enstrophy dissipation do not control the nonlinearity at small scales.
- **Partial regularity**: Caffarelli–Kohn–Nirenberg bounds the 1D parabolic Hausdorff measure of any singular set to zero; Prodi–Serrin and Escauriaza–Seregin–Šverák ($L^\infty_t L^3_x$) give conditional regularity criteria.
- **Blowup side**: Tao (2016) proved finite-time blowup for an averaged Navier–Stokes model preserving the energy identity and harmonic-analysis estimates; Chen–Hou established computer-assisted blowup for 3D Euler with boundary.

## First Milestone & Scope

- **First milestone**: Reproduce one sharp conditional regularity criterion (or Tao's averaged-model blowup mechanism) with explicit constants, and identify the exact supercritical gap where standard energy/harmonic-analysis estimates break down.
- **Useful partial progress**: Sharpen a scaling-invariant or log-improved regularity criterion; prove a new barrier extending Tao's averaged-equation obstruction; or establish existence/non-existence of a concrete self-similar blowup ansatz.
- **Out of scope**: Unverified heuristic turbulence models or purely numerical blowup claims without rigorous error/stability bounds.
- **Pivot / stop**: Pivot if a sharper conditional criterion or new obstruction survives hostile review; pause for a human PDE expert once internal review saturates.

## Positive Checks & Negative Controls

- **Positive check**: Verify all functional inequalities and spectral/ODE reductions numerically in Python across scales and known smooth exact solutions (e.g., Taylor–Green / Beltrami flows).
- **Negative controls**:
  - *2D Navier–Stokes*: globally smooth for all smooth data; any blowup mechanism must genuinely use 3D vortex stretching and fail in 2D.
  - *Hyperdissipative Navier–Stokes* with $(-\Delta)^\alpha$, $\alpha \ge 5/4$: globally smooth; any blowup argument must fail once $\alpha \ge 5/4$.
  - *Tao's averaged model*: blows up while obeying the energy identity and Littlewood–Paley bounds; any regularity proof using only those inputs must fail here.

## Verification

- Rigorous PDE estimates with explicit function-space norms and constants audited by blind hostile referees.
- Reproducible Python scripts checking numerical profiles and inequality constants across aspect ratios and scales.
