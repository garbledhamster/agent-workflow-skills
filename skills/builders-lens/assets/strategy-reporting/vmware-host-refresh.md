# VMware ESXi host refresh

This worked example uses fictional hosts, people, receipts and results. Jordan is the infrastructure owner. Replace them with evidence from your own migration. See the [reporting schematic](schematic.html) and [room-booking example](room-booking-pilot.md) for the same six parts applied to a different decision.

## Owner report

<a id="report-r1"></a>
**R1 · Recommendation.** Keep the services on `ESXi-02` and bring retirement of `ESXi-01` to Jordan for approval. The three moves and the matched service checks passed. The added file-save check also passed. The old host is empty and available for recovery while the decision is pending. [Strategy](#seat-strategist) · [Architecture](#seat-architect).

<a id="report-r2"></a>
**R2 · What we measured.** Engineering counted the three scoped VMs in vCenter. Operations repeated the same three workstation checks before and after the move. [Engineering](#seat-engineer) · [Operations](#seat-operator).

| Check | Before move, Day 1 | After move, Day 1 |
| --- | ---: | ---: |
| In-scope VMs running on `ESXi-02` | 0/3 | 3/3 |
| Matched Operations service checks passed | 3/3 | 3/3 |
| VMs on `ESXi-01` | 3 | 0 |

<a id="report-r3"></a>
**R3 · What happened.** Reporting moved first and its workstation check cleared the remaining two moves. Jordan reviewed placement and tried all three delivered service paths. The file owner flagged that opening a file left saving untested. The added save-and-reopen check passed on Day 2. Support found zero new migration-related alerts or reports in the agreed window. Service availability between the observed checks is unknown. [Execution](#execution) · [Change record](#management-change-request) · [Support](#seat-support).

<a id="report-r4"></a>
**R4 · Who acts next.** Engineering keeps the old host available for recovery. Support routes any new migration issue to Engineering and Operations. If it affects a required check, Management reopens that work and Strategy revisits the recommendation. [Engineering](#seat-engineer) · [Support](#seat-support).

<a id="report-r5"></a>
**R5 · When to decide.** Placement, the crew and owner checks, Jordan’s visual QA, the added file check and the observation review passed the required review. Jordan decides whether to retire `ESXi-01`. Record his decision separately. Approval is pending. [Closing](#closing) · [Strategy](#seat-strategist).

## Numbered schematic

Use [01.3 Success conditions](../../references/visual-thinking/references/strategy.md#013--ceo--success-conditions) when the question is **Can we bring the old-host retirement decision to the owner?**

```text
                    [1] Owner’s goal
                    /              \
      [2] Measured result     [3] Operating requirement
                    \              /
                    [4] Five-seat record
                             ↓
                    [5] Strategy recommendation
                             ↓
                    [6] Owner report
```

Keep the goal above two separate evidence questions, place the seat record below both, then put the recommendation and report in order. The lines show what each part supplies. Add route checks inside part 3 when the work calls for them. Replace the inputs and keep missing values marked unknown.

| Part | Fixed meaning and replaceable inputs | Filled in for this refresh |
| --- | --- | --- |
| 1 | Goal, scope, deciding question and authority | Move three running VMs to the new host. Jordan decides retirement. |
| 2 | Measure, denominator, before/current period and source | Placement out of three, repeats out of three, and old-host count. Day 1 inventory and workstation records feed [R2](#report-r2). |
| 3 | Invariant, routes and deciding checks | Each VM runs on the intended host and its normal service path works. Check vCenter, Reporting, file share and app, then account for the observation window. |
| 4 | Finding versus expectation, source and revision, performer/checker, uncertainty or dissent, owner and recheck | Link the three task lists, the save-and-reopen change and the [five attributed returns](#shared-evidence-record). |
| 5 | Recommendation and decision condition | Keep the old host available while any required check is open or failed. Bring retirement to Jordan after the linked checks pass. [Strategy](#seat-strategist). |
| 6 | Recommendation, comparison, observations and unknowns, next owners and approval gate | [R1–R5](#owner-report) trace claims to the shared evidence. |

## Seven phases

| Phase | Working output |
| --- | --- |
| Identification | **REF-1.** Refresh the hardware. Done when all three VMs run on the new host, the old host is empty, the crew and owners can use all three services, Jordan has reviewed the delivered paths, and Closing accounts for the observation window and approved changes. Retirement is a separate decision. |
| Management | Casey coordinates the approved move, handoff and 24-hour observation window (Day 1 10:00 through Day 2 10:00). Riley owns moves and recovery. Tag the responsible checker in the shared record. Update at readiness, pilot check, handoff and any hold. Record changes in [one line](#management-change-request). The migration approval covers the three moves. A change to scope, cost, timing, authority or accountable owner goes to the authorized decision maker. |
| Discovery | Both hosts are in the same vSphere cluster, with the same shared datastore and VM networks. Avery’s compatibility and capacity review passed. All three VMs were running on `ESXi-01`. Morgan captured the three workstation baselines in [Operations](#seat-operator). |
| Planning | Build the [three live task lists](#three-live-task-lists) together. Start with ready work and pull newly ready rows as prerequisites pass. |
| Staging | Engineering uses vMotion to move the running VMs. Engineering and Operations pair on placement and service checks. Support joins on a failure. Architecture joins on a design or prerequisite issue. |
| Execution | Operations hands the result to Jordan and the service owners. They use it and report what they see. Management captures corrections in Identification, updates the affected tasks and returns the repaired result for an affected-area recheck. |
| Closing | Reconcile original and current evidence, observation results and follow-ups. Strategy gives one short report. Record the retirement decision separately. |

If compatibility, a move, placement, or a service check fails, stop further affected moves. Capture the last known placement and the failed check. Engineering diagnoses with Support. Before an authorized return of an affected VM, Engineering verifies that the old host can safely leave maintenance mode and is again eligible to run that VM. After recovery, repeat placement and normal-use checks. Resume affected moves after the prerequisite passes and any required restart decision is recorded. Continue independent authorized work.

## Three live task lists

Day 1 and Day 2 are relative to the planned move. Notes show the initial state, the current replay result and its evidence. EN is Riley (Engineering), OP is Morgan (Operations), SU is Sam (Support), and ST is Casey (Strategy and Management coordination). RO, FO and AO are the Reporting, File Server and Internal App owners.

### Staging

| Date | Person | Description | Task detail | Notes |
| --- | --- | --- | --- | --- |
| Day 1 | EN | **S1 · Task · Verify target readiness** | 1. Confirm host inventory, capacity, shared datastore, VM networks and vMotion compatibility. <br> 2. Confirm recovery access to the old host. | Ready after Discovery → done. [Architecture](#seat-architect) |
| Day 1 | EN | **S2 · Task · Move Reporting first** | 1. vMotion the running Reporting VM. <br> 2. Confirm it runs on `ESXi-02`. | Waiting for S1 → done. [Engineering](#seat-engineer) |
| Day 1 | OP | **S3 · Task · Check Reporting from a workstation** | 1. Generate and open Daily Summary from a workstation. <br> 2. Confirm the expected totals. | Waiting for S2 → pilot passed. [Operations](#seat-operator) |
| Day 1 | EN | **S4 · Task · Move File Server** | 1. vMotion the running File Server VM. <br> 2. Confirm it runs on `ESXi-02`. | Waiting for S3 → done. [Engineering](#seat-engineer) |
| Day 1 | OP | **S4a · Task · Check the file share** | 1. Open the agreed file from a workstation and read its expected contents. | Waiting for S4 → done. [Operations](#seat-operator) |
| Day 1 | EN | **S5 · Task · Move Internal App** | 1. vMotion the running Internal App VM. <br> 2. Confirm it runs on `ESXi-02`. | Waiting for S3 → done. Independent of S4 and S4a while eligible. [Engineering](#seat-engineer) |
| Day 1 | OP | **S5a · Task · Check the app from a workstation** | 1. Sign in from a workstation and open the assigned work queue. | Waiting for S5 → done. [Operations](#seat-operator) |
| Day 1 | EN | **S6 · Task · Clear the old host** | 1. Confirm zero VMs on `ESXi-01`. <br> 2. Place the host in maintenance mode and keep it available for recovery. | Waiting for S3, S4a and S5a → done. [Engineering](#seat-engineer) |
| Day 1 | OP | **S7 · Task · Hand over the checked services** | 1. Give Jordan and the owners the normal entry points, checks and any open items. | Waiting for S6 → handed over. Releases Execution. [Operations](#seat-operator) |

### Execution

| Date | Person | Description | Task detail | Notes |
| --- | --- | --- | --- | --- |
| Day 1 | RO | **E1 · Task · Run the daily report** | 1. Generate and open the usual report. <br> 2. Record the result. | Waiting for S7 → done. [Operations](#seat-operator) |
| Day 1 | FO | **E2 · Task · Read a file in normal use** | 1. Open the agreed file from the usual workstation. <br> 2. Record whether its contents are readable. | Waiting for S7 → read passed. Original result retained. [Change record](#management-change-request) |
| Day 2 | FO | **E2a · Task · Save and reopen a file** | 1. Save an agreed test edit in the share. <br> 2. Close, reopen and check the saved contents. | Ready after CR-01 and E2 → passed. [Change record](#management-change-request) |
| Day 1 | AO | **E3 · Task · Use the internal app** | 1. Sign in and open the usual work queue. <br> 2. Record the result. | Waiting for S7 → done. [Operations](#seat-operator) |
| Day 1 | OP | **E4 · Task · Package Jordan’s walkthrough** | 1. Give Jordan one short path through vCenter and each delivered service, with known open items. | Waiting for S7 → done. [Operations](#seat-operator) |
| Day 1 | **Jordan** | **E5 · Task · Do the human visual QA pass** | 1. Open vCenter inventory. Check all three VMs on the new host and the empty old host. <br> 2. Open Reporting and run the report. <br> 3. Open the file share and read the test file. <br> 4. Sign in to Internal App and use the work queue. <br> 5. Flag anything that looks or feels wrong. | Waiting for E4 → walkthrough done. Jordan covers every agreed delivered path. [Operations](#seat-operator) |
| Day 1–2 | ST | **E6 · Task · Route feedback** | 1. Capture findings in Identification. <br> 2. Assign repairs and rechecks in the affected list. <br> 3. Bring Jordan back to the affected result when his judgment is needed. | Ready on feedback → routed CR-01. Other checks continue. [Change record](#management-change-request) |

### Closing

| Date | Person | Description | Task detail | Notes |
| --- | --- | --- | --- | --- |
| Day 2 | SU | **C1 · Task · Review the observation window** | 1. Review alerts and incidents for the agreed window. <br> 2. Assign open findings with a next check. | Waiting for end of window → reviewed. [Support](#seat-support) |
| Day 2 | ST | **C2 · Task · Reconcile promises and results** | 1. Match REF-1 to all five returns and prior/current proof. <br> 2. Close verified work and assign open follow-ups. | Waiting for E1–E6 and C1, plus E2a after CR-01 → reconciled. [Evidence](#shared-evidence-record) |
| Day 2 | ST | **C3 · Task · Give Jordan the decision report** | 1. Give the recommendation and evidence, including any hold and how it clears. | Waiting for C2 → report delivered. Flag open checks as they arise. [Report](#owner-report) |
| Pending | Jordan | **C4 · Task · Decide whether to retire the old host** | 1. Review C3 once the required checks pass. <br> 2. Management records Jordan’s separate decision and any conditions. | Waiting for C3 → ready for Jordan. Approval pending. Old host remains available. [Decision](#report-r5) |

## Management change request

| ID, date and source | What changes and where | Owner, next action and state |
| --- | --- | --- |
| CR-01 · Day 1 · File Server owner | Add save and reopen as a required check. Keep the E2 read pass. Add E2a and make it a C2 prerequisite. | FO runs E2a on Day 2. Open until the separate write check passes. Day 2 10:15 passed on `refresh-r2`. |

Management recorded the request against REF-1 in Identification. The owner saved an edit to the agreed share test file, closed it, reopened it and saw the expected text. Operations checked the owner’s receipt. The placement and other service checks still applied. C1 and the other Execution tasks continued while C2 waited for E2a.

Use one line for routine add, replace, remove or reschedule requests. Keep the original task ID, disposition and evidence. Update the affected dependencies, notify the owners and repeat only the affected checks. If E2a fails, preserve the read pass and failed write evidence. Route diagnosis and an in-scope repair to Engineering, have the file owner repeat E2a on the repaired revision, and ask Jordan to revisit the file path if the repair changes what he reviewed. Keep C2 open and the retirement decision on hold.

## Shared evidence record

**Decision V1.** Can we bring retirement to Jordan? The rows below are example evidence IDs. In live work, attach the actual timestamped vCenter task and inventory results, workstation checks, owner and Jordan feedback, alert or incident review, and the authorized decision.

<a id="seat-support"></a>
**SU1 · Support.** Sam reviewed `alerts-and-incidents-r1` for Day 1 10:00 through Day 2 10:00. Expected no unresolved migration issue. Found zero new related alerts or reports in those sources. Morgan checked the covered window. Unreported interruptions are unknown. Sam routes any later reported issue to Riley with affected service and time. [R3](#report-r3) · [R4](#report-r4).

<a id="seat-architect"></a>
**AR1 · Architecture.** Avery checked `host-readiness-r1` for CPU compatibility, capacity, shared datastore, VM networks and recovery access. Riley corroborated access in S1. Avery checked the placement and service records against the design, with no exception in the example. Avery reviews any failed readiness or changed recovery assumption before further affected moves. [R1](#report-r1).

<a id="seat-engineer"></a>
**EN1 · Engineering.** Riley recorded three successful vMotion tasks in `vcenter-placement-r1`, Reporting first and then File Server and Internal App. Inventory showed all three running on `ESXi-02` and zero VMs on `ESXi-01` in maintenance mode. Morgan checked the final inventory. Riley handed the task receipts and expected service paths to Morgan and owns technical diagnosis and recovery. [R2](#report-r2) · [R4](#report-r4).

<a id="seat-operator"></a>
**OP1 · Operations.** Morgan’s `workstation-checks-r1` recorded the same 3/3 before and after. Daily Summary generated and opened with expected totals, the agreed share file opened with expected contents, and app sign-in opened the assigned work queue. Each service owner recorded their own normal-use pass, and Jordan recorded his vCenter and three-path walkthrough in `owner-checks-r1`. The file owner performed E2a in `refresh-r2`, a record revision adding write proof. Morgan checked that receipt, kept E2 and sent Casey both results. Engineering changes would call for affected-area repeats. [R2](#report-r2) · [R3](#report-r3).

<a id="seat-strategist"></a>
**ST1 · Strategy.** Casey asked whether all three workloads moved, whether the matched checks and owner paths worked, and whether it was time to decide on the old host. Casey reconciled `closing-r2` against SU1, AR1, EN1, OP1 and CR-01. The workloads run on the replacement hardware. Keeping the old host available preserves recovery and keeps a second host in operation during the window. The added cost is unknown. The required checks passed. Approval is pending. [R1](#report-r1) · [R5](#report-r5).

## Varied input

Before E2a, [R1](#report-r1) says **keep the services on the new host and hold retirement until the file owner verifies saving**. [R3](#report-r3) retains the original read pass and marks saving unknown. [R4](#report-r4) assigns the save-and-reopen check to the file owner. [R5](#report-r5) waits for E2a. The fictional pass clears the last open retirement prerequisite and yields the owner report above.

Change just the E2a result to “saved edit was missing on reopen.” R1 holds retirement and keeps the old host available. R3 preserves the read pass and records the failed write check. R4 gives Engineering diagnosis and the file owner the recheck. R5 holds until the repaired revision passes E2a and any affected review. [R2](#report-r2) stays at 3/3 moved, 3/3 matched checks and zero on the old host. Those observations came from separate checks.
