# Reconstructing Anthropic's Math Research Multi-agent System

An open-source reconstruction of the multi-agent harness behind *"More than two thirds of the zeta zeros are simple and on the critical line"* ([Alpöge & Furman, arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)), whose result was later used to proof the Riemann Hypothesis.

Collected from various public sources.

## Using It
1. Open your coding agent
2. Pick a strong model (as the coordinator)
3. Type `go` to setup the research objective

## Design

![Research Campaign Agent System](assets/architecture.png)

### Public Sources
| Design decision | Implementation | Source |
|---|---|---|
| **Coordinator owns synthesis & direction, not sustained math** | `AGENTS.md` keeps the coordinator focused on reframing dead ends, writing briefs, quick sanity checks, and delegating sustained derivations. | [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (54-hour coordinator conversation across 60 subagents) |
| **Thin role prompts + rich per-run `BRIEF.md`** | `.agents/{researcher,referee,literature-scout}.md` stay minimal; each `runs/<id>/BRIEF.md` specifies the goal, materials, tools, hypothesis/forecast, and positive + negative adversarial controls. | [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1.1 brief structure, p. 18) |
| **Worker independence & room to invert failures** | Forecasts are explicitly labeled as hypotheses workers may overturn; researchers are encouraged to invert dead ends into side results tied to evidence (as subagent E2 did for the 1/2 theorem). | [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 11: coordinator wrong on both breakthroughs); [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, point 3) |
| **Dedicated run directory & handoff artifacts** | Each worker writes only in `runs/<id>/` with `REPORT.md`, `VERDICT.md`, or `PROOF.md`, optional `notes.md` scratchpad, and reproducible scripts/logs. | [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (per-agent `rh-<name>/` workspace layout) |
| **Selective dead-end passing** | Coordinator passes quantified obstructions selectively rather than dumping full negative histories, avoiding both duplicate work and anchoring bias. | [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Fig. 1 critical path; selective negative-report reuse) |
| **Multiple blind hostile referees attacking weak points** | Promising claims go to 2+ independent referees with a default *"assume it is wrong"* prior, pinned to a claim version and assigned weak points (including adversarially running code/simulators), *"blind to each other and forbidden from reading one another's work."* | [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (hostile referee loop); [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B & B.6, point 2) |
| **Web access only for literature scouts** | `researcher.md` and `referee.md` are offline (`disallowedTools: WebFetch, WebSearch` in Claude Code; instruction-enforced elsewhere); only `literature-scout.md` searches primary sources. | [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (offline regular subagents); [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B: *"A separate agent with network access searched the literature"*) |
| **Upfront rules of the game & honest reporting** | Kickoff interview locks in operating limits, scope, and verification criteria; the same evidence standard applies to hoped-for claims, and *"nothing worked"* is reported honestly. | [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, point 1) |
| **Stop when internal review saturates** | Coordinator tracks claim versions, attacked weak points, verdicts, and review rounds, handing remaining uncertainty to a human expert once repeated same-model checks stop adding signal. | [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, point 4) |


### Repository Layout

```text
.
├── AGENTS.md                                # Coordinator workflow & research stance
├── CLAUDE.md                                # @AGENTS.md pointer for Claude Code
├── .agents/
│   ├── researcher.md                        # Offline research worker (writes REPORT.md / PROOF.md)
│   ├── referee.md                           # Offline, blind hostile reviewer (writes VERDICT.md)
│   ├── literature-scout.md                  # Online literature worker (writes REPORT.md)
│   └── skills/research-kickoff/SKILL.md     # Two-part kickoff interview skill
├── .claude/                                 # Symlinks into .agents/ for Claude Code
│   ├── agents/{researcher,referee,literature-scout}.md
│   └── skills/research-kickoff
└── examples/attention-io/                   # Sample Wave 1 run (proof, verdict, simulator)
```


### How to Pilot It

In the original 54-hour campaign, the human wrote only *"a handful of one-line prompts—thin in content and decisive in direction"* ([Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)). The harness works best when you steer the same way:

- **Push past premature dead-end calls.** When the coordinator concludes that prior directions are dead ends, push it to explore anyway (*"do it anyway and explore new frontier"*, *"try more ideas and directions"*).
- **Keep prompts short and decisive.** Give directional nudges (*"what steps would it take to do it?"* → *"do it"*, *"push it to 2/3"*) instead of micromanaging the math or code.
- **Encourage ambition, keep skepticism locked on.** Pushing the model to *"take a big leap of faith in your capabilities"* ([Paper, Appendix B](https://arxiv.org/pdf/2608.13637)) widens search breadth, while hostile referees ensure pep talks never make a bad proof pass.
- **Follow sideways breakthroughs.** Let the coordinator pivot when a worker proves its assigned route is a dead end and inverts the same machinery into an unexpected result—once it survives first-round hostile review.
- **Step in when internal review saturates.** After repeated rounds of blind review stop surfacing new flaws, more instances of the same model share the same blind spots. Bring in a human expert or formal verifier (e.g., Lean 4).


### Example Run

See [examples/attention-io/](examples/attention-io/README.md) for a real Wave 1 run tightening exact HBM–SRAM I/O constants for fused softmax attention—including the kickoff spec, the coordinator's synthesized lower-bound proof with its `d=2` negative control, a hostile referee verdict, and a reproducible Python trace simulator.

### Sources

1. **Campaign Report**: *How the two-thirds argument was found: two agent runs and their literature* — [PDF](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)
2. **Subagent E2 Transcript**: *How the one-half result was found — transcript of Claude sub-agent E2, typeset and annotated* — [PDF](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf)
3. **Paper (Appendix B)**: Levent Alpöge & Ralph Furman, *More than two thirds of the zeta zeros are simple and on the critical line* (August 2026) — [arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)

## License

[MIT](LICENSE)
