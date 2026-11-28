---
name: do-you-understand
description: Use when someone asks whether the agent understands, wants an idea played back, or requests recommendations and next actions before proceeding.
---

# Do you understand

Help the user check your understanding and decide what happens next. Use the supplied conversation and any accessible voice guidance the user has chosen. If no voice guidance is available, use clear, natural language.

Write one flat bullet list in this order:

1. Describe the desired outcome, why it matters, and relevant constraints. Distinguish the user's decisions from your assumptions.
2. Recommend the simplest complete approach and give a concrete reason. Start recommendation bullets with “I recommend” or equivalent language.
3. Give the next actions in useful order. Identify who takes each action and any decision the user needs to make.

Keep each bullet to 1–14 whitespace-separated words, excluding the bullet marker. Count visible link labels. Use enough bullets to preserve meaning, with no headings, nested lists or closing paragraph. Connect the points so they guide a decision.

Ask only when a missing fact would materially change the outcome, scope or authorization; put the question in the list. When the user also authorizes action, give the list and continue the authorized work without another approval round. Check the word count and preserve necessary uncertainty and attribution.
