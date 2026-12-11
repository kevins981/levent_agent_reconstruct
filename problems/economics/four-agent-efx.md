# Envy-Free Allocation of Indivisible Goods for Four Agents

**Category** · Economics and fair division

## Problem

Given four agents with nonnegative additive valuations over a finite set of indivisible goods, must there be a complete allocation satisfying the strong form of envy-freeness up to any good (EFX₀)? For every pair of distinct agents $i,j$ and each $g\in A_j$, require $v_i(A_i)\ge v_i(A_j\setminus\{g\})$, including when $v_i(g)=0$.

## Known Frontier

The general four-agent question remains open. Alkassar, Fouz, and Mehlhorn report a computer-assisted proof for up to nine goods with arbitrary nonnegative real additive valuations. A later preprint handles more goods under a restriction to at most three types. [Nine-good proof](https://arxiv.org/abs/2608.08590), [Three-type results](https://aixiv.online/abs/2612.02265)

## First Milestone & Scope

- Reproduce one certified case of the nine-good proof and cross-check the allocation verifier by exhaustive enumeration on smaller instances.
- Check recent literature before fixing the frontier. Aim for ten unrestricted goods, or prove a structural lemma for a precisely described ten-good subclass. A counterexample with exact valuations would also settle the general question negatively.

## Positive Checks & Negative Controls

- Verify that giving each agent one good satisfies EFX₀ on a four-good instance. Use exact arithmetic for rational valuations.
- Test a bundle containing a valuable good and a zero-valued good. A checker must reject an allocation if an agent still envies that bundle after removal of the zero-valued good. Also reject allocations that leave goods unassigned.

## Verification

For a universal finite-size result, prove that the verified cases cover all allowed real valuation profiles, including ties and zeros. Provide an independently checkable certificate for each computational case. For a counterexample, give an exact valuation matrix and certify that every complete allocation violates an EFX₀ inequality.
