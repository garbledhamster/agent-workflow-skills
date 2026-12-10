---
name: build-it
description: Use when the user says “build it” to deliver the agreed version through every ticket round and verify it at the intended destination. Also use to resume a Build It run.
---

# Build It

Deliver the version the owner discussed. Identify the product, intended destination and evidence of completion from the brief. For example, a working local tool and a publicly available service have different acceptance checks. Keep the scope and permissions that apply to the actual request.

## Two rounds with the owner

Use the Roundtable, Ask de Bono and Auto Grill skills when installed. If a companion is unavailable, use the steps below and describe the roles that actually ran. Start alignment in chat. Once the project home and permission to write there are established, keep one permanent [architecture record](references/architecture-record.md) for the build. Link the product spec and real backlog there.

1. **Choose the table.** Describe the finished result in a sentence. Recommend experts suited to this particular build, what each will resolve and a useful alternative. Let the owner pick, swap or delegate. Explain whether one agent will apply several perspectives or independent workers will take assignments. Offer planning, execution and testing approaches with reasons. Wait for the owner's answer.
2. **Test the agreement.** Use that answer to bring forward consequential questions and a recommendation for each. Confirm the observable end state, delivery target, constraints and which trade-offs the owner retains. Carry unanswered setup choices forward. Settle the methods for each phase through selection, explicit deferral or delegation. Wait for the owner's response before starting autonomous rounds.

Use existing exchanges if they settled these decisions. On resume, read the agreement and reconcile it against live evidence. Keep the owner's corrections and the decisions they supersede together.

## Keep the build resumable

After both rounds are settled and execution is approved, use Codex's native Goal tools when available. Call `get_goal` first. Reuse the Goal for this build, or use `create_goal` when the thread has no unfinished Goal. State the agreed outcome, authorized target, acceptance evidence, phase order and approval boundaries. Respect a paused Goal and leave unrelated Goals alone. A planning discussion or an edit to this skill does not start a build. When Goals are unavailable, continue within the active session and use the architecture record to resume.

Maintain the [per-thread handoff and check the optional hooks](references/compaction-recovery.md) on the current machine. Before changing hook configuration, ask the owner to opt in. Continue the build using its checkpoint if the owner defers setup or hooks are unavailable.

After compaction, read the saved handoff, then check the existing Goal, actual work, and live worker status. Let running assignments finish, recover completed outputs, and use `followup_task` for an available idle worker with unfinished work. If a worker is gone, recover its partial work before reassigning the remainder within the agreed team scope. Continue the next authorized step and respect saved holds and later user instructions.

## Let the table resolve the work

Have the table consider the same question together. Open with the outcome, then consider evidence, reactions, alternatives, benefits and failure modes before deciding how to act. Use the selected roundtable methods. The lead asks and answers the next material questions in batches. Consult relevant, authorized owner guidance and project decisions. Attribute any new inference to the agent that made it. Record the reason, evidence, contrary view and what would reopen a consequential decision.

Use independent workers when the chosen mode permits it and a separate investigation, implementation task or acceptance check would materially help. Assign each a bounded question, table task ID, permitted inputs and actions, expected output and closure check. Record who actually ran it and reconcile their result. In a single session, name the perspectives applied by the lead. If independent verification is still required and unavailable, record the open check.

Investigate gaps and try reversible options within the agreement. Extra work needed to meet an agreed requirement belongs to the table. Bring the owner a decision when the viable choices would change the agreed outcome or commitment, or when only the owner can grant the required authority or access. Give the options, consequences, recommendation and exact work on hold. Continue independent work. Apply the owner's response to the affected tasks and checks.

## Finish the ticket rounds

1. Reconcile the product spec, table tasks, live tracker, earlier attempts, and state at the target. Give each product story an observable acceptance check. Open or reopen implementation tickets in the owning tracker for uncovered work. Record real IDs before implementation. Use the project's established tracking method for other deliverables.
2. Keep the table's investigations, assignments and cross-ticket checks in the architecture record. Give each an owner, next action and closure evidence. Link the relevant implementation issues. A single table task can span several tickets.
3. Work ready tickets, review the result and exercise the user journeys through normal entry points. If closed work fails the integrated check, capture the failure, reopen the issue or file a defect, and continue the next round. Before retrying an uncertain write, check what the tracker and target actually received.
4. Continue until the agreed journeys pass at the authorized target and all in-scope tickets and table tasks are accounted for. If a dependency blocks progress, save the exact remaining check, owner and restart condition. Close on the verified artifact, version, issue states, acceptance evidence and record link.

Once those checks pass, record completion in the handoff. If the native Goal tools are available and the thread has a Goal for this build, use `update_goal` to complete it and verify the returned status.
