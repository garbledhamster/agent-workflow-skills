# Independent verification

QA starts from an identifiable build on the authorized target, using disposable data and reversible actions. Verify a known failure first where safe. Run the actual journey from its normal entry point. Cover relevant frontend and backend paths, visible headed and headless browsers, keyboard, touch, approved sizes, error handling, recovery and persistence. Check nearby regressions in proportion to risk. Use supported alternative runners if needed. Label mocks, simulations and partial coverage. If a display, service or access is missing, continue the checks you can run. Keep the missing end-to-end check pending with the exact proof needed. Never substitute a screenshot for interaction.

Record the revision before and after. Rerun after drift. Preserve intermittent failures and report frequency, conditions and impact. A later success does not clear an unexplained required failure. Send [findings](record.md) to Planner. Observe the critical escalation and receipt rules in [operations](operations.md). Builder supplies fixed revision and steps. QA independently repeats the same path, verifies related state and sends the result to Planner. If the fix arrives after cutoff or expiry, retain a pending retest with owner. A QA pass is provisional.

Approver reviews the plan, high-risk milestones and final integrated target. Compare original request and approved references directly to the translated spec, tickets, live artifact and QA evidence. For every omission give original clause, contrary observation, revision, smallest discriminating test and expected result. Planner reopens and sends it through repair and retest. Resolve disputes with evidence. No vote or Planner override can compel approval. Only unresolved owner intent goes back to the user.

**Example.** A truck purchase saves correctly from a dropdown. The agreement calls for illustrated selectable vehicles in a grid. Even if the plan only mentions purchase, reject the selector. Restore the missing story and reopen work. Check the rendered grid, keyboard and touch selection, purchase, reload and saved vehicle on the new revision. With a missing backend keep persistence pending. Close only accepted outcomes. Reopen on integration regressions.

## When the owner corrects an example

Preserve the old verdict with its original agreement revision. If the user clarifies that a picker belongs on an existing screen, a standalone demo cannot prove placement. Reopen the affected requirement. Walk the actual entry path, check which choice is emphasized, how its neighbors appear and how selection changes in both directions. Reuse only unaffected evidence. A test fixture is never a substitute for approval of the target product.

## Routing evidence

For runs using stage routing, independently compare each stage record to the actual task, current revision and worker output. Verify discovery, triager selection or justified no-match, concrete application and proof. Missing, stale or decorative evidence keeps affected acceptance open. For new runs set `routing_required: true` and list every applicable stage ID in the separately preserved agreement as `routing_stages`; supply matching `routing` rows in the review. Each row contains `task`, `discovery`, `triager`, `selection`, `contribution`, `proof`, `revision`, and `status` (`applied` or `no-match`); no-match additionally requires a nonempty `reason`. Use a registered skill name as `selection`, or a JSON array of individual registered names for multiple skills. Qualified names and source paths are accepted and normalized to their skill name; delimiter-joined strings are invalid. Recursive selections `skills`, `what-skills-should-i-use` and `build-it-crew` are rejected after normalization. For no-match, set selection to `"none"` and provide the reason. Carry forward verified unaffected stage evidence only after reconciling it to the delivered revision. Each stage occurrence must record a fresh triager ID distinct from every other triager and worker ID after trimming whitespace and ignoring case. The helper checks completeness and structural contradictions; it cannot establish real independence, truth, application or live discovery. For a genuinely pre-integration agreement, preserve its independent provenance, add `schema: "pre-routing-legacy"` to a copy, and invoke `python scripts/accept.py agreement.json review.json --legacy`. Legacy mode rejects agreements containing routing fields. New agreements must use routing and cannot use legacy mode.

## Final readback

Use the following checks even without Python. Compare the independent baseline to every current outcome. Verify distinct worker identities and contributions, actual proof links, revision and environment. Resolve every hold. Read back issue states and table dispositions, record and final artifact. Approver supplies a final integrated verdict. Only after acceptance record completion in the handoff, then complete the matching native goal if present and verify returned status. Planner delivers entry point, version, architecture link, checks, limits and operating, update and recovery instructions. If incomplete, return verified results, defects, missing checks, owners and restart conditions instead.

Optional Python 3.9+ helper, run from the skill directory with two independently maintained JSON files.

```text
python scripts/accept.py agreement.json review.json
```

Example new agreement and routing row (replace placeholders with real evidence):

```json
{"agreement":"r1","target":"test","checks":{"save":"Reload retains selection"},"routing_required":true,"routing_stages":["qa-1"]}
```

```json
{"qa-1":{"task":"reload","discovery":"catalog.jsonl","triager":"t1","selection":"unit-testing","contribution":"checked reload","proof":"qa-log#reload","revision":"v2","status":"applied"}}
```

For no-match use `"selection":"none"`, `"status":"no-match"` and a nonempty `"reason"`, with proof of the selection pass. A selection such as `"no suitable skill"` is invalid. Include the routing object alongside the common review fields shown in the legacy review below. The complete matching review below uses the agreement above; replace its illustrative evidence with verified records.

```json
{"agreement":"r1","target":"test","revision":"v2","workers":{"planner":"p1","builder":"b1","qa":"q1","approver":"a1"},"holds":[],"checks":{"save":{"revision":"v2","qa":"pass","approval":"accepted","observed":"Reload retained truck","proof":"test-log#run2"}},"integrated":"review-log#v2","routing":{"qa-1":{"task":"reload","discovery":"catalog.jsonl","triager":"t1","selection":"unit-testing","contribution":"checked reload","proof":"qa-log#reload","revision":"v2","status":"applied"}}}
```

Legacy example agreement (invoke with `--legacy`):

```json
{"schema":"pre-routing-legacy","agreement":"r1","target":"test","checks":{"save":"Reload retains selection"}}
```

Legacy example review

```json
{"agreement":"r1","target":"test","revision":"v2","workers":{"planner":"p1","builder":"b1","qa":"q1","approver":"a1"},"holds":[],"checks":{"save":{"revision":"v2","qa":"pass","approval":"accepted","observed":"Reload retained truck","proof":"test-log#run2"}},"integrated":"review-log#v2"}
```

Use actual worker IDs and proof locations. Exit 1 signals gaps and 2 invalid input. Exit 0 means the fields agree. Only a live independent review can establish truth, coverage, permission and acceptance.
