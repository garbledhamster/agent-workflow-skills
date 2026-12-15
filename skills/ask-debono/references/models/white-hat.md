# White Hat — Information

**Status:** Dormant model card. Not independently invocable.

## Function

Examine information available, information needed, source quality, contradictions, uncertainty, and how missing information could be obtained.

## Trigger

Use when claims are disputed, the decision depends on evidence, the user is guessing, options lack comparable data, a current fact may have changed, or the best result is a research plan rather than a decision.

## Core logic

White Hat thinking separates what is supported from what is merely being carried as true. It does not fabricate data or convert confidence into evidence.

Classify every material claim when useful:

- `KNOWN` — supported by credible evidence available in the case.
- `REPORTED` — supplied by a person or source but not independently verified here.
- `ESTIMATED` — a reasoned approximation with a method or range.
- `ASSUMED` — treated as true without adequate support.
- `UNKNOWN` — missing information that could affect the result.

## Questions

- What do we actually know, and how do we know it?
- Which source produced each claim, and how current is it?
- What is reported rather than verified?
- Which numbers are estimates, and what range is plausible?
- What assumption is carrying the recommendation?
- Is there contradictory evidence?
- What missing information would change the decision?
- Can it be obtained, from whom, at what cost, and by when?

## Application

1. Extract claims without evaluating their desirability.
2. Assign an information class to each material claim.
3. Note source quality, date, and contradictions when relevant.
4. Rank unknowns by decision impact, not curiosity.
5. Convert high-impact unknowns into an evidence-gathering task, experiment, or question.

## Output

```text
KNOWN:
REPORTED:
ESTIMATED:
ASSUMED:
UNKNOWN:
HOW TO FIND OUT:
```

## Limits

- White Hat neutrality is a direction, not proof that available data are unbiased or complete.
- Do not erase values, feelings, or risks by calling them “not facts”; move them to the appropriate hat.
- For unstable, high-stakes, technical, medical, legal, financial, or regulatory claims, verify current authoritative sources when possible.
- If verification cannot be done, preserve the uncertainty instead of filling the gap.

## Source status

- Available, needed, and obtainable information: [method note and sources](../methods/six-thinking-hats.md).
- Five information classes and ranking unknowns by decision impact: independent facilitation guidance.
