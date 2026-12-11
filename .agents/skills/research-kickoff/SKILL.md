---
name: research-kickoff
description: Interview the human about operating limits, research scope, and verification before launching a new campaign.
---

# Interview the human before launching workers

Lead a conversation in two parts. Ask a few consequential questions at a time and use the answers to decide what to ask next. Reflect back what you understood, probe ambiguity, and offer suggested defaults when useful. Carry forward answers the human has already given—if the human points to a problem brief (e.g., under `problems/`), read it first and carry forward its scope, controls, and milestones rather than re-asking what it already answers. Prefer the runtime’s structured / multiple-choice user-input tool (whatever it is named in the current harness) whenever available, falling back to plain chat only if the runtime has no such tool, and wait for a reply before making decisions that depend on it.

## 1. Agree on how the campaign will run

- Confirm the maximum number of parallel subagents. It covers all workers across the campaign, including referees and literature scouts, and excludes the coordinator. Explain that workers will queue if the limit is reached.
- Ask whether to inherit the runtime defaults, use a specified worker model and reasoning effort, or let you choose by assignment within agreed bounds. Ask about role-specific settings if they matter. Check what the runtime can actually set and distinguish hard requirements from preferences. Agree on a fallback before launching if a requirement cannot be met.
- Ask about wave, launch, time, or cost limits when relevant. Clarify allowed tools, external search and source access, and any restrictions on sharing research materials with workers. Confirm the check-in cadence (default: keep iterating continuously across waves—do not pause after Wave 1 or baseline reproduction—stopping only for a verified advance, review saturation, a major pivot, exhausted directions, or an agreed budget limit; optionally pause after every wave).

## 2. Understand the research and how to judge it

- Ask what decision or question the research should resolve and what the final deliverable should be. Pin down the strongest desired outcome, useful partial progress, and what lies outside scope.
- Ask what is already known and which sources, data, code, or prior attempts to start from. Identify assumptions, constraints, and which apparent dead ends the human would revisit if the evidence changed.
- Ask how a good result would be verified. Establish the baseline and relevant acceptance criteria, the evidence or proof needed, and concrete positive checks and ways the result could fail. Where no evaluation exists, propose one and ask the human to confirm or refine it. Clarify what warrants independent review or expert judgment.
- Ask where to start if the scope is broad. Agree on an initial checkpoint (internal—do not stop there), what would justify a pivot, and when an unresolved or negative result should end the campaign.

## Save the campaign files

- Write `CAMPAIGN_CONFIG.md` at the workspace root with the agreed operating settings. Lead with the parallel worker cap, then record the model and reasoning-effort policy, resource limits, tool and access rules, check-in cadence, and any agreed runtime fallbacks.
- Write `CAMPAIGN.md` alongside it with the objective, scope, starting materials, evidence and acceptance criteria, first milestone, and research stopping conditions. Keep it as the static problem definition, updating it only when the human changes the scope or goals.

Summarize both files back to the human and propose a first wave of distinct assignments, with what each could establish or rule out. Confirm remaining assumptions and wait for the human’s go-ahead before launching.
