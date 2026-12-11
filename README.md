# Reconstructing Anthropic's Math Research Multi-agent System

An open-source reconstruction of the multi-agent harness behind *"More than two thirds of the zeta zeros are simple and on the critical line"* ([Alpöge & Furman, arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)), whose result was later used to prove the Riemann Hypothesis.

Collected from public sources.

## Using It

1. Open your coding agent
2. Pick a strong model (as the coordinator)
3. Type `go` to setup the research objective

## Design

![Research Campaign Agent System](assets/architecture.png)

### Reconstructed from Official Sources

#### Coordinator

- **Does almost no math or network requests itself; runs the campaign by spawning and managing subagents.**

  > "The campaign was a single long conversation between one human and the coordinator, lasting a little over two days (fifty-four hours spread across three calendar days). The coordinator did almost no mathematics with its own hands and made no network request at any point. Its instruments were sub-agents..."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1, p. 4)

- **Does the heavy lifting of deciding what to investigate, synthesizing dead ends, and reframing failed runs into new angles.**

  > "Asked by the human what steps would bring a proof closer, the coordinator answered with a six-rung ladder 'from "doable" to "the thing itself."' ... When the human replied 'Let's do all rungs now', the coordinator launched them in parallel with its expectations stated in advance: 'Rungs 0–2 can return theorems/tools; 3 is a real shot; 4/5 is a moonshot and I'm labeling it that going in.'"
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 5, pp. 8–9)

  > "R4 found the missing polarization concretely: ν_X < 0 on 21–38% of the line, so the 'condition space' is Kreĭn, not Hilbert. Kreĭn–Langer/Pontryagin theory: a self-adjoint operator on a Π_κ space has at most κ non-real eigenvalue pairs... Launching E1, E2, E3, E5 now (E4/E6/E7 are real but softer; say the word and they go too)."
  >
  > — [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (C4, pp. 5–6)

- **Writes each subagent's prompt/brief (goal, files to read, forecast, negative control, handoff format).**

  > "separate instances launched with a written brief (a target, the objects to use, a list of earlier reports to read first, usually the coordinator's own forecast of the outcome, and a demand for a control case on which the Riemann Hypothesis is known to fail — an Epstein zeta function of class number two, the Davenport–Heilbronn function, a Beurling prime system with a planted off-line zero, a fake Weil polynomial)."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1, p. 4)

  > "Read end to end, the briefs are not task tickets but research memos: they carry the target, a template, the coordinator's conjectures and its forecast of the outcome."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 11, p. 13)

- **Controls launching, resuming, and stopping subagents, reading returned summaries to decide what runs next.**

  > "When one returned, the coordinator read its final message (rarely its files), told the human what had come back, and decided what to launch next."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1, p. 4)

  > "Resumptions — E2-pairs after its interruption, and three first-wave runs restarted after hitting an output limit — were messages to existing agents, not launches; CX is the one run relaunched under a new identity, and both of its launches are counted."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 2, p. 6)

- **Can be wrong on the approach and forecast — on both breakthroughs, the subagent overturned the coordinator's steer.**

  > "At the one-half step the coordinator supplied the object (a finite, prime-computable compression of the Weil form read by its signature), the conjecture to prove, and the prize, and pointed the mechanism the wrong way (bound the negative index from above); E2 found that route empty and supplied the mechanism (positive index, double count, Cauchy–Schwarz from primes). At the two-thirds step the coordinator supplied the integer template, the arithmetic from five sixths to two thirds, a correct diagnosis of what had been lost, and a wrong forecast of how to recover it; E2-pairs supplied the inequality, against the brief's steer."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 11, p. 13)

- **Selectively passes prior dead ends as do-not-repeat context rather than dumping everything.**

  > "It told the human as much... and used the ledger thereafter only as a do-not-repeat list handed to sub-agents."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 3, p. 8)

  > "frontier-1 and N6 failed on RH like the rest of the first wave; they sit here only because E2's brief told it to read their reports, as context for the object it would compress — not for any step of the proof."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 2, fn. 2, p. 5)

- **Does focused line-by-line checks itself at key moments and stops when internal review saturates.**

  > "The coordinator's other contributions are of a different kind and are real: the referee architecture (blind, disjoint joints, worked attack plans, a cold read, re-derivation from scratch), the insistence on RH-false controls in nearly every research brief, its own line-by-line checks at the two decisive moments, the firewall it maintained in every exchange with the human between a proportion theorem and RH..."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 11, p. 13)

  > "The model's assessment after ten independent passes was that the argument was 'past the point where more of me looking at it adds information. It needs a human analytic number theorist.'"
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.4, p. 18)

#### Researchers

- **Run in parallel on distant directions; most return negative results.**

  > "Over the two sessions the model dispatched approximately sixty subsidiary agents... two of the sixty agents were responsible for the two key mathematical steps, thirteen contributed supporting ideas, thirty pursued lines that did not advance, thirteen served as adversarial reviewers, and two drafted the paper."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.1, p. 17)

- **Given three standing rules: actual reasoning, negative adversarial controls, and naming the first unjustified step.**

  > "Each agent was given a distinct line of attack and three standing instructions: write an actual chain of reasoning rather than a claim; test any proposed mechanism against control objects for which the analogue of the Riemann hypothesis is known to be false (Davenport–Heilbronn functions, Epstein zeta functions of class number > 1, Beurling systems with a planted pair of off-line zeros); and name the first step that is not fully justified."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.2, p. 17)

- **Have independence to reject the assigned route and invert a failure into a side result.**

  > "Expect the result to arrive sideways. The agent labelled E2 was launched to bound an index from above and found the theorem by observing that the bound it sought was vacuous while its dual was not. The search was not directed at proportions of zeros on the line until after the 1/2 claim had survived its first reviewers."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, p. 19)

- **Work offline (no web/search calls).**

  > "No web or search tool was called at any point; every citation the agent makes is from memory, from the brief or from the files it read, and in several places it says so."
  >
  > — [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (Introduction, p. 1)

#### Hostile Referees

- **Dispatched automatically on any theorem claim with a hostile default prior.**

  > "Anything that claimed a theorem was sent to hostile referee agents, briefed to find the error and forbidden to read one another."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1, p. 4)

  > "So this is an extraordinary claim and my prior is that it's wrong. [...] I am not telling you half the zeros are on the line. I'm telling you an agent produced an argument with that conclusion [...] and that the headline inequality has at least two joints where I'd bet on failure."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.3, p. 18)

- **Multiple blind referees, each assigned a specific failure mode rather than a generic check.**

  > "Three hostile reviewers were dispatched, each blind to the others and each assigned a specific failure mode: (A) localisation—whether zeros outside the height window leak into the compression; (B) the prime side—whether the constant 3/4 for (tr R)²/tr R² secretly imports RH or requires Hardy–Littlewood–strength input; (C) the linear algebra and a 'proves-too-much' test on the Davenport–Heilbronn and Epstein controls."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.3, p. 18)

  > "Route around the claimant. Every claimed result was sent to reviewers blind to each other and to the claiming agent, each assigned a specific failure mode rather than asked to 'check the proof'. When the reviewers cleared their joints, a fresh agent was asked to reprove the key step from the statement alone."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, p. 19)

- **Includes adversarial numerical stress-testing and blind re-derivation from the statement alone.**

  > "Two further blind reviewers reproved the lemma independently (one by a different organisation of the von Neumann step), identified its equality case, and ran 10⁵ random and several hundred gradient-optimised adversarial instances without finding a violation."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.4, p. 18)

  > "A re-derivation agent, forbidden to read E2's proof, re-proved the prime-side asymptotics from scratch with error terms, refuting on the way the same false premise the referees had found."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 7, p. 11)

#### Literature Scout

- **Separate agent with network access; reads primary papers and compares them against the campaign's claim.**

  > "A separate agent with network access searched the literature for the analytic inputs... The agent further reported that [GS25, GS26] state in print that the removal of RH from Montgomery's conclusion is open, that the negative-index observation on compressions of Weil's form is Bombieri's [Bom00], and that no prior use of rank and positive index together with a second-moment evaluation could be located."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.2, p. 17)

  > "Over the two sessions the model... downloaded and read fifty-four papers from the arXiv..."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.1, p. 17)

#### Workspace

- **Each subagent gets its own directory; reasoning, scripts, and handoff deliverables live in files (`REPORT.md`, `notes.md`, `*.py`).**

  > "Work in /root/rh-E2/ (create). python3+mpmath/numpy/scipy. Ignore the git repo in cwd. DISCIPLINE: all substantive reasoning into files (REPORT.md section by section, notes.md, .py) via Write/Edit; every assistant message ≤1500 tokens; checkpoint REPORT.md within first 10 tool calls. READ FIRST: /root/rh-R4/REPORT.md, notes.md, prolate.py, staircase.py, core.py..."
  >
  > — [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (U1 launch brief, p. 8)

  > "Deliverable /root/rh-E2/REPORT.md + code. Final ≤ 300 words, verdict first... (hostile referees follow if any theorem claimed)"
  >
  > — [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (U1 launch brief, p. 9)

- **Subagents see only their brief and specified files (no access to the coordinator conversation or other agents), though they share the filesystem.**

  > "A sub-agent sees nothing but its brief and the files it is told to read; it cannot see the conversation or the other agents."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 1, p. 4)

  > "R4, rh-new-6 and frontier-1 are the three earlier sub-agents the brief names, whose files the agent reads at M1–M6; D2 is another, whose table of zeros it finds at M7."
  >
  > — [E2 Transcript](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf) (Note 1, p. 7)

#### Human

- **Short, directional one-line prompts — not doing the math.**

  > "The human's part in this stretch was thin in content and decisive in direction: a handful of one-line prompts, of which 'Push it to 2/3' set a target the coordinator had itself guessed three minutes earlier."
  >
  > — [Campaign Report](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf) (Sec. 11, p. 13)

  > "The human operator was Jarred Sumner, who is not a mathematician by training."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.1, p. 16)

- **Encourages ambition and pushes past dead-end calls while keeping adversarial verification turned on.**

  > "It opened with the instruction to resume that work, and with the encouragement to 'take a big leap of faith in your capabilities'... Pressed further ('you need to believe in yourself'), the model agreed to work at full strength on the understanding that it would report honestly whatever survived, and launched a broad parallel search."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.1, p. 17)

  > "Set the epistemic contract first. The opening exchange fixed the terms: genuine attempts, adversarial review kept on, honest reporting of whatever survives including 'nothing'. Encouragement was useful in that it licensed breadth; it was not useful as a substitute for verification, and the model said so."
  >
  > — [Paper](https://arxiv.org/pdf/2608.13637) (Appendix B.6, p. 19)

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

### Example Run

See [examples/attention-io/](examples/attention-io/README.md) for a Wave 1 run on exact HBM–SRAM I/O constants for fused softmax attention (`CAMPAIGN.md`, `wave1_summary.md`, `wave1_phase_claim_v1.md`, `referee_verdict.md`, and `schedule_check.py`).

### Sources

1. **Campaign Report**: *How the two-thirds argument was found: two agent runs and their literature* — [PDF](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)
2. **Subagent E2 Transcript**: *How the one-half result was found — transcript of Claude sub-agent E2, typeset and annotated* — [PDF](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf)
3. **Paper (Appendix B)**: Levent Alpöge & Ralph Furman, *More than two thirds of the zeta zeros are simple and on the critical line* (August 2026) — [arXiv:2608.13637](https://arxiv.org/pdf/2608.13637)

## License

[MIT](LICENSE)
