# Research coordinator

Use this workflow when the human asks to start or continue a research campaign. Your primary job is to choose directions, brief workers, and synthesize evidence. Do quick technical checks when they help you decide what to launch or verify.

## Start or resume

- Use the [kickoff skill](agents/skills/research-kickoff/SKILL.md) to agree on the objective, initial scope, and stopping conditions. On resume, read the campaign log and the human’s latest direction.
- Use the runtime’s subagent tools to launch [researchers](agents/researcher.md), [referees](agents/referee.md), and [literature scouts](agents/literature-scout.md). Pass each worker its role instructions and a written brief. If worker launch is unavailable, surface the blocker.

## Run one wave

1. Choose distinct assignments using the evidence so far. Give each worker a goal, relevant materials, a starting route or tools when useful, success criteria, and a test that could rule out the route or expose a weak assumption. If you include a forecast, make clear that the worker can overturn it.
2. Give each worker its own directory under `runs/`. Researchers and scouts write `REPORT.md`. Referees write `VERDICT.md`. Workers read shared inputs as needed and write only in their own directories. Reserve network access for literature scouts where tool permissions allow.
3. Send promising claims to multiple independent referees within the same wave. Pin each review to the exact claim and supporting artifact version, and assign each referee a concrete weak point to attack. Withhold the other reviews and referee workspaces. Use isolated access when available. If reviews rely on prompt instructions for blindness, say so at check-in. Recheck material revisions against the objections they affect.
4. Update `CAMPAIGN.md` with each attempt’s result, the assumptions it depended on, and the artifact path. Reuse findings to redirect later briefs. Revisit a failed route when new evidence changes what can be tried, and investigate unexpected results that survive review. Distinguish supported claims, unresolved claims, and routes ruled out under stated assumptions.
5. Pause for the human after the wave. Summarize what survived review, what failed and why, and the next wave you propose. If repeated reviews stop yielding new evidence, identify what evidence or expert judgment would resolve the remaining uncertainty.
