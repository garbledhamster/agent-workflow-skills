# Workflows and incident checks

## Choosing what AI should do

1. Identify a task people already do and the result they recognize as good. Record the usual volume, time, error cost and who checks it. Include an accessible manual path and how a user reaches it.
2. Decide what the AI may see, what it may suggest and what it may change. Higher consequence or harder-to-reverse effects call for stronger authority and an independently observable result.
3. Compare options against the same representative examples. Include valid, missing, stale and misleading input; ambiguous requests; unauthorized actions; output quality; and a human review case. Include only cases that affect a real choice. Track quality, rework, user burden, cost, latency and failure severity as appropriate.
4. Try in a fixture or draft-only mode before broadening scope. Record an owner, go/no-go thresholds, release and rollback checks. Re-run relevant examples on changes to the model, prompts, retrieval, tools, permissions or upstream data.

## Troubling results or unexpected actions

| Symptom | First useful check |
| --- | --- |
| Incorrect or drifting answer | Compare the same input across last good and current model, prompt and retrieved sources. Record which citations actually support the output. Separate missing source material from generation error. |
| Wrong recipient, account, permission or action | Identify the real tool identity, authenticated request, requested scope, actual destination and provider receipt. Preserve evidence and stop unsafe effects within authority. Verify approval using the owning workflow. |
| Timeout or duplicate send/write | Compare the action ID, retry, provider readback and any existing receipt. Keep the action paused while outcome is unclear. If an existing outcome or safe reuse cannot be verified, require an operator decision before a new action. |
| Voice clone, deepfake or urgent instruction | Confirm the underlying request with the person on a previously established channel. Look at the source and context. For payments or access changes, use the established independent approval procedure. |
| Privacy or cross-account leak | Establish which data crossed which boundary and whether it can still be accessed. Preserve redacted evidence, follow the authorized operator’s containment and notification process, and verify scope with a controlled fixture. |
| AI is unavailable or adds more work | Check whether the original task remains possible. Compare time including review and corrections against the baseline. Narrow the job, simplify it, or use the manual route if it serves people better. |

A useful incident handoff records the time, feature and account role, expected result, observed effect, evidence owner, containment state, one next check and who can authorize a change. A useful rollout check links the effect to its approval and proof, verifies normal and denied paths, and proves how an operator can stop or roll back the workflow.

## Business, household and public use

- For staffing and process decisions, examine tasks and workload by role. Ask what people gain or lose, who checks results, and how training and manual continuity will work. Avoid treating a forecast as an accomplished change.
- For private prompts, documents and models, trace who can access them, retention and training settings, rights or consent, and who can delete or export data. Verify the actual product and plan before advising.
- For public content, inspect authorship, disclosure and accessibility as they affect the intended audience and applicable requirements. Verify originals when truth or authority matters. An automated detector score alone cannot establish identity or authenticity.
