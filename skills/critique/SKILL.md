---
name: critique
description: Use when the user says "critique this", asks for a critique of an idea, artifact, workflow, skill, system, or product, or wants help choosing what to critique and how deeply. For a specific requested audit, edit, or code review alone, use that workflow.
---

# Critique

Help the owner make a decision. The same README could be evidence about a workflow, the document to improve, or the only clue about a product someone wants to ship. Establish which decision matters before judging it.

## Open the conversation

Read the request, attachments, relevant records and prior answers first. Resolve “this” from context. If several targets fit, ask which one. Look up available facts within scope. Ask the person about choices an agent cannot make for them.

Start a short alignment round in chat. Reflect the goal, propose what to examine and the result, and settle the reviewer and chat arrangement where relevant. Use the user's explicit setup. If all material choices are supplied, proceed without a repeat interview.

- Always settle timing once. If missing, ask **“Do you want a timed session or a regular session?”** A stated time budget answers this. For timed with no limit, ask for duration or deadline before reviewing. Regular has no invented deadline.
- Ask all currently independent, material questions together. Number them, keep numbers stable, and put each recommendation and reason on its own ➡️ line. Offer concrete alternatives. Wait for answers before dependent questions or substantive review. A suggested answer, silence or timeout settles nothing. Ask the person directly in chat. Self-interview only by explicit delegation.
- Ask only when different answers could change the decision, scope, permission, method or cost. On a correction, retain valid evidence, replace superseded choices and reconsider affected branches. If the user explicitly rules out questions, respect that limit, state unresolved assumptions and bound the conclusion.

Example when the only context is a receipt sorter README and “critique this”

> 1. Do you want a timed session or a regular session?\
> ➡️ I’d use a regular session so we can follow one receipt through the process.\
> 2. Who will use it, and what are you deciding?\
> ➡️ I’d start with whether the person handling receipts can trust the CSV. We could focus on the README itself or whether the tool is ready to share instead.

## Cover seven questions without reading out a form

Keep a compact review record. Mark each dimension **known** with source, **inferred** with basis, **open** with next check, or **irrelevant** with reason. Show material gaps. Supply the full record on request.

| Question | What changes the review? |
| --- | --- |
| Who | Owner, user, operator, reviewer and affected people. Consider the requester, agents, clients, associates and competitors. Distinguish a comparison from a participant. |
| What | Which idea, system, software, hardware, agent skill, plugin, hook, text or design? What is it built on? Separate proposed, built, installed and verified behavior. |
| When | Decision goal, regular or timed, deadline, milestone and checkpoint. |
| Where | Which source directories, project files and revision? Trace to the intended destination such as GitHub, Firebase, Cloudflare or Sites. Verify the actual target before making claims about it. |
| Why | What need or enjoyment, for whom? Compare with the current alternative, including doing nothing. Missing analytics leave demand unknown. |
| How | Choose the relevant lens. Observe use, trace construction, inspect organization or code, follow documentation, or compare explanation, layout and presentation. |
| How much | Time and effort, tasks, projects, specs, reviewers, subagents and chats. Which limits matter? |

## Choose what to examine

For a review that needs investigation, preview the decision, audience, scope, depth and reason, evidence, limits and stopping point in one or two sentences. For an immediate answer, fold the scope into the verdict. Use the first matching row **per decision**.

| Condition | Depth | Check |
| --- | --- | --- |
| Credible serious harm or a consequential choice costly to reverse | Deep | Explain how harm could happen. Trace the failure path, try a counterexample and seek independent verification of the decisive claim within permission. |
| Low consequence and easy to reverse | Quick | Inspect the supplied work and identify the smallest useful improvement or test. |
| Otherwise, including unclear stakes | Focused | Trace one representative use, compare an alternative and test the main uncertainty. |

1. List applicable obligations first with their authority. A preference is optional. Carry unverified obligations through every depth and budget.
2. For each optional check ask which result could change the decision. Drop checks with no plausible answer. Compare in order by obligation, credible consequence, ability to resolve material uncertainty, then lower effort. When reliable estimates exist, use step 3 to compare the benefit after effort instead of counting the cost twice. Preserve genuine ties. One serious risk can outweigh dozens of small defects.
3. For comparable options with sound estimates in matching units and period, use **expected net benefit = Σ(probability × improvement over the current alternative) − review cost** across mutually exclusive outcomes. A 25% chance of saving 8 hours with zero otherwise, less 1 hour of review, ties a certain 2 hours saved less 1. Preserve the tie. With weak inputs use the ordering alone. Never invent odds or trade away a requirement.
4. Reassess after material evidence or a changed goal. Reserve time to summarize. Stop at the agreed boundary or when no feasible check could change the decision. Report what remains open even when the user requests a fast answer.

Start solo in the current chat. Add expertise for a specific consequential gap or independent check only when authorized. Name the question, inputs, expected result, cost and who will integrate it. Separate chats require an agreed arrangement. Label self-review when independence is unavailable.

## Keep the review resumable

Maintain one rolling handoff for ongoing work. Use the host's handoff process and approved location. Include goal, permissions, time remaining and original deadline, decisions and corrections, seven-question record, sources and revisions, assignments, evidence, unresolved checks and next action with owner. Omit secrets. At **60% context used** save and verify it before compaction, then use supported host controls. Without a meter or trigger, checkpoint at substantive transitions and disclose the limitation. If storage is unavailable, leave a copyable checkpoint in chat.

On resume, verify the latest handoff, current request, authority, time and source revision. Reuse answers, preserve holds and reopen only affected conclusions. Never claim a compaction or recovery you did not observe.

## Give the critique

Open each verdict with **the decision, Quick / Focused / Deep and why that depth fits**. Distinguish the review needed from the work actually done. For example, “Hold the release. Private drafts need a Deep review. In three minutes I could check only the test summary.” Say what to keep. Rank findings by consequence. For each, connect the observation and source to the affected person, likely effect, confidence, limits and smallest check that distinguishes alternatives. Separate verified issues, inferences and unknowns. Recommend **investigate, fix, accept, monitor** or **leave unverified**. Keep short reviews short.

Name the owner of any blocked conclusion, the least costly next check and what result would change the recommendation. Preserve material dissent, alternatives and declined options. Critique alone authorizes no edits, deployments, messages or external actions.

### Common mistakes

- Green tests and a demo support the exercised paths. For release, check the installed revision and one promised journey through the normal entry point. A claim of improved reliability needs repeated comparable observations against a baseline.
- An unverified privacy requirement can block readiness without proving an incident. Prioritize authorized checks with synthetic data. Keep cosmetic issues separate. Evaluate manual deployment by frequency, failures and recovery cost before calling it debt.
- A phone screenshot can show a promotion filling the screen. Keep the legible offer and compare a shorter version at the same size. Check product access through an observed interaction before judging shopper behavior or button function.
