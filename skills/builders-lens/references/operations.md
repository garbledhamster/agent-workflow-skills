# Operations and access transfer

Use when the assignment includes operating, transferring or recovering a system. Inputs: agreed scope and package; actual environments and revision; customer account owner; assigned roles, permissions and approved access routes; current runbooks; monitoring, backup and restore evidence; obligations, costs, renewals and escalation contacts. Identify missing values as unknown and assign a next check. Do not infer access or permission from a handoff.

## Register and responsibility

Use the same numbered record for a new operational task, a transfer or a recovery. Replace each field with the current environment, people and evidence. The [synthetic transfer record](../assets/operations/synthetic-transfer.json) shows filled values.

| Part | Replace with the current operation |
| --- | --- |
| 1. Resource and starting state | Resource, environment, revision, baseline and customer account owner. |
| 2. Authorized action | Permitted operation, approved access route, performer, independent checker where required, and approval or escalation owner. |
| 3. Service proof | Expected user-visible result, actual observation, revision and evidence link. |
| 4. Recovery and ongoing work | Stop condition, recovery route, restore observation, renewal or maintenance owner, and the next check for any hold. |

Maintain a linked access and ownership register. For each account or resource capture customer owner, permitted roles and scope, approved location or secure access route, authentication and recovery arrangement, transfer status, ongoing obligations, costs, renewal date, and responsible operator. Record locations and method only, never passwords, keys, recovery codes, tokens or secret values. Transfer secrets separately through the customer's approved secure method and confirm receipt without copying them into documents, logs, screenshots, metadata or editable assets.

Operations owns QA and administration, routine publishing, monitoring, backups, recovery checks, subscriptions, licenses and access management. Engineering implements controls and technical deployment and checks technical recovery. Architecture reviews security boundaries, permissions and risks and arranges independent security testing when warranted. Support reproduces incidents, checks QA findings and verifies monitoring and publishing. Strategy escalates consequential risk and decisions to the authorized owner. The customer owns accounts and decides acceptance; release permission is separate.

For each upload, deployment, incident, QA failure, recovery and renewal identify performer, checker, approver where required, escalation and evidence. Record the actual person as well as the seat. An author checking their own work is a self-check; use a separate checker where independence is required. If an owner, access, safe environment or essential check is absent, hold the affected action and name the decision, responsible person and restart condition. Continue independent authorized work.

## Exercise two different paths

- **Routine upload:** Starting from an authorized editor and safe test content, record the initial version, select the agreed upload route, observe the result and have Operations check the user-facing content. If it fails, preserve the error and prior content, route to Support to reproduce, and retest the user experience after authorized correction. Do not assume a content upload is a technical deployment.
- **Technical deployment:** Engineering identifies the exact revision, target, authorization, controls, baseline, deployment and reversal method. Architecture reviews the security implications, Engineering deploys to the authorized safe environment and checks technical health, and Operations independently checks the user journey. For failure, stop, preserve evidence, escalate through Support and Engineering, recover or reverse within authority, and verify both technical and user-side results. Strategy brings consequential risks or an out-of-scope change to the owner.

Check monitoring, backup and a restore on a safe copy, maintenance, patching, licenses, support ownership and renewal arrangements. Record exact environment, revision, performer, checker, expected result, observation and untried steps. A written recovery procedure alone is documented, not tested. A simulated transfer is illustrative unless an actual authorized exercise is observed.

## Verify transfer without exposing secrets

In a safe synthetic environment, arrange a separate access transfer and recovery exercise using invented identities and a synthetic secret marker. Keep the marker isolated from the package under inspection. The receiver uses the approved separate channel; a different checker verifies access scope and recovery, and records only non-secret observations and proof location. Inspect generated images, selectable text, metadata and editable files for the marker and other sensitive values. If any surface is inaccessible or not inspected, leave that check open; if a marker is found, stop distribution, remove exposure through the approved process and repeat inspection. Never include the marker itself in the delivered evidence. Do not claim an independent transfer or real recovery from a fictional example.

[The synthetic transfer record](../assets/operations/synthetic-transfer.json) demonstrates the shape only. Replace all illustrative values and preserve actual observations and unresolved checks in the project's own record.
