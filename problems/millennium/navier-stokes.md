# 3D Navier–Stokes Existence and Smoothness

**Category:** Millennium Prize Problem ($1,000,000)

## Problem

Determine whether smooth, divergence-free initial data with finite energy on $\mathbb{R}^3$ (or $\mathbb{T}^3$) always produces a globally smooth solution to the 3D incompressible Navier–Stokes equations, or whether finite-time blowup can occur.

## Known Frontier

- **Global regularity** is open; supercritical scaling means the conserved $L^2$ energy and $\dot{H}^1$ enstrophy dissipation do not control the nonlinearity at small scales.
- **Partial regularity**: Caffarelli–Kohn–Nirenberg bounds the 1D parabolic Hausdorff measure of any singular set to zero; Prodi–Serrin / Escauriaza–Seregin–Šverák ($L^\infty_t L^3_x$) give conditional regularity criteria.
- **Blowup side**: Tao (2016) proved finite-time blowup for an averaged Navier–Stokes model that preserves the energy identity and harmonic-analysis estimates; Hou–Luo / Chen–Hou established computer-assisted blowup for 3D Euler with boundary.

## Stepping Stones

- Sharpen a conditional regularity criterion (e.g., scaling-invariant or log-improved Prodi–Serrin / Beale–Kato–Majda-type bounds).
- Prove a barrier showing which energy/harmonic-analysis estimates cannot rule out blowup (extending Tao's averaged-equation obstruction).
- Construct a self-similar or asymptotically self-similar blowup profile candidate (or prove non-existence of a concrete self-similar ansatz).

## Negative Controls

- **2D Navier–Stokes**: globally smooth for all smooth data; any blowup mechanism must genuinely use 3D vortex stretching and fail in 2D.
- **Hyperdissipative Navier–Stokes** with $(-\Delta)^\alpha$ for $\alpha \ge 5/4$: globally smooth; any blowup argument must fail once $\alpha \ge 5/4$.
- **Tao's averaged Navier–Stokes model**: blows up in finite time while obeying the standard energy inequality; any regularity proof that relies only on the energy identity and Littlewood–Paley bounds must fail on this control.

## Verification

- Rigorous PDE estimates with explicit constants and function-space norms.
- Numerical PDE / spectral-method scripts (Python) testing candidate blowup profiles or checking inequality constants across scales.
