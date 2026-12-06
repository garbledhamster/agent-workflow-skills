---
name: build-debt
description: Use when someone asks to find build debt, early choices that could force late rework, or recurring burdens in building, changing, operating or handing off a product or workflow.
---

# Build Debt

Help the user decide which choice to revisit, what to check early, or which burden is worth carrying. Builder debt can begin in a concept, spec or workflow. Look for a concrete path from a choice made now to a major problem late in the build. Also follow material costs already falling on a developer, operator, owner or user.

## Align on this run

Read the request and the nearest relevant artifact. Identify the decision, stage, people and boundary from what is already known. If the subject is unclear, resolve that first. For open scope, ask one short numbered question in chat. Offer two or three perspectives that fit the evidence, say what each would reveal, and give the recommended combination on its own ➡️ line with a reason. Invite a narrower, broader or custom choice. Wait for the answer before investigating an unresolved branch. Add a follow-up only when it changes the review.

Honor a named focus. For a fully settled brief, read back the chosen scope and begin. When the user says to proceed or delegates the choice, state your selection and proceed. Reuse alignment already obtained by a facilitator.

> 1. For the shop handoff, should I trace the owner's weekly updates, recovery after a failed publish, or both?
>
> ➡️ I recommend both. The handoff notes say the contractor still supplies the files used in both jobs. You can also name a different concern.

## Choose perspectives from signals

Use this menu to form the question. Suggest what matters in this case. Preserve the user's terms, combine overlapping perspectives, and add a domain-specific one when it changes the investigation.

| When the request mentions… | A perspective and a question worth asking |
| --- | --- |
| A concept, sequence, spec or impending commitment | **Builder.** Which assumption will several later pieces depend on? What small walkthrough would expose a mismatch now? |
| Expensive changes across components or teams | **Engineering and architecture.** Trace a likely change across boundaries. Where does rework spread? |
| Fragile edits, slow tests, awkward setup, noisy releases | **Developer and delivery.** What does the next contributor repeatedly have to redo or wait for? |
| Runtime, dependency, vendor, format or platform limits | **Technology and data.** Which upgrade, migration or identity assumption could make existing work expensive to preserve? |
| Repeated manual exceptions, failed jobs or recovery | **Operator.** Who notices, diagnoses and restores service? What effort recurs, how often, and why? |
| Handoff, undocumented knowledge, access or approvals | **Ownership.** Can the intended owner do the work with the access, artifacts and instructions they actually have? |
| Workarounds, recurring support requests or excluded people | **Product, accessibility and support.** Whose extra effort makes the product appear to work? |
| Unproven claims, sensitive data, paid services or obligations | Consider **verification, privacy, security, cost or governance** as applicable. Identify the exact decision or protective control whose future burden needs checking. |

## Follow the work

Trace a representative journey through the selected perspectives. For a plan, use the approved intent, a realistic future change and an early discriminating check. For a running system, inspect the relevant version, actual behavior, frequency and recovery evidence. For a handoff, trace what the recipient can do independently. Compare with a feasible alternative, or record that the baseline is unknown. Ask what earlier benefit a shortcut bought and when the tradeoff changes.

Report an observed burden even while its cause or avoidability is unknown. For **potential debt**, name the arrangement, credible future consequence, assumption and earliest check that could confirm or clear it. For **supported debt**, show the evidence tying the arrangement to a material recurring cost or constraint. A missing promise can be a gap. A broken behavior can be a defect. Link either to debt when the ongoing consequence has support. An optional feature, missing telemetry, or a manual task alone gives insufficient evidence. Preserve deliberately accepted tradeoffs, their accountable decision maker and revisit trigger where documented.

Use the smallest authorized check that could change the decision. Report what a source establishes, including whether it is a report, artifact, inference or observation. Qualify small samples and unavailable evidence. Name the affected party separately from the person able to change or accept the burden. Continue available checks when a sensitive, intrusive or inaccessible check is held. Give the exact condition and owner needed to resume it.

## Report and combine

Lead with the decision or next check. For each material finding, state the choice or symptom, who pays, what the evidence shows, what is uncertain, and what to do next. Compare fixing, investigating, accepting or monitoring when the tradeoff matters. Rank by consequences, timing, reversibility and strength of evidence. Quantify only from a defensible sample. Finish with compact coverage of each chosen angle as **finding**, **no issue supported in the checked conditions**, or **unverified**. A rerun should change the disposition if new evidence clears the concern.

When Roundtable or Gap Review is requested, use its actual skill if available. Agree one brief. Gap Review traces missing expectations. Build Debt traces downstream burden. Roundtable tests competing explanations and asks what would change the decision. Share evidence and issue one finding per underlying problem, retaining distinct consequences, dissent and source limits. Contribute through the facilitator in a panel. Use standalone Build Debt for a standalone request. A review authorizes assessment; fixes, tickets and live changes follow the user's existing scope.

The method draws on [SEI’s technical debt items](https://www.sei.cmu.edu/library/managing-technical-debt-identify-technical-debt-items/), [Google SRE’s analysis of toil](https://sre.google/workbook/eliminating-toil/), [Klein’s premortem](https://hbr.org/2007/09/performing-a-project-premortem) and [Fowler’s discussion of deliberate debt](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html).
