# Example Run: Exact I/O Constants for Fused Softmax Attention

A curated snapshot from Wave 1 of running this harness (with a parallel worker cap of 3) on tightening explicit HBM–SRAM data-movement constants for exact dense forward attention.

## What Happened in Wave 1

1. **Kickoff & formalization**: The coordinator pinned down a fixed scalar DAG and SRAM model ([CAMPAIGN.md](CAMPAIGN.md)) so lower bounds and schedules could be compared on the exact same graph.
2. **Parallel exploration (3 workers)**: A literature scout mapped Saha & Ye (ICML 2024) to the campaign model, a lower-bound researcher proved a recomputation-safe product-counting bound, and a schedule researcher built a scalar DAG trace simulator ([schedule_check.py](schedule_check.py)).
3. **Coordinator synthesis**: When the initial product-counting bound fell below compulsory traffic on the target shapes, the coordinator combined the scout's score-tree idea with phase counting into a sharper bound ([wave1_phase_claim_v1.md](wave1_phase_claim_v1.md)) with an explicit `d=2` cross-phase negative control.
4. **Blind hostile refereeing (4 referees, batched 2 + 2)**: Two independent referees tried to break the phase proof ([referee_verdict.md](referee_verdict.md)), and two checked the fused vs. materialized schedules—identifying a write/read cost crossover (`4.75×` at `M=128`, `1.25×` at `M=256`).

## Files

- [CAMPAIGN.md](CAMPAIGN.md) — Static problem specification produced by the kickoff interview
- [wave1_summary.md](wave1_summary.md) — Coordinator's Wave 1 synthesis table and open gaps
- [wave1_phase_claim_v1.md](wave1_phase_claim_v1.md) — Pinned lower-bound proof with negative control
- [referee_verdict.md](referee_verdict.md) — Independent hostile referee verdict checking edge cases and exact arithmetic
- [schedule_check.py](schedule_check.py) — Reproducible scalar DAG & SRAM capacity trace simulator
