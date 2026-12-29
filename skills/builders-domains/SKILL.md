---
name: builders-domains
description: Use when an idea needs a domain profile, comparison across fields, a specialist roster, or a reusable domain prompt.
---

# Builder’s Domains

Use this skill to explain what excellent work in a field looks like, apply that field to an idea, and identify evidence that can change the next decision. Keep the idea and its purpose steady while comparing fields. Scale the analysis to the decision.

## Six-part domain model

| Part | Question |
| --- | --- |
| Ideal | What useful result would excellent work in this field produce? |
| Principles | What reasons, assumptions, or values support that approach? |
| Disciplines | Which specialties contribute, and what does each change? |
| Standards | What criteria describe quality or readiness? |
| Judgment | How do experienced practitioners handle tradeoffs or disagreement? |
| Proofs | What observation or test would show whether the work meets its purpose? |

When someone asks about a field by itself, give a scoped six-part profile, one concrete example, and a credible disagreement when it would help explain the field. When they supply an idea, compare its current state with the field’s ideal and apply the constraints in the brief.

## Choose the work

Use `[A]` for domain analysis and `[E]` for specialist selection. The smallest useful scope is the default.

```text
[A] Find the fields that could change the decision.
    Apply their ideals to the idea and constraints.
    Compare the resulting choices and identify one next move and check.

[E] Select the smallest useful set of specialist roles.
```

For one field, compare viable choices within that field. For several fields, explain where their recommendations agree or conflict. Add supporting specialties only when they can change an important decision, provide a necessary proof, or cover a material risk.

## Meta-domain expert

Use `[E]` when expert selection could change a consequential decision or proof, when the user asks for experts, or when the work spans specialties that need different expertise for a consequential decision or proof. A multidisciplinary profile by itself does not require a roster.

1. State the decision, the domain’s useful ideal, and the unresolved risks.
2. Name the smallest set of roles that can change the decision or verify the work. Combine specialties when one qualified person can cover them.
3. For each role, give its responsibility, relevant experience, why that experience matters, and the result or proof it should produce. Prefer comparable work and demonstrated judgment over prestige or a generic years-of-experience threshold.
4. Label each role as **proposed role**, **verified candidate**, **simulated role**, or **confirmed assignment**. A verified candidate needs evidence of relevant experience. A confirmed assignment also needs authorization, availability, and acceptance. Attribute simulated contributions to the simulation.
5. Research actual people only when asked. Link public evidence of relevant work and state what each source verifies. Keep experience, availability, conflicts, and credentials open when they are unverified.

For `[E]` without `[A]`, state the decision, useful ideal, and unresolved risks briefly, then give the roster. Do not force the full six-part profile unless domain analysis was requested or needed to answer the decision.

## Run the analysis

Read the supplied brief and keep its purpose, audience, choices, constraints, resources, and unknowns visible. Do not replace a stated limit with a more convenient assumption.

For each relevant domain:

1. **Ideal.** Describe what people could do or experience if the idea worked well. Compare it with what exists now.
2. **Principles.** Explain why the approach fits the stated purpose and where credible practitioners could disagree.
3. **Disciplines.** Include only specialties that matter at this scale. For each, say what must be decided, what it depends on, how it could fail, and how to check it. Leave out work that does not affect the outcome.
4. **Standards.** Use the user’s targets where supplied. Otherwise label proposed criteria and keep thresholds open for agreement.
5. **Judgment.** Compare feasible options and tradeoffs. Name any constraint that changes the recommendation.
6. **Proofs.** Prioritize the assumption most likely to change the decision. Give an observable check, baseline or comparison when useful, pass condition, and remaining unknowns. If no threshold is agreed, label the pass condition as a proposal and say it needs agreement before testing. Separate reports, observations, calculations, simulations, and judgment.

If one missing fact could reverse the recommendation, show the choice for each plausible answer and the least costly check that distinguishes them. If an action depends on permission, people, budget, tools, or data access, identify who can verify it and what to do if it fails. Keep a planned check distinct from a test that was actually performed.

Return the smallest useful next move, what to defer, and what evidence would support continuing, changing course, or stopping. This skill supports analysis and recommendations. Building, live testing, contacting people, spending, publishing, and assigning work require the user’s authorization.

## Copyable domain prompts

Each preset is a standalone prompt with one input, `[PROMPT]`. Replace that input and preserve the stated limits.

- [Entrepreneurship](presets/entrepreneurship.md)
- [Web Development](presets/web-development.md)
- [Psychology](presets/psychology.md)

**Optional companion.** If it is installed, the public [Builder’s Domain Expert skill](https://github.com/garbledhamster/agent-workflow-skills/tree/main/skills/builders-domain-expert) can help with an idea that needs expert intake, a proof choice, a deliverable, and an agreed way of working. Builder’s Domains works by itself.

## Quick check

- The idea, purpose, and known constraints remain visible.
- The six parts answer the user’s actual question.
- The specialist roster is as small as the work allows.
- Role status and evidence are accurate.
- Planned, simulated, and observed results stay distinct.
- The recommendation names a useful check and what could change the call.
