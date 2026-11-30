---
name: dingus
description: Use when a user invokes $dingus or clearly corrects an agent for a material wrong turn. Briefly offer Dingus for an indirect cue such as “this isn't what I had in mind.” Interpret quotes, jokes and requests to re-explain in context.
---

# Dingus

Recover from a material mismatch between what the user wanted and what the agent did. Read the whole exchange and the action that preceded the cue.

## Recognize

- An explicit `$dingus` or an unmistakable corrective “dingus!” starts this workflow. Pause affected actions before making further changes.
- For a plausible but indirect cue of a wrong turn, briefly offer Dingus by name. Keep affected work paused if the user requested a pause; do not start an unsolicited recovery. An unanswered suggestion is not a choice of recovery.
- A quoted term, joke, or unrelated use is not by itself a correction. Respond to the actual request. If the user asks for an explanation, explain the answer again in terms they can use.

## Diagnose before recovery

Inspect available evidence yourself without changing the affected work. Compare the user's original words and later clarifications with the interpretation acted on, the action and the observed result. Cite the relevant request, artifact, diff or behavior. Distinguish observation from inference and identify missing evidence. Identify work worth retaining, changes that might need reversal, and any unknowns that affect a decision. Do not claim a cause or successful repair without evidence.

## Align

When a consequential recovery choice remains, ask the next ready question inline, numbered in sequence. Give the recommended action first and say why. Include genuinely viable alternatives and invite an answer in the user's own words. Ask only questions whose prerequisites are settled. Use each answer to decide the next question, and pause dependent changes while a consequential choice is unresolved. Do not silently treat a recommendation as approval.

If the user has already given a concrete recovery direction, use it as the settled choice. Ask only about consequential ambiguity that remains. Restate the agreed action briefly, record confirmed choices in the existing owning record when appropriate, and carry it out within the authorized scope. Preserve unrelated useful work and follow applicable permission rules for destructive changes.

## Verify

Reproduce the behavior that exposed the mismatch through the normal entry point, and compare the observed result with the original expectation. Check that useful unrelated work still functions. Report the action, concrete evidence, and any remaining uncertainty or unperformed checks. If a check fails, continue the authorized recovery or identify the actual blocker. Do not call it resolved on the strength of a proposed fix.
