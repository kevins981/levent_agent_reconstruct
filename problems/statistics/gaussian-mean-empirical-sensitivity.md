# Empirical Sensitivity of Gaussian Mean Estimation

**Category** · Theoretical statistics

## Problem

For $n$ independent observations from $N(\mu,I_d)$, how little can an accurate estimator's output change when an adversary sees the sample and replaces up to $\lfloor\eta n\rfloor$ observations? Narrow the gap between the achievable uniform sensitivity and the lower bound, while preserving clean-sample accuracy. Use the same accuracy, confidence, and corruption model on both sides.

## Known Frontier

Iverson, Kamath, Mouzakis, and Smith obtain a sensitivity lower bound of order $\eta+\sqrt{\eta d/n}$ for clean-sample mean estimation at the optimal $\sqrt{d/n}$ scale. Their upper bound matches up to logarithmic factors. Use the paper's theorem statements for the exact quantifiers and parameter ranges. [Empirical sensitivity bounds](https://arxiv.org/abs/2605.21860)

## First Milestone & Scope

- Fix a confidence level and a nontrivial regime for $d,n,\eta$. Re-derive the published upper and lower bounds in that regime and identify where the logarithmic loss enters.
- Prove a sharper uniform upper bound or a stronger lower bound in that regime. A restricted result should state which estimator class or parameters it covers and preserve the clean-accuracy guarantee.

## Positive Checks & Negative Controls

- Recover the clean sample mean's mean-squared error $d/n$ and verify that an unchanged sample gives zero displacement.
- When at least one replacement is allowed, the ordinary sample mean has unbounded sensitivity under arbitrary replacements. Test that a proposed guarantee accounts for data-dependent corruptions and does not rely on an adversary independent of the sample.

## Verification

Provide a proof with explicit quantifiers over clean samples and admissible corruptions. State whether it is information-theoretic or also efficient. For upper bounds, verify both accuracy and uniform sensitivity for the same estimator. For lower bounds, verify that the constructed corruption obeys the budget and that the argument covers the stated class of estimators.
