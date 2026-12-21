# Customer handoff

Use when a customer needs project documentation or a takeover. Take the confirmed reader, intended outcome, environments, formats, exclusions, scope, revision and current evidence from the shared record. Propose one package with a reason, reuse answers already given and confirm material gaps before committing. Essential covers summary, deliverables, basic instructions and proof; Standard adds illustrated procedures, diagrams, testing and support; Complete accounts for all 16 D16 sections, editable sources, independent rehearsal and customer decision. Custom records selected sections and exclusions. Every choice identifies ownership, safety concerns and missing checks. Omitting documentation cannot waive a mandatory safety or release check.

Derive the handoff from the same evidence trail as the task list: requirement -> decision -> task -> revision -> check -> evidence -> guide page. Record author, checker, result and status; identify actual environment and revision for a test. A self-check is not independent. Link the Decision Register and Deliverables and Assets Register, with ownership, locations, versions, rights, access and transfer status. Do not place secrets in prose, metadata, captures, or editable sources. Select the smallest material needed for each reader: owner (outcome, decisions and obligations), employee (screens and procedures), maintainer (design, environments and recovery). Record why sections are inapplicable and check every link and page after final pagination.

### Reuse the handoff record

1. **Delivery** · Fill in the revision, package, readers, environments, exclusions and the authorized acceptance owner.
2. **Reader paths** · Give each agreed reader a starting page, the actions they need and the destination that shows the result.
3. **Evidence** · For each requirement link the decision, affected task, checked revision, result, performer, checker and guide page. Keep two generations when a change supersedes proof.
4. **Open work and decisions** · Record each hold, its owner, the next check and the decision it controls. Keep acceptance and release permission separate.

If a screen changes, reopen only the linked pages and evidence. Confirm the new revision's contents links, the affected reader path and the relevant check before handing it back.

### Build the Complete document

Keep the section order and use the current project to fill each slot. Record any inapplicable slot with its reason. Link the owner's review to decisions and outstanding obligations, the employee's route to screens and instructions, and the maintainer's route to sources, deployment and recovery.

| Section | Fill from the shared record |
| --- | --- |
| 1. Executive Summary | Outcome, owner, readiness, holds and next action. |
| 2. Original Objectives | Original commitments, requirement IDs and observable results. |
| 3. Scope of Work | Deliverables, agreed changes, exclusions and open obligations. Link the Deliverables and Assets Register. |
| 4. Final Product | Delivered revision, normal entry points and numbered, full customer-facing screens and states. |
| 5. How It Works | Normal use, exchanges and fallbacks, with the agreed diagrams. |
| 6. Common Procedures | Illustrated everyday tasks and what the reader should observe. |
| 7. Standard Operating Procedures | Setup, rebuild and recovery, with stop and completion checks. |
| 8. Technical Documentation | Source, version, boundaries, interfaces, build and test. Link the Decision Register. |
| 9. Security and Risk Assessment | Permissions, controls, risk owners, exceptions and review evidence. |
| 10. Access and Ownership Register | Account ownership, access scopes, approved transfer route and recovery. Link the Deliverables and Assets Register. |
| 11. System Administration and Maintenance | The recurring jobs, patching, monitoring, backups, restore checks and renewals. |
| 12. Deployment and Environment Records | What runs where, its revision and how to deploy, verify and reverse it. |
| 13. Proof of Completion | Requirement IDs tied to checks, revisions, results, evidence and outstanding proof. Include QA and the rehearsal. |
| 14. Support and Recovery | Contacts, diagnostics, fallback, escalation and the recovery recheck. |
| 15. Strategic Assessment | Outcome versus objectives, cost, trade-offs, risks and recommendation. Link the Decision Register. |
| 16. Customer Acceptance | Exact revision, authorized decision, date, exceptions and return path. |

Assemble one searchable PDF with clickable contents, original approved redacted captures and editable files. Include navigation, menus, dialogs, confirmations, errors and recovery at the relevant places. Check reading order, navigation, text extraction, contrast, image descriptions and accessibility using the actual tools. Hold any essential missing proof or use a verified accessible alternative. The [fictional fair PDF](../assets/handoff/fair-example-v2/handoff.pdf) and its [editable source](../assets/handoff/fair-example-v2/source/) are the starting revision. The [corrected PDF](../assets/handoff/fair-example-v4-corrected/handoff.pdf) and its [editable source](../assets/handoff/fair-example-v4-corrected/source/) show the screen correction and preserve earlier evidence. Section 13 links the local screen self-check and the two pending receiving-shift checks to their own evidence. The project's original examples are covered by the [package license](../LICENSE.md). To regenerate, use [the local builder](../assets/handoff/build_package.py) with ReportLab installed and a fresh output directory: `python build_package.py --output <new-directory>`.

A screen correction returns to Identification. Follow the links to flag dependent captures, checks and pages stale, retain the earlier proof and unaffected results, notify owners, regenerate the affected material and check the updated page links. Do not treat regeneration as an observed retest. Preserve the plan baseline and carry the package choice, revisions, holds and next owner through resume.

The [corrected example’s HTML reader](../assets/handoff/fair-example-v4-corrected/source/reader.html) uses the same three paths, registers, proof and numbered capture descriptions. The local builder writes `source/reader.html` beside the editable files. Open it when the PDF’s reading order or navigation presents a barrier. Check the chosen format with the reader’s keyboard and assistive technology before closing the accessibility requirement.

For Complete, provide the package and authorized access to a competent independent reviewer for the [takeover exercise](../assets/handoff/takeover.md). Capture identity, independence, revision, environment, observations, missing access and coaching; repair and repeat affected steps unaided. Record documented, demonstrated, tested and independently verified as distinct evidence levels. Hold required missing checks. Keep readiness, release authority and customer acceptance separate. Record actual authorized acceptance, permitted exception or return against the exact delivery revision; keep any signed copy immutable and edit a separate living version. Never turn the examples into an assertion of customer approval.
