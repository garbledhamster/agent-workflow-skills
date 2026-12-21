# Design decisions

Open when a choice changes how a site, app or process meets a customer job. Architecture recommends the smallest complete option the owner can sustain. Engineering checks the assumptions. Operations checks that the person who runs it can repeat the job and recover it. Strategy brings decisions with material cost, ownership, scope or risk to the person authorized to make them.

## Compare one customer job

1. Take the actor, starting point, desired result, costly failure and observable success from the confirmed brief. Write a sentence the operator can use to run the same job in every option. Record a requested technology as a candidate and record any requirement it must meet separately.
2. Follow an inherited system from the live entry point through state, outside services and deployment. Record the observed route and revision. Use the actual manifests, locks, supported versions, licenses, tests, runbooks and incidents. For a new system, check existing tools, services, support and team skills. List inaccessible evidence with the owner and check that can close it. A source checkout does not prove which revision serves the user.
3. Register materially different options for the same job. Compare process or configuration, a credible managed service, and keeping, repairing, extending, isolating or replacing relevant code. Use the strongest plausible alternatives, including plain code and an applicable framework when it can change the outcome. A rewrite needs a demonstrated blocker, a usable migration path and observed recovery where required.
4. Classify each material constraint as **supported**, **contradicted** or **unknown**, with traceable evidence. Record the requirement’s named owner and whether it is essential. A contradicted essential constraint excludes the option. An unknown essential condition keeps the option provisional with its evidence owner and a deciding check. Check device and input coverage, accessibility, connectivity, permissions, data location, reliability, integrations, budget, timing and support where they matter.
5. Walk the same edit through preparation, testing, publishing, observing, patching, restoring, export and eventual replacement. Compare editor and operator work, migration, service and license charges, support and exit. Quote one-time and recurring amounts with source and date where available. Keep unknown cost visible. Use compatible units and periods. Test the risky part on an authorized copy through [reversible trials](trial.md) when the evidence cannot settle the choice.
6. Record one preferred option and its closest viable alternative in the Decision Register. Explain the evidence, smallest safe reversal test, named test and decision owners, and remaining conditions. When one fact changes, revise the constraints and conclusions it affects. Preserve the prior decision and its reason. Record whether the decision owner has acted.

## Decide the boundaries separately

| Choice | Questions to settle |
| --- | --- |
| Client and rendering | Where does the person work, and which devices, inputs or offline paths matter? What happens in the browser, during a build, or on a server? |
| Language and framework | Can the team support the existing tools or plain code? What does the nearest framework improve on this same change? Compare maintenance and supported versions. |
| Codebase and boundaries | Who owns each module and what must release together? Add a service or repository when a demonstrated isolation, team or release need earns its operational cost. |
| State and data | Which records are authoritative? Who may write, how are edits reconciled, and what are the access, retention and export rules? |
| Exchanges and background work | Which contracts, permissions, retries, delays and failure owners exist? What does the customer see while waiting? |
| Runtime and release | What runs where and what ships together? Verify the environments, configuration, monitoring, update, stop authority and restoration. A runtime change can preserve the repository and framework. |

Keep one stable record per decision using existing project links. At minimum record its ID, job and success check, decision owner, evidence and revision, essential constraints, candidate dispositions, separate technical choices, lifetime work and cost, recommendation, strongest alternative, reversal condition and remaining check with owner. Link the tested observation or record the open proof explicitly.

Use one row like this for each competing option. Keep the same job and deciding observation across the rows. When a constraint changes, revisit the linked result and decision while preserving any evidence that still applies.

| Candidate | Same job and deciding observation | Essential constraint and evidence | Lifetime work, recovery and next check |
| --- | --- | --- | --- |
| [option] | [actor, action and expected result] | [supported, contradicted or unknown · source and revision] | [maintenance and cost · reversal condition · test owner] |

## Worked comparison · Hours page

Fictional setup. Priya, the site owner, wants the branch with extended hours to publish one approved schedule change, verify the reading and restore the old page if publication fails. The visitor can read the dates and hours on a phone and keyboard. Taylor edits; Morgan operates the host. Compare the same correction and same bad edit, including what happens if a publish action fails before the visitor sees the new page.

| Candidate | Evidence against the same edit | Essential disposition and work |
| --- | --- | --- |
| Configuration and plain HTML on the current static host | Taylor changed one field in the existing publisher. The preview at 320 px and keyboard read passed. Publishing a deliberately invalid input kept the previous hours. Morgan used the retained copy to reverse the good edit. | Supported in the sample. One content edit and the existing release and restore process. No new tool charge shown in this test. Verify the support contract and staff time with Morgan. |
| Managed publishing | Taylor completed the field edit and phone preview. Keyboard confirmation at publish and restoring the full exported page are unverified. The vendor quote covers subscription only. | Provisional. Morgan runs the publish confirmation and export/recovery checks and asks the provider for exit cost. |
| Astro on the same static host | Morgan produced a static staging export. Taylor's only editor has no build command and the proposed release path requires Taylor to run one. | Excluded with the current editing constraint for this proposal. A supported shared publisher would reopen it. Setup, dependency patching and migration workloads remain unknown. |
| Existing Next.js export | Morgan verified a staging export and keyboard preview. The current publisher works with it. The same failed-edit and restore checks passed as for the static page. | Supported in the sample. Carries the existing framework lifecycle. Verify owned build, update and recovery obligations before choosing it for other pages. |

**DEC-01.** Priya decides. Recommend the configuration or plain HTML edit on the existing host for one page because the sample checks cover the complete job with the existing roles. Keep the supported Next.js export as the closest alternative because the same edits work and the team already operates the build. Morgan reverses the recommendation if one approved schedule change must update 100 pages and the existing shared Next.js template demonstrably publishes a correct site-wide change, with one deliberate local exception preserved and one-step recovery. Change the editor's ability separately. Command-capable editing reopens Astro for evaluation and does not establish a reason to introduce it. With the original one-page job and successful flat edit, no further framework work is needed.

The browser renders static pages in this example. The schedule lives in the existing site publishing store with named editors. There are no new integrations or background work for this correction. The current host deploys and restores a versioned page. These are distinct decisions; a framework name alone establishes none of them.

## Worked comparison · Inherited booking runtime

Fictional setup. Morgan traces a booking from the public route and staff import to an authoritative reservations store and named integrations. The owner requires on-site authoritative records. The existing repository, application framework and published contracts are still plausible. Consider configuring the existing app against an on-site data service before changing its language or repository. Include ingress and export, access, logs, incident response, backups, dated restoration receipts and later writes in the evidence. Inspect dependency and licensing records. Exclude a managed runtime that cannot meet the required on-site data location. Keep retention or patch support provisional when evidence is missing.

**DEC-02.** Recommend retaining the codebase and rehearsing the on-site candidate. The alternative is a slower isolated on-site data service with an explicit supported interface. Priya owns the runtime decision. Morgan must secure a reachable incident and patch owner before cutover. Record who stops work when reconciliation differs. Engineering uses an authorized copy to verify old and new writer behavior, reconcile records, make and recover a later write, and exercise rollback. Operations checks monitoring, support paths and backup restore. If the incumbent application cannot satisfy the on-site constraint or safely recover a later write and the alternative can, reopen the choice. Leave traffic and customer data on the current authorized path until the owner acts and the deciding proof passes.

