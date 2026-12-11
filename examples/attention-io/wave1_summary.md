# Wave 1 results for exact attention

The reviewed read lower bound exceeds compulsory traffic for the fixed scalar DAG with recomputation. Both tested schedules establish explicit upper bounds on the same rectangular instances.

The table uses `n=256, s=512, d=p=16`. Compulsory traffic is 20,480 reads and 4,096 writes. The score phase bound uses `L=1023−M`, which limits first score computations to 1,023 per phase. The weighted column charges 2 per read and 5 per write.

| SRAM capacity | Bound or schedule | Reads | Writes | Unit cost | Weighted cost |
|---:|---|---:|---:|---:|---:|
| 128 | Lower bound | 122,753 | 4,096 | 126,849 | 265,986 |
| 128 | Fused | 1,413,120 | 4,096 | 1,417,216 | 2,846,720 |
| 128 | Materialized exponentials | 790,528 | 135,168 | 925,696 | 2,256,896 |
| 256 | Lower bound | 106,369 | 4,096 | 110,465 | 233,218 |
| 256 | Fused | 610,304 | 4,096 | 614,400 | 1,241,088 |
| 256 | Materialized exponentials | 446,464 | 135,168 | 581,632 | 1,568,768 |

The unit-cost gaps between the lower bound and the cheapest schedule are 798,847 and 471,167 transfers. The upper/lower ratios are 7.30 and 5.27. The lower bound exceeds compulsory traffic by 102,273 and 85,889 respectively. Tile rounding contributes fewer than 16,384 transfers in either schedule. The materialized schedule is cheaper when the write/read cost ratio is below 4.75 at `M=128` or 1.25 at `M=256`. The costs tie at equality for the compared tile choices.

On `n=64,s=128,d=p=16` the same bound gives unit-cost lower bounds of 10,233 and 9,209 for the two capacities and unit-cost upper bounds of 61,440 and 38,912 using the cheaper schedule.

## Verification and open questions

- The proof charges a carried or reloaded private dot-product intermediate to its score pair. Other scores require both input rows in the phase. Two referees checked version 1, including recomputation, in-place overwrite, and a cross-phase control. The model tracks values by DAG vertex identity and starts with uninitialized HBM scratch. [Phase proof](wave1_phase_claim_v1.md) · [Referee verdict](referee_verdict.md)
- Two schedule referees checked the symbolic dependency, capacity, and traffic arguments. The scalar simulator checks labelled dependencies, overwrite, HBM initialization, and occupancy for both schedules. It does not evaluate numerical values. The coordinator also ran 243 fused traces at the capacity threshold for varying rectangular dimensions, one-term reductions, and tile sizes. [Trace checker](schedule_check.py)
- Saha and Ye's score-tree argument supplies a literature baseline. The scout's separate extraction of a partition constant was left unreviewed. FlashAttention's online accumulation uses a different DAG. [Saha and Ye](https://proceedings.mlr.press/v235/saha24a.html) · [FlashAttention](https://papers.neurips.cc/paper_files/paper/2022/file/67d57c32e20fd0a7a302cb81d36e40d5-Paper-Conference.pdf)
- Referee blindness and web restrictions relied on instructions in the shared workspace. The optimal traffic and the best achievable constant remain open.

A second wave could strengthen the phase bound by counting the residency required for score and value-reduction work jointly. Exact optima on small DAGs at both cost ratios could reveal which constraints the present argument omits.
