---
name: engineering-proof
description: Use when asked for Engineering Proof, to reverse engineer an identifiable subject, or to give a detailed breakdown of how a system, application, feature, or code unit is built or works.
---

# Engineering Proof

Deliver a reference-first PDF and an editable Markdown framework for building a working system that performs the same core job. Scale the report from a small function to a whole system. Keep the three reference sections identifiable. A short note is enough when a section is inapplicable.

## Inspect and agree on coverage

1. Identify the subject, version or revision, environment, access, and what the reader needs to understand or rebuild. Start with the evidence available. Prefer read-only inspection and capture runtime behavior only when the action and environment are authorized. Keep the investigation and its files outside the target unless the requester specifies a destination.
2. Map the available screens, flows, and observable states. For a CLI or headless subject, map meaningful commands, inputs, outputs, and state transitions where available. Distinguish observed screens or behavior from diagrams or sequences derived from source.
3. Show the initial map **before** choosing which flows get detailed coverage. Grill the requester on what matters, using concrete options from the map and a reasoned recommendation. For example, ask whether the normal save flow, failure and retry, or both should get full walkthroughs. Use an already settled priority or an explicit delegation when given. Ask only about decisions that change coverage. Continue independent source work while a decision is open. When no relevant interface or observable flow applies, name that boundary and proceed.
4. Keep an evidence index with stable screen, component, dependency, and source IDs. Mark material claims as observed, inferred, unknown, or inapplicable. Name the evidence method, such as runtime observation, source, manifest, or documentation. A manifest supports what it declares. A runtime check supports what happened under the observed conditions. List a source or check that could resolve an important unknown. Remove credentials and private data from captures and deliverables.

## Write the three references, then the worked action

Open the PDF with the subject, version, and scope. Add linked contents when the report is long enough to benefit. Keep this order.

1. **Visual Proof.** Give a screen or interaction map and numbered SOP-style walkthroughs for the chosen coverage. Use real screenshots or observed outputs when available, with numbered callouts that explain the control, action, expected result where known, and actual resulting state. Include relevant failures and what remains inaccessible or untested. Label source-derived diagrams and describe their limits.
2. **Backend.** Itemize the architecture and project structure. Describe entry points, responsibilities, interfaces, data and state ownership, key transitions and rules, dependencies, relevant permission boundaries, and the paths or symbols that establish them. Include build or setup prerequisites where they affect the core job. Link to the editable framework for build order and verification.
3. **Distribution and Operations.** Explain build, packaging, delivery or deployment, installation, updates, runtime prerequisites, configuration, hosting, and external dependencies as applicable. Include each material dependency’s purpose and what happens when it fails. Explain recovery, backups, restore, rollback, or offline behavior when relevant and supported. Distinguish observed recovery from documented or source-derived recovery. Use cross-references for shared subjects such as a hosted database. Deliver useful verified information with open gaps and evidence that would resolve them.

After the references, trace a representative action from its input or trigger to its visible or observable result through the relevant code, data, and operational dependencies. Note where the trace stops. Link the worked action and both deliverables through the same evidence IDs. Use the shortest evidence index that makes the material claims checkable.

## Deliver the editable rebuild framework

Use `build-a-framework` when available. The [editable master](assets/rebuild-framework.md) preserves its core structure on hosts where that skill is unavailable. Explain the job, how to use the framework, the component contracts and relationships, an implementation sequence, and observable checks. Include a worked case and a reusable blank. Make the owner, inputs, outputs, failure behavior, and checks clear enough for a builder to use. Mark unavailable details and explicit design choices so the reader can build a same-job system without mistaking proposals for facts about the original.

## Verify the deliverables

Use the available PDF authoring workflow. Render and open the PDF and check reference order, navigation, page breaks, and the legibility of callouts and diagrams. Reopen the editable framework. Cross-check the worked case, identifiers, evidence status, and material claims between the files. Report scope and meaningful evidence limits with the two deliverables.
