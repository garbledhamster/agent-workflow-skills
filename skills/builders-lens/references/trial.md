# Reversible engineering trials

Use this when a design depends on an uncertain behavior, a change can break a customer journey, or a handoff needs recovery proof. Pair it with the [design decision](design-decisions.md) when the observations could change the recommended design.

## Agree on the one action and its deciding check

Name the journey and the person trying to complete it. From the actual route, trace input → validation → permission → authoritative write → response → recovery. At each exchange identify the component that owns the truth, the person who investigates failures and what the customer sees. Verify each writer, including imports, administration, callbacks and retries. Treat uninspected paths as unknown.

Start with a safe copy and the risk that would most change the design choice. Agree on the existing behavior to compare, what must always be true, the observation that would prove the change, and the observation that would disprove it. Confirm which environments, revisions and devices the trial covers and who can stop or restore it. Do not point experiments at live data or use access or services outside the confirmed scope. An experiment does not grant authority for a release.

### Reuse the trial record

1. **Baseline** · Fill in the reader's action, entry route, actual revision, safe environment and current observation.
2. **Change** · State the invariant, exactly which route or input changes, and who is authorized to act or stop.
3. **Proof** · Name one observation that supports the claim and one that disproves it. Record the actual result, performer, checker and evidence for each exercised case.
4. **Recovery** · Record the restore boundary, the original record or action to find afterward and the normal path to repeat. Hold the decision if a deciding observation is missing.

| Risk | Baseline and deciding observation | Disproof and recovery |
| --- | --- | --- |
| A single-capacity reservation | Trace the actual entry paths and existing interval rule. Submit equal and different-start overlaps for one room, adjacent times, separate rooms, real concurrent commits and repeat requests. One conflict contender wins and the others receive a next action. Verify rejected authority, allowed cases and what each customer sees. | An overlapping write on any route, a rejected valid adjacent or separate-room booking, or a repeat creating a second booking disproves the rule. After lost confirmation, retrieve the existing booking using its original identity and retry confirmation. Verify notification independently of the booking commit. Leave concurrency pending if only a sequence ran. |
| An offline inspection | Start at the last authoritative revision. Save without network and record the queued item's identity. After restart, look for that same item in the local queue before reconnecting. Keep queue survival unverified until the item is observed after restart. Then reconnect after another edit or revoked access. Show whether the edit is saved locally, pending, accepted, rejected or needs review. A lost acknowledgment must allow the original request to reach its prior result. | A queued edit vanishing after restart, a retry replacing changed data, or revoked access writing centrally disproves the trial. Keep the original. After the access owner restores permission, explicitly retry the unchanged request. Verify access again and send any intervening edit to the named resolver. Check which accepted records a restore brings back and say what would be lost with the device. If a scanner decides the design, test that device and actual host before recommending a client. |
| A runtime migration | Confirm why the records must move and inspect logs, backups, integrations, patch and incident owners, and support access. On an authorized copy, identify the writer and stop owner for each stage, reconcile records and then create a later write. Preserve the framework and repository as options unless evidence calls for changing them. | A write accepted by a retired writer, an unreconciled copy, an uncovered patch or incident owner, or a later write lost on recovery blocks the affected cutover decision. Rehearse quiescing the writer, restoring or switching back, replaying or reconciling later writes, and retesting the customer's normal route. Record who can stop the move and what they need to see beforehand. |

## Run a fictional trial

The [runnable fixture](../assets/trial/trial.py) uses Python’s standard library, creates fresh temporary SQLite files, and removes them after printing the observations. From the package root run one of:

```text
python assets/trial/trial.py booking
python assets/trial/trial.py offline
python assets/trial/trial.py migration
```

The booking demo runs four competing writer entry paths against one room and recovers a failed simulated notification after reopening the ledger. The offline demo saves an edit, reopens its local queue, and retries after a lost simulated acknowledgment. The migration demo switches between file-backed writers, adds a later record, and verifies that the restored writer retains it. The fixture uses synthetic permission, conflict and recovery paths. The demo does not exercise a real user interface, independent databases over a network, physical device loss, scanner, provider, distributed transaction, real message delivery or release. The standard-library fixture can demonstrate the explicitly observed local behavior. Use actual environment evidence for a system decision.

## Close the trial or revise the plan

Record the journey, checked revision, environment, performer and checker, expected outcome, actual observations, limits and evidence. Preserve the next check and its owner for each gap. Compare repair and replacement against the demonstrated platform limit. A failure in a test copy may change the recommendation or call for another trial. It does not by itself prove a production failure.

When an exception overturns the plan, record the previous assumption and observation. For example, if a website passes booking checks but an import bypasses the interval rule, preserve the website run and mark integrated booking proof stale. Use the [working record](workflow.md) to link the affected writer, check, evidence, operator instructions and current plan revision. Give Engineering the repair and Operations the subsequent user-side recheck. Keep other ready authorized work moving. A separate provider change remains held for its decision owner. Recheck the full journey after the repair and retain both generations of evidence.
