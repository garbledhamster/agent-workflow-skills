# Seven phases and the working record

Use for every assignment and seat. Scale the detail to the job; mark an activity open or inapplicable with its reason instead of inventing evidence. The Strategist coordinates the record and each seat supplies its own findings. The package choice determines documentation depth, not whether a required safety check can be omitted.

1. **Identification:** Record the request or correction, its source, expected result or question, and stable requirement ID. Preserve the original and distinguish a proposal from a decision.
2. **Management:** Assign the owner, checker, dependencies, handoffs, independent work, integration owner and update points. Maintain the checklist and supported notifications. State time and usage limits; mark usage as an estimate unless measured. On a block name the owner, evidence and next check.
3. **Discovery:** Each of Strategy, Architecture, Engineering, Operations and Support investigates its perspective. Record observations, source, expected versus actual, and unknowns. Do not turn conjecture into fact.
4. **Planning:** Work backward from the recipient's complete outcome. Map every outcome to deliverable, owner, prerequisites, work, checks and evidence, integration, documentation, operation, recovery and handoff. Identify independent work, conflicting edits, approval limits and unresolved decisions. Show the three linked lists before a build. Preserve the agreed baseline and separately maintain the current revision. Use milestones, objectives and numbered tasks.
5. **Staging:** Prepare the agreed advisory result, or in an authorized Build take safe, ready tickets within the approved scope. Start independent work as capacity permits; sequence overlapping edits under one integration owner. Check prerequisites as work arrives and continue newly unblocked work in the same run. Hold only work affected by an unresolved authority, risk, cost or dependency. Record the crew's actual work, technical checks and Operations' user-side QA, with performer, revision and evidence.
6. **Execution:** Give the recipient the result, short review path and necessary notes to use it. The named owner performs their own visual QA of the relevant agreed results. Feedback, including “take it back,” returns to Identification. Management updates owners, dependencies and checklist without asking the user to route the issue. Follow evidence links to mark affected checks, screenshots and guide pages stale. Preserve previous results and unaffected evidence; repair, recheck, update links and return the revision for review.
7. **Closing:** Reconcile all five seats against the entire outcome and approved changes, including the normal journey and recovery. Reopen gaps and repeat affected checks. Finish remaining substantive checks and link their evidence. Give the owner one report with result, open proof, owner, next check and restart condition. Keep readiness, release authorization and customer acceptance distinct. Preserve an earlier Closing record when later corrections reopen work.

## Task list and rapid notes

Record Identification, Management, Discovery and Planning in the working record. For a build, Planning produces exactly three short live task lists linked by stable ID. Set prerequisites from required outcomes, authority and safety. Mark tasks ready or waiting based on those prerequisites, and state separately that execution in Review is proposed or held. After a shared check passes, keep independently eligible tasks ready and queue work that shares a worker by capacity.

- **Staging** covers the crew's implementation, integration, technical checks and Operations' user-side QA.
- **Execution** covers delivery to the owner or users, their use or review, and feedback. Assign the named owner their own visual QA task through the agreed results' normal entry points. Bring changed results back for a focused repeat of the affected area.
- **Closing** covers remaining substantive verification, the owner's report and decisions they own. Record what is ready, what waits and what evidence would let it proceed.

Each list keeps the same five columns **Date | Person | Description | Task detail | Notes**. Person uses initials. Give each task one observable result and one accountable owner. Name collaborators and checkers in Task detail or Notes. Description has at most 15 words and carries explicit `Milestone`, `Objective`, or `Task` labels. In Task detail use short numbered text steps and precise clicks when known. When the medium supports it, use a blue header, pastel purple milestones, pastel green objectives and white tasks. Text labels retain the hierarchy without color. Put the stable ID in Description. Use Date and Person for the next date and owner, Task detail for the observable outcome and check, and Notes for dependencies, ready or waiting status and evidence.

Copy this row into each of the three lists. Replace the bracketed fields with the current work. Use one row per observable result and link each dependency by stable task or check ID. See the [filled migration lists](../assets/strategy-reporting/vmware-host-refresh.md) for the same row used in all three phases.

| Date | Person | Description | Task detail | Notes |
| --- | --- | --- | --- | --- |
| [next date] | [owner initials] | [Task ID and short result] | 1. [action] 2. [observable check and checker] | [ready or waiting · dependency IDs · evidence and revision] |

In an authorized Build, Support reconciles the existing task lists and checklist at intake, on resume, as affected work or evidence changes, and at handback. Each owner updates their own rows with the result, evidence and next action. Management owns the authoritative queue, verifies the reconciliation and routes unresolved decisions to the person with authority.

Keep one live row for each distinct task or check. Fold confirmed duplicates into it, retaining their history and linking any retired ID to the live ID. Verify an expired or released claim before clearing it. Reconcile affected states and dependencies across the lists and checklist. Keep valid passes current and retain replaced results and failed proof in history. Leave blocked checks held with the owner, reason and next check. Before an authorized shared update, reread the record, use its revision guard when available and verify the saved change. When a shared write is outside scope, return the updated record in chat. Destructive changes and external writes require specific authority.

Notes are separate from task steps. Keep entries in timestamp order across authors: `timestamp initials - marker brief note`. Use `o` for an event that happened, `+` for a follow-up outside the numbered steps, and `-` for a note, an unknown or a future event. A future action also needs its own dated task.

Keep a single level of children. When another entry falls between a parent and its children, leave that entry in chronological order and identify the parent on each child using its timestamp or ID. For example:

```text
09:00 KM - o Door A showed “Ticket not found.”
09:02 SL - o The known-good sample checked in.
  09:03 KM - o The failed check used the mock terminal. (09:00)
  09:05 SL - - Both tickets’ sources are unknown. (09:00)
09:07 KM - + Confirm sample-ticket provenance.
```

## Link proof and respond to change

For each requirement record a stable link through **requirement → decision → ticket/task → revision → check → evidence → guide page**, with author/performer, checker and status. Name environment and observed result when tested. Before the document is assembled the page may be `pending assembly`; resolve it after pagination. A single person acting in two roles is a self-check, not independent verification. Keep documented, demonstrated, tested and independently verified distinct.

In Management, record each change request in one line of the existing record. Include the source, kind (add, replace, remove or reschedule), what changes, affected task and check IDs, owner, and the next action with its date or state when applicable. Apply routine changes within confirmed authority. Bring material changes in scope, cost, timing, authority or accountable owner back to the authorized owner. Keep the prior entry and proof. Give new work a new ID, retain IDs for changes that serve the same result, and preserve removed tasks in history.

Route Execution feedback back to Identification. Show a compact update to the working record in the feedback reply, even when a decision is pending or chat is the only authorized record. Link the correction's stable ID and expected result to the affected requirement IDs. Show Management's affected task or check IDs, owners, states and next checks, including any dependent handback or Closing task that stays held.

Include a short **Retained evidence** line for each prior observation relevant to the correction. Put its source next to what the person actually saw, for example `14:10 RK · The archived copy opened successfully`. Keep earlier failures and unresolved facts visible with their original status. Label stale proof separately.

Notify the affected owners within scope, mark only dependent evidence, screenshots, checks and guide pages stale, and keep unaffected results valid. Update the affected lists, continue other authorized ready work, retest at the current revision, resolve updated links and return the changed area to the recipient. In Review, prepare findings and plan without starting build steps; in Build, execute only work already authorized. Stop on explicit direction or a real limit, preserving completed evidence and exact restart conditions.

Verify each required current check before invoking its dependent Execution or Closing action. A check can return successfully with a failed, stale or unknown result. Hold the dependent action until the required check passes, record the next check and continue independent authorized work.

Bind each restore task to its own verified source or snapshot revision and expected state. Immediately before invoking a restore, including on resume, confirm that the action will use that exact source. If you cannot identify what the action will use until after it runs, mark the source unknown and hold the restore and its dependents. Name the owner and next read-only check for the source, and continue independent authorized work. If a restore receipt differs from the plan, preserve both, reconcile the actual source and result against the task's expected state, and repeat affected checks.

See the [VMware host refresh](../assets/strategy-reporting/vmware-host-refresh.md) for the three live lists in one example and the [fictional fair record](../assets/operations/fair-work-record.json) for a working record example. Use your project's IDs, statuses and evidence.

Keep the linked evidence trail authoritative. Derive the agreed reader-specific exports from it: owners need outcomes, decisions and obligations; employees need usable screens and procedures; maintainers need design, environments, deployment and recovery. Choose content by the reader's question, verify the links after pagination and retain unresolved proof. The chosen facilitation mode does not itself grant Build authority.
