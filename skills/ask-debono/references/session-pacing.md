# Facilitate a session

Keep the question, decision owner and limits visible. A facilitator can structure one person's thinking or coordinate a group. Describe who actually took part.

## Choose the clock once

Carry forward the agreed mode, scope, team, method choices and time on a resume or handoff. Ask only for missing choices. A duration already specifies timed mode. If the user chose timed but gave no duration, ask for the total. Agree on what the team should deliver before starting. Never start the clock while waiting for setup answers.

- **Regular.** Use no countdown. Continue while another answer could change the result. When a line closes, summarize what it settled, record the uncertainty that would reopen it and move on together.
- **Timed.** Use a real clock. Share one start, deadline and cutoffs with all participants. Reserve time for synthesis inside the agreed duration. Reuse the host's clock and any earlier cutoff. Keep the deadline on resume. If no reliable clock is available, say so and offer a regular discussion or an agreed human timekeeper. Never claim elapsed time from word or turn counts.

For a full timed discussion, the optional [schedule helper](../scripts/schedule.py) prints the planned boundaries and current phase using the system clock (Python 3.8+). Run it from the skill folder. For example, **only if the owner chose 15 minutes**, start once with `python scripts/schedule.py --seconds 900 --now`. Keep the returned UTC start. To check or resume, replace `START` with that exact value in `python scripts/schedule.py --seconds 900 --start START`. If a host already started the session, use its original start and duration instead of starting another clock. The helper prints a plan. The facilitator monitors the time, announces transitions and enforces the stop. It cannot wake, interrupt or dispatch anyone.

Without the helper, reserve the smaller of 16 seconds or 8.5% of total time for a brief reaction. Divide the remainder across the brief, evidence, options, benefits, risks and decision using 13%, 18%, 21%, 13%, 19% and 16% respectively. The example clock labels these slots Brief, Evidence, Pulse, Options, Benefits, Risks and Decision. Match slots to your agreed agenda. For a different sequence, use the host clock or a manual plan. For a focused pass, allocate the agreed time only to the chosen directions and a short close. If the window is too small for the requested participation, settle a narrower scope or a new duration before starting.

## Give the group room to think

Only the facilitator changes the shared focus. Use one shared question at a time. Collect independent first contributions before showing peers' answers when the channel supports it. If participants already saw other replies, disclose that limit. A rewrite cannot restore independence. Keep separate strategy reviews independent until each has produced its own result. A private first reply in a shared discussion covers only that one question.

For each longer phase, give participants this brief at the start. Let them choose their own next question. The thirds are flexible guides, never three compulsory interruptions.

| Time | What each participant does |
| --- | --- |
| First third | Explore independently. Identify a question that could change the outcome. |
| Middle third | Develop a promising idea with a peer. Work through a concrete example or combine two different perspectives. |
| Last third | Look for an overlooked person, constraint or consequence. Capture what changed and what remains open. |

Keep every contribution relevant to the current question. Keep the quick reaction brief and optional. Give people room to develop options without evaluating them. Consider the benefits before examining risks. Use a specific failure case to check the most promising proposal. Keep the final minutes available for a decision and handoff.

Let participants see the remaining time and recent contributions without interrupting productive work. When ideas repeat, change the angle. When an idea could alter the decision, go deeper. Apply a relevant method, skill or specialist perspective to the missing question. Distinguish a perspective you imagined from a specialist you actually consulted.

When the group stalls, check for connection trouble first. Silence leaves the person's status unknown. Respect a pass or a request for time. At a natural break, recap what the group has covered, give the remaining time if timed and ask one question that could change the result. Leave room for an answer. If every useful line closes early, ask before ending a timed session early. Avoid quotas and filler.

## Follow an interruption to the decision

Suppose someone says “We can't staff another shift” while the team is inventing options. Acknowledge the wording and speaker, save it for the risk review, and return to generating options. Preserve the planned discussion of benefits. During the risk review, retrieve the concern and check which options actually require another shift. At the decision, say which recommendation changed or which staffing assumption remains unresolved. Repeating the objection alone leaves the decision exposed.

A stop request, urgent safety concern or correction that invalidates current work needs immediate attention. Pause affected work and preserve the original contribution. Revisit every affected conclusion and vote with its author. Record missing responses and dissent. Never infer consent from silence. If a message spans a change of focus, preserve the original context and arrival time when available. Confirm unclear meaning without guessing.

## Close inside the budget

Report the recommendation, strongest alternative, evidence, unresolved points, dissent, next action and owner. Separate support for trying an idea from permission to implement or publish it. For timed work, report actual timing, interruptions and incomplete passes. Stop at expiry or cancellation, notify participants, and exclude late input from the timed result. Only the owner can authorize an extension. Never silently restart the clock.
