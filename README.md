# Research Campaign Agent System

A portable reconstruction of the coordinator-and-subagent research harness behind the August 2026 paper *"More than two thirds of the zeta zeros are simple and on the critical line"* ([arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)). Works out of the box with `AGENTS.md` / `.agents` runtimes (e.g., Codex, Antigravity) and Claude Code (`CLAUDE.md` / `.claude`).

## How to Start

1. Open this repository in the coding agent you like (Codex, Claude Code, Antigravity, etc.).
2. Pick the model for the **coordinator**—ideally the strongest reasoning model you have, since it owns direction, synthesis, dead-end reframing, and verification quality.
3. Type `go` (or paste your research question) to start.

The coordinator will run the kickoff interview (`.agents/skills/research-kickoff/SKILL.md`), save your agreed settings and problem spec to `CAMPAIGN_CONFIG.md` and `CAMPAIGN.md`, and begin launching waves of subagents.

## Design & Structure

![Research Campaign Agent Architecture](assets/architecture.png)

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
└── .claude/                                 # Symlinks into .agents/ for Claude Code
    ├── agents/{researcher,referee,literature-scout}.md
    └── skills/research-kickoff
```

During a campaign, runtime artifacts are written to `CAMPAIGN.md`, `CAMPAIGN_CONFIG.md`, `coordinator/` (optional coordinator scratchpad), and `runs/<worker-id>/` (gitignored).

### Design Decisions & Sources

| Design decision | Implementation | Source |
|---|---|---|
| **Coordinator owns direction, synthesis, and verification—not sustained math** | `AGENTS.md` keeps the coordinator focused on briefs, reframing dead ends, quick sanity checks, and delegating sustained derivations. | Campaign Report [1] (54-hour coordinator conversation; synthesis & brief writing) |
| **Thin static role prompts + rich per-run `BRIEF.md`** | `.agents/{researcher,referee,literature-scout}.md` stay minimal; each `runs/<id>/BRIEF.md` specifies the goal, materials, tools, hypothesis/forecast, and positive + negative adversarial controls. | Campaign Report [1] (Sec. 1.1 brief structure, p. 18) |
| **Worker independence & room to invert dead ends** | Forecasts are labeled as hypotheses workers may overturn; researchers are encouraged to follow unexpected side results tied to evidence (as E2 did when inverting a dead end into the 1/2 theorem). | Campaign Report [1] (Sec. 11: coordinator wrong on both breakthroughs); Paper [3] (Appendix B.6, point 3) |
| **Dedicated run directory & handoff artifacts** | Each worker writes only in `runs/<id>/` with `REPORT.md`, `VERDICT.md`, or `PROOF.md`, optional `notes.md` scratchpad, and reproducible scripts/logs. | E2 Transcript [2] (per-agent `rh-<name>/` workspace layout) |
| **Selective dead-end passing** | Coordinator passes quantified obstructions selectively rather than dumping full negative histories, avoiding both duplicate work and anchoring bias. | Campaign Report [1] (Figure 1 critical path; selective negative-report reuse across 60 runs) |
| **Multiple blind hostile referees attacking specific weak points** | Promising claims go to 2+ independent referees with a default "assume it is wrong" prior, pinned to an exact claim version and assigned weak points (including adversarially running code/simulators), forbidden from reading sibling `VERDICT.md` files. | Campaign Report [1] (hostile referee loop); Paper [3] (Appendix B & B.6, point 2) |
| **Network isolation: web access only for literature scouts** | `researcher.md` and `referee.md` are offline (`disallowedTools: WebFetch, WebSearch` in Claude Code; instruction-enforced elsewhere); only `literature-scout.md` searches primary sources. | E2 Transcript [2] (offline regular subagents); Paper [3] (Appendix B: dedicated literature agent with network access) |
| **Upfront rules of the game & honest reporting** | Kickoff interview locks in operating limits, scope, and verification criteria before launching workers; same evidence standard applies to hoped-for claims, and "nothing survived" is reported honestly. | Paper [3] (Appendix B.6, point 1) |
| **Stop when internal review saturates** | Coordinator tracks claim versions, attacked weak points, verdicts, and review rounds, handing remaining uncertainty to a human expert once repeated same-model review stops adding signal. | Paper [3] (Appendix B.6, point 4) |

### Sources

1. **Campaign Report**: *How the two-thirds argument was found: two agent runs and their literature* — [PDF](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)
2. **Subagent E2 Transcript**: *How the one-half result was found — transcript of Claude sub-agent E2, typeset and annotated* — [PDF](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf)
3. **Paper (Appendix B)**: Levent Alpöge & Ralph Furman, *More than two thirds of the zeta zeros are simple and on the critical line* (August 2026) — [arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)
