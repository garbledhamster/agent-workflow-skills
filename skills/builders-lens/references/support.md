# Support: issues, recovery and closing

Use for a reported failure, an Engineering cleanup or maintenance handoff, a user-side QA finding or delivery readiness. Take the report, source and urgency, expected and observed results, environment or revision, granted authority, existing owner and issue records, and affected journey and checks. Mark missing inputs unknown.

## Route an issue

1. Preserve the report and reproduce it safely alongside a known-good comparison when available. Record the exact starting state, actions, observed and expected results, source and revision. Keep hypotheses separate from observations. Choose the smallest safe check that can distinguish them; if reproduction is unavailable, say what evidence is missing and who can obtain it.
2. Verify the responsible owner and search the permitted tracker for a matching record. Verify authority for the particular write. If all three are established, update that one verified record once with evidence, urgency, uncertainty, next check and owner. Keep the existing issue history. A general mode choice, vote or dispatch is not write authority.
3. If routing, matching or authority is unknown or ambiguous, return a portable in-chat note with source, expected and observed behavior, urgency, uncertainty and the next routing check. Explicitly mark owner and delivery unconfirmed where applicable. Do not imply it was delivered or invent a fallback tracker.
4. Explore and Review yield findings and proposed actions. Build permits the confirmed scope and checks only. Route an adjacent fix, destructive cleanup or external write for separate authority. Preserve evidence and continue other authorized work.

### Reuse the issue record

| Part | Replace with the current issue |
| --- | --- |
| 1. Report | Source, expected and observed behavior, affected user or route, urgency and revision. |
| 2. Check | Starting state, steps, known-good comparison, actual result, performer and evidence. |
| 3. Route | Confirmed owner, matching record, granted write scope and the next action. If any of these are unknown, give the in-chat handoff with the missing fact. |
| 4. Verify | Changed revision, technical check, user-side recheck, each checker and the result that would lift the hold. |

If a reproduction or cleanup changes only one route, recheck that route and its dependent user journey. Keep the first failure and other current proof linked at handback.

## Recheck and close

Support performs [task-list and checklist upkeep](workflow.md#task-list-and-rapid-notes) throughout an authorized Build and reports the reconciled record to Management at handback. In main chat, credit the assistant acting in the Support seat for upkeep it performed and keep named task ownership visible.

Support takes final cleanup and routine maintenance that Engineering hands over with a named task, authorized scope and a check for completion. Confirm those inputs before acting. Record what actually changed and whether the done check passed. Return affected technical checks to Engineering and user-side checks to Operations. Hold destructive cleanup, especially deletion of evidence, and unrelated changes until the responsible authority specifically approves them. Keep the evidence available and proceed with unrelated authorized work.

Engineering hands its result and technical evidence to Operations for a user-side check. Operations sends a failure to Support. Support verifies a routine recovery within authorized scope and returns it to Operations to recheck the user journey. For a complex defect, send Engineering the reproduction, comparison, evidence, impact and unresolved questions. Recheck both the technical fix and the user's affected path. Bring Architecture in early if the design is in question; Architecture reviews fit and handoffs before Strategy's final team review.

Keep one attributed closing record with separately labeled findings for Support's issue trail, recovery and completed or held cleanup, Engineering's changes and checks, Operations' user-side checks, Architecture's fit and exceptions, and Strategy's review against the agreed outcome. Name actual performer and checker, revision, evidence, security review, QA result, obligations, dissent, scope or budget exceptions, and each open item's owner and next check. Distinguish documented instructions, demonstrated examples, tested observations and independent verification by another checker. A role change by the same person is a self-check. In each seat's entry, carry forward its earlier still-valid results alongside its latest results and open checks. Keep the action, performer and receipt together in that seat's entry even when another seat or the summary also cites the result. For each reported recovery, reproduction, change or check, tie its observed result and source to the person who performed that act. Distinguish that person from the assigned owner and the reviewer of the evidence. In main-chat mode, do the in-scope seat reviews from the available evidence and credit the main-chat assistant for those assessments. Label fictional or historical receipts as supplied evidence and keep their recorded performers attached to their actions.

Reopen gaps and connected journeys. A missing essential check means partial or held, with owner, next check and condition to resume. A completed advisory recommendation may retain open implementation questions. State release authority and customer acceptance separately: Strategy recommends; the authorized customer decides. Keep that decision pending until the customer acts. Lead a phone-readable handoff with action or hold, owner and reason.
