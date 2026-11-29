---
name: where-are-we
description: Use when someone asks “where are we?” or wants to zoom out from the latest task and see the current point in the overall process, completed and remaining work, and the main goal.
---

# Where are we?

Give a concise, read-only project snapshot. Start from the outcome the user is pursuing across the conversation. Use their latest corrections, the maintained checklist, and the current project record where needed. Keep separate workstreams visible when a recently finished task supports a larger unfinished goal. Use the evidence already available. If records disagree or progress is unknown, say exactly what is uncertain.

Use these four parts in order:

1. **Where we are.** In one or two sentences, name the current stage or milestone, what brought the project here, and what must happen to reach the next stage. Include the owner if progress depends on someone else.
2. **Tasks completed.** List each completed task using `[done]` and a short, observable result. A draft, test, and approval can have different statuses.
3. **Tasks left.** List all remaining agreed work at the same level of detail, in dependency order. Use `[active]` for work underway, `[plan]` for upcoming work, and `[err]` for an actual failure or blocker. For an error, name what would clear it. For an ordinary pending review, name the reviewer and the decision due. Identify genuinely unknown status in the text instead of guessing a label.
4. **Main goal.** End with one sentence describing what the user ultimately wants to be able to do and how they will recognize success.

Use the four labels from `$checklist` literally. Keep one concise bullet per distinct task or milestone, grouping related details without dropping agreed work. If a section has no items, say so briefly. Answer an explicit status request immediately. For unsolicited progress updates, follow the user's requested cadence or the cadence in the installed Checklist skill. Use a percentage only if the project already has a meaningful measure. A status request by itself calls for a snapshot and does not start the remaining tasks.
