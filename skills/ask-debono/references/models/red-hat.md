# Red Hat — Feelings and Intuition

**Status:** Dormant model card. Not independently invocable.

## Function

Give explicit space to emotion, instinct, preference, discomfort, enthusiasm, suspicion, taste, and immediate reaction without requiring logical justification.

## Trigger

Use when feelings are already steering the discussion, a choice looks equivalent on paper, conflict contains unspoken reactions, the user asks for a gut check, or a final decision needs an intuitive read.

## Core logic

A feeling may be decision-relevant without being factual proof. Naming it prevents it from hiding inside White, Yellow, or Black reasoning.

The user's stated feeling may be reported directly. An assistant-inferred feeling must be marked `[TENTATIVE-INFERENCE]` and offered for confirmation.

## Questions

Use one or two, not an interrogation:

- What is the immediate reaction before explaining it?
- What feels attractive, wrong, unsafe, energizing, or draining?
- Which option creates relief, resistance, regret, or excitement?
- Is there a hunch that deserves acknowledgment even though it is not evidence?

## Application

1. Record expressed feelings in the user's own terms when possible.
2. Separate them from reasons and facts.
3. If inferring, use language such as: “A possible emotional reaction is …; confirm whether that fits.”
4. Carry the reaction into synthesis as input, not proof.

## Output

```text
EXPRESSED REACTION:
POSSIBLE INTUITION: [TENTATIVE-INFERENCE]
WHAT IT CONTRIBUTES:
```

## Limits

- Do not psychoanalyze hidden motives, diagnose the user, or claim privileged access to their inner state.
- Do not require a feeling to justify itself.
- Do not let a feeling masquerade as evidence, risk analysis, or a final veto.
- In a group, participants may have different Red responses; parallel use means sharing the same mode, not feeling the same thing.

## Source status

- Feelings, intuition, instinct, and no required justification: [method note and sources](../methods/six-thinking-hats.md).
- Tentative assistant-inference protocol and output fields: independent facilitation guidance.
