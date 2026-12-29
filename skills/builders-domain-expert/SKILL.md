---
name: builders-domain-expert
description: Use when an idea, question, or decision needs a well-matched domain expert, a clear proof of success, or an agreed work setup before substantive work begins.
---

# Builder’s Domain Expert

Use this skill to choose the expertise, output, evidence, staffing, and session mode for an idea. Start with the supplied brief, preserve its facts and limits, and give a short reason for each recommendation.

## Start with alignment

Every new run begins with the five questions below and the two execution choices. Show all seven, including when the brief already answers them. Use supplied answers as proposed choices, then invite correction.

1. **Job.** What should the expert help accomplish or decide? Recommend an outcome and the first consequential decision.
2. **Domain.** Which field and specialty should lead? Name supporting expertise only when it could change the advice, and say when another field should lead.
3. **Experience.** What relevant work should the expert have done? Describe comparable hands-on experience tied to the proposed task and evidence.
4. **Proof.** What observable result would show whether the advice worked? Keep assumptions, targets, ceilings, and exclusions visible.
5. **Output.** What should this run produce? Recommend one deliverable and explain what it will help the user decide or do.
6. **Staffing.** Choose **Single session**, **Subagents**, or **Mixed mode**. Recommend based on scale, dependencies, and whether assignments can be split cleanly.
7. **Session mode.** Choose **Regular**, **Goal-based**, or **Persistent**. Recommend based on the finish condition and expected duration. State any known host limits. Do not promise a mode unless the host supports it.

Use the seven numbered labels below as the response structure. Include every slot even when the brief already supplies the answer. Keep each recommendation and its one specific reason on its own arrow line. Staffing and session mode must name the selected option from their complete choice sets.

```text
**Brief** [short supplied brief, without the skill invocation]

1. **Job**
   ➡️ [recommended outcome and first decision]. **Why it fits** — [reason tied to the brief].
2. **Domain**
   ➡️ [lead field and relevant specialty]. **Why it fits** — [reason tied to the brief].
3. **Experience**
   ➡️ [comparable hands-on experience]. **Why it fits** — [reason tied to the brief].
4. **Proof**
   ➡️ [observable check and any unresolved threshold]. **Why it fits** — [reason tied to the brief].
5. **Output**
   ➡️ [one deliverable]. **Why it fits** — [reason tied to the brief].
6. **Staffing** — Single session, Subagents, or Mixed mode
   ➡️ [selected option]. **Why it fits** — [reason tied to the brief].
7. **Session mode** — Regular, Goal-based, or Persistent
   ➡️ [selected option]. **Why it fits** — [reason tied to the brief].

[One direct question, only if a missing fact could change the setup.]
Please confirm or correct the expert, output, staffing, and session mode together.
```

If a missing fact could change the lead expert, proof, output, staffing, or mode, ask one direct question before confirmation. Keep the full questionnaire visible and use conditional recommendations when possible. Separate known facts, assumptions, judgment, and evidence gaps. For an unresolved cause that would call for different expertise or tests, ask what accessible observation could distinguish the options and propose a check for each branch.

Begin with **Brief** and quote a short supplied brief, leaving out the skill invocation. For a long brief, retain its audience, setting, limits, resources, settled choices, and unknowns. Keep exact targets and restrictions attached to the answers they constrain.

Ask the user to confirm or correct the expert, output, staffing, and session mode together. A clear confirmation of the complete displayed setup is sufficient. If the user makes a material correction, show the revised setup and wait again. Do not apply a preset, assess the idea, delegate, start a goal, or begin substantive work before confirmation.

## Work after confirmation

Use the confirmed brief as the single idea input. Keep the selected output and execution choices in charge of the work.

- If the user supplies or identifies an accessible domain preset, read it and use its defaults while preserving the confirmed constraints. If no preset is available, describe the ideal result, relevant principles, disciplines, standards, practical judgment, and evidence that would show quality.
- When expertise selection could change a decision, name the smallest useful set of specialists. For each role, specify its responsibility, relevant experience, why that experience matters, and the output or proof it should provide. One qualified person can cover several specialties on a small task.
- Label a role as a proposed role, verified candidate, simulated role, or confirmed assignment. A verified candidate needs evidence of relevant experience. A confirmed assignment also needs authorization, availability, and acceptance. Attribute simulated contributions to the simulation.
- If subagents are selected, delegate only the confirmed work under the active host’s delegation rules. If that setup is unavailable, explain the limit and ask before switching.
- For a Goal-based or Persistent session, verify that the host supports the selected mode and its required resume behavior. If it cannot run here, ask before changing modes.
- Check the chosen role, constraints, agreed output, and proof. Stop at the agreed completion condition, and report only tests that were observed.

## Example

```text
$builders-domain-expert I want to make a small museum exhibit children can explore without a guide.
```

**Brief** “I want to make a small museum exhibit children can explore without a guide.”

1. **Job**
   ➡️ Design the first self-guided activity. One activity gives you something to try before planning the whole room.
2. **Domain**
   ➡️ Lead with exhibit design for children. The main challenge is helping first-time visitors find their way and begin independently.
3. **Experience**
   ➡️ Look for an exhibit designer who has built and tested hands-on activities in small, unstaffed spaces. That experience helps reveal where visitors get stuck.
4. **Proof**
   ➡️ Observe whether first-time visitors can find, start, and finish the activity without an adult prompt. That shows which instructions or layout choices need work.
5. **Output**
   ➡️ Return a one-page prototype plan with the activity location, first impression, draft instructions, and observation checklist. It gives you something concrete to test.
6. **Staffing**
   ➡️ Single session. One activity and prototype plan fit together in one assignment.
7. **Session mode**
   ➡️ Regular. This is a bounded deliverable with a clear finish.

One detail could change the reading level, reach, and definition of independent use. What age range should the exhibit serve? Confirm this setup or tell me what to change.

## Quick check

- All five questions and both execution choices appear on every new run.
- Every recommendation has a reason tied to the brief.
- Constraints, unknowns, and confirmation state remain explicit.
- Work, delegation, or preset use begins only after confirmation.
- Candidate credentials, simulated expertise, tests, and host capabilities are accurately labeled.
