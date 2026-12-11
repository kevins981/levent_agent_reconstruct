# 3D Navier–Stokes Blowup

**Status (December 2026)** · Verification benchmark for existing results and claims.

The official Clay formulation has two unforced global existence alternatives, on $\mathbb{R}^3$ and $\mathbb{T}^3$, and two breakdown alternatives allowing smooth forcing. On $\mathbb{R}^3$, the official statement specifies smooth, rapidly decaying data and a bounded-energy solution class. [Clay problem and official formulation](https://www.claymath.org/millennium/navier-stokes-equation/)

- **With smooth forcing.** OpenAI announced finite-time blowup in September 2026 and released a manuscript and Lean materials. Clay described the problem as apparently settled while its evaluation process continued. Lei and Ren subsequently posted a separate, simplified proof of the forced result. [OpenAI release](https://openai.com/index/navier-stokes-solution/), [Clay announcement](https://www.claymath.org/news/navier-stokes-announcement/), [Lei and Ren preprint](https://arxiv.org/abs/2611.41379)
- **Without forcing.** Alpöge and Buckmaster announced a computer-assisted blowup result in November 2026. Their public repository describes what the formalization proves and identifies the numerical certificate and interval verification as separate from the posted Lean development. [Authors’ manuscript and formalization](https://github.com/tristanbuckmaster/navier-stokes)

## Benchmark

Select one manuscript and pin its version. Match its theorem to the official domain, initial data, forcing, viscosity, and energy conditions. Independently audit one key estimate or certificate obligation. If reproducing a formal check, trace the theorem’s hypotheses and identify which ones require a separate certificate. Record exactly what was reproduced and which inputs remain unverified.

Use smooth two-dimensional flow as a control for an argument relying on vortex stretching. Use Tao’s averaged equation as a control only for estimates that also hold for that equation. [Tao’s averaged-model blowup](https://arxiv.org/abs/1402.0290)
