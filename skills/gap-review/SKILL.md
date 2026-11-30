---
name: gap-review
description: Use when explicitly asked for a gap review or a clear review of what may be missing from an idea, specification, tickets, or product. When someone casually wonders if something might be missing, even without a specific artifact or concrete problem, briefly suggest Gap Review as an option and invite them to choose. Do not start a review from that hint alone. A quotation, joke, or unrelated mention is not an invocation.
---

# Gap Review

Find meaningful gaps around the outcome, research practical remedies, and establish what the evidence permits the owner to approve. A named invocation or clear request to perform a gap review starts the review. When someone wonders aloud whether something might be missing, even before identifying a specific artifact or defect, briefly offer Gap Review as an option and let them choose whether to start. Interpret quotes, jokes and unrelated uses in context.

Establish the goal, people, stage, constraints and current authority from the request and available records. Review alone authorizes investigation and recommendations. A separately authorized build permits fixes within its scope. Do not invent approval or turn a review into implementation. Ask only when a consequential decision or missing information prevents progress. Continue independent work.

## Investigate all six lenses

1. **Purpose and people.** Reconstruct the intended outcome, audience, owner, prior decisions, constraints and observable success criteria. Separate stated expectations from your assumptions.
2. **Current state and evidence.** Inspect the work appropriate to its stage, including the idea, architecture, specification, tickets, implementation and rendered or runtime behavior where relevant. At idea stage walk a realistic example. Trace specification expectations to tickets and, for a build, to actual behavior. A skipped required skill is a process finding. Independently check whether it caused a product defect. Say what you could not inspect.
3. **Surrounding gaps and opportunities.** Follow the first issue upstream and downstream through dependencies, alternate users and conditions, shared causes, handoffs, failure and recovery. Consider adjacent opportunities with a concrete benefit, while keeping optional expansions distinct from gaps against the goal.
4. **Comparable work and research.** Conduct bounded, medium-depth online research into directly comparable approaches, firsthand outcomes and limitations. Research every proposed remedy or opportunity for alternatives, applicability and drawbacks. Use authoritative primary sources where available. Link material claims near the findings. Explain differences and when no direct comparison is available. Local evidence establishes what happened here. Research informs what may help. Stop when more research is unlikely to change the decision unless a consequential unknown remains. If research is unavailable, state the limitation and do not present an unverified proposal as researched.
5. **Remedies and priorities.** Retain all meaningful findings within the reviewed scope. Distinguish confirmed gaps, open questions and optional improvements. Rank by expected benefit, evidence, effort, risk, dependencies and ongoing upkeep. Quantify only where supported. Recommend the simplest viable set that materially advances the goal, and identify each affected location.
6. **Verification and prevention.** For each finding identify the responsible owner, correction location and observable acceptance check. Investigate why the omission escaped. Do not invent a cause. Propose a proportionate prevention check and, where feasible, show it catches the original omission and passes the corrected case.

## Report, act, and recheck

Lead with the verdict or first action, then give the complete bounded inventory. For each material finding include the expectation, local evidence, consequence, remedy and verification, plus confidence and owner. Group shared remedies while naming all affected locations. State evidence limits whenever they change what can be approved. For example, corrected instructions may be ready while the live service remains untested. If no material gap is supported, say so and describe the coverage and remaining uncertainty. Keep small opportunities proportionate.

During an authorized build, reproduce proven in-scope failures where feasible, repair all affected paths, and verify the actual user journey and relevant regression checks. Use the existing project record for accepted follow-up. A broader process change, optional expansion or material ambiguity is an owner decision. Ask the next ready numbered inline question, explain your recommendation and reason, offer meaningful alternatives and a free-text choice. Incorporate the answer before dependent questions or changes. Continue independent authorized work meanwhile.

On a rerun, compare the corrected artifact with the original expectations, clear resolved findings, and report remaining or newly discovered gaps and evidence limits. Revisit coverage after specification, after tickets, and on the built product where applicable. A passed document review is not proof of runtime behavior.
