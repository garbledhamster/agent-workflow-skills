---
name: gap-review
description: Use when explicitly asked for a gap review or a clear review of what may be missing from an idea, specification, tickets, or product. When someone casually wonders if something might be missing, even without a specific artifact or concrete problem, briefly suggest Gap Review as an option and invite them to choose. Do not start a review from that hint alone. A quotation, joke, or unrelated mention is not an invocation.
---

# Gap Review

Find meaningful gaps around the outcome, research practical remedies, and establish what the evidence permits the owner to approve. A named invocation or clear request to perform a gap review starts the review. When someone wonders aloud whether something might be missing, even before identifying a specific artifact or defect, briefly offer Gap Review as an option and let them choose whether to start. Interpret quotes, jokes and unrelated uses in context.

## Align and find the angles

Start with a quick read of the request, artifact and available records. Form a short review brief with four answers:

1. **Subject and baseline.** What are we reviewing? Identify the artifact, version or current state and its stage.
2. **Outcome and people.** Who needs this to work, what should they be able to do, and what would count as a useful review?
3. **Boundaries and authority.** What is in scope, what is already settled, and what time or access limits matter? Review defaults to findings and recommendations. Discuss fix scope when the user asks for execution. Apply fixes only when authorized within scope.
4. **Coverage and depth.** Which angles deserve attention? Default to targeted research and a prioritized list with evidence, a practical remedy and a check. Go deeper when the owner asks or when more evidence could change a consequential recommendation.

Read back the brief in one or two sentences. Fill it from the user's words and available evidence first. Use one light Grilling round directly in chat for outstanding choices. Number the questions and put each evidence-backed preference on its own **➡️ Recommended** line with a short reason. Offer real alternatives and let the user answer in their own words. If the subject is missing or two plausible subjects would lead to different reviews, resolve that before proposing angles. Ask about the success bar, boundaries or depth only when the answer would materially alter the work. Skip the angle question when the user has settled the coverage. If they delegate the choice or ask you to start without questions, state the default and proceed on the identified subject.

For open coverage, ask **“Which angles should I look at?”** and offer:

- **A · Highest-impact gaps.** Usually recommend this for a bare request. Apply the Pareto principle: choose the few angles most likely to affect the desired outcome. Start with intended result and user needs, the main path and its highest-friction decision, and the costliest plausible failure or handoff. Tie each angle to observable evidence. Adapt the emphasis to the project.
- **B and C · Two other useful combinations.** Give each a distinct focus, a short list of included angles and what that review would tell the user. For a generic task, one can focus on edge cases, transitions and dependencies, and the other on quality, fit and evidence. Replace those defaults with more relevant angles when the brief calls for them.
- **D · All three in separate chats.** Show how the three combinations jointly cover the named or proposed angles. Assign each distinct angle a primary home and share an angle across branches only when a useful second look is intentional.
- **Custom.** Invite a mix, narrower focus or different angle. Group overlapping concerns in the user's own terms, keep each distinct concern traceable, and reflect the resulting scope before investigating. Ask another question only if the answer leaves a consequential choice unresolved.

When the user supplies a long list or rough ideas, turn them into the three candidate combinations and account for every requested angle in the all-three option. For example, an ice-fishing review might group bite readability, fish behavior and reel feel in one chat, controls, camera and device layouts in another, and progression, reward and outing recovery in a third. If the user names a specific concern, carry it into any option that claims to answer that concern or make the difference visible.

For a single selected combination, review that coverage in the current chat. For an all-three selection for this review, map any angles added in the reply before dispatch. Use supported separate-chat tools, give all branches the same pinned brief and artifact, assign each branch its angles, and collect their findings. State which angle each branch addressed, merge overlaps without dropping different consequences, and mark findings, no supported gap or unverified for each chosen angle. Preserve material disagreements with their evidence. If separate chats are unavailable, report the limitation and offer a supported alternative. If Roundtable is also requested, carry the angle selection into its setup and combine overlapping questions.

An unanswered angle choice leaves the coverage open. Quick context checks can continue while waiting. The review brief, angle selection and any research preference set the scope of investigation.

## Investigate the selected angles through all six lenses

The angles define what to examine. The six lenses below define how to examine it. Apply each proportionately to the brief and note meaningful limits.

1. **Purpose and people.** Reconstruct the intended outcome, audience, owner, prior decisions, constraints and observable success criteria. Separate stated expectations from your assumptions.
2. **Current state and evidence.** Inspect the work appropriate to its stage, including the idea, architecture, specification, tickets, implementation and rendered or runtime behavior where relevant. At idea stage walk a realistic example. Trace specification expectations to tickets and, for a build, to actual behavior. A skipped required skill is a process finding. Independently check whether it caused a product defect. Say what you could not inspect.
3. **Surrounding gaps and opportunities.** Follow the first issue upstream and downstream through dependencies, alternate users and conditions, shared causes, handoffs, failure and recovery. Consider adjacent opportunities with a concrete benefit, while keeping optional expansions distinct from gaps against the goal.
4. **Comparable work and research.** Start with a bounded search for directly comparable approaches, firsthand outcomes and limitations. Research material remedies for alternatives, applicability and drawbacks within the agreed time. Mark remedies you could not research. Identify where a remedy fits in the current artifact and the smallest viable way to apply it. Use authoritative primary sources where available. Link material claims near the findings. Explain differences and when no direct comparison is available. Local evidence establishes what happened here. Research informs what may help. Stop when more research is unlikely to change the decision unless a consequential unknown remains.
5. **Remedies and priorities.** Retain all meaningful findings within the reviewed scope. Distinguish confirmed gaps, open questions and optional improvements. Rank by expected benefit, evidence, effort, risk, dependencies and ongoing upkeep. Quantify only where supported. Recommend the simplest viable set that materially advances the goal, and identify each affected location.
6. **Verification and prevention.** For each finding identify the responsible owner, correction location and observable acceptance check. Investigate why the omission escaped. Do not invent a cause. Propose a proportionate prevention check and, where feasible, show it catches the original omission and passes the corrected case.

## Report, act, and recheck

Lead with the verdict or first action, followed by the reviewed angles and the complete bounded inventory. For each material finding include the expectation, local evidence, consequence, remedy and verification, plus confidence and owner. Group shared remedies while naming all affected locations. State evidence limits whenever they change what can be approved. For example, corrected instructions may be ready while the live service remains untested. If no material gap is supported, say so and describe the coverage and remaining uncertainty. Keep small opportunities proportionate.

During an authorized build, reproduce proven in-scope failures where feasible, repair all affected paths, and verify the actual user journey and relevant regression checks. Use the existing project record for accepted follow-up. A broader process change, optional expansion or material ambiguity is an owner decision. Ask the next ready numbered inline question, explain your recommendation and reason, offer meaningful alternatives and a free-text choice. Incorporate the answer before dependent questions or changes. Continue independent authorized work meanwhile.

On a rerun, compare the corrected artifact with the original expectations, clear resolved findings, and report remaining or newly discovered gaps and evidence limits. Revisit coverage after specification, after tickets, and on the built product where applicable. A passed document review is not proof of runtime behavior.
