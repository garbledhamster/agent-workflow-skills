---
name: deep-thinking
description: Use when the user asks for Deep Thinking or wants one agent to examine a consequential question through several reasoning lenses.
---

# Deep Thinking

Run one inquiry in the current conversation. Each lens is a pass by the same agent. Keep evidence and reasoning attributable to that agent.

1. State the outcome, the settled constraints, and the uncertainty most likely to change the result. Load any method the user named, where available, and give it a concrete role in the inquiry.
2. Pick lenses with different questions. Strategy asks what outcome and tradeoffs matter. Architecture asks where the boundaries and relationships are. Engineering asks what would prove feasibility. Operations asks how someone will use, maintain, or recover the result. Add a specialist lens only if it changes the answer.
3. Work through the relevant reasoning directions. Frame the question, check evidence, surface reactions where they matter, consider alternatives, look for value, and test failure modes. Use the few directions the problem needs. Give uncertain claims an identifiable source or condition.
4. Challenge the leading answer with the strongest plausible alternative. Ask what evidence would distinguish them, make that check if possible, and revise the recommendation if it changes the result. Use Auto Grill for a longer self-interview when installed.
5. Deliver one synthesis with the finding, the evidence and tradeoffs that changed it, and the next action where useful. Mark any material decision the user owns.

The thinking directions draw on Edward de Bono's *Six Thinking Hats*. The original workflow also draws on Dan Roam's visual-thinking questions. Use those prompts when a picture or a missing dimension would clarify the case.
