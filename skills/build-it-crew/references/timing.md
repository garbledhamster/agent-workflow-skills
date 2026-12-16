# Timing and recovery

Inherit an explicit timing choice. Otherwise ask once: “Do you want a timed session or a regular session?” Offer regular, one shared timed budget, timed planning with regular execution, regular planning with timed execution, or separately timed phases. Custom budgets are allowed. A 15-minute pilot is an option, never an automatic default. Agree on the start, scope, review cutoff, expiry, stop condition and time reserved for verification, documentation and handoff. Start the relevant clock only after setup. Share its UTC deadlines with the crew; the Taskmaster is the single clock owner.

For a timed Roundtable, divide its agreed planning time into synchronized opening Blue, White, Red, Green, Yellow, Black and closing Blue. Red follows White and receives the smaller of 16 seconds or 8.5% of the total. Split the remainder respectively 13%, 18%, 21%, 13%, 19% and 16% among the other hats. Everyone stays on the same hat. Early finishers probe neglected angles and challenge peers within that hat. Longer hats may use flexible thirds for independent exploration, joint development and overlooked consequences. Preserve closing Blue inside the deadline.

At review cutoff, start no new tasks or retests. Use the reserve for reconciling verification already underway, documenting outcomes and handing off. A late fix always needs a named pending retest. At expiry, stop the timed assignment, release unfinished claims, identify owners and next steps, and mark unavailable checks and late fixes pending. Record actual elapsed time and the remaining work. Do not silently extend or restart. Separately authorized work outside the timed scope can continue. Clock status does not itself cancel a process, release a claim, send notifications or create background work: the coordinator must do and verify those actions. Clock expiry cannot override a higher-priority safety or authorization requirement.

## Python 3.9+ helper

Run from the skill folder, replacing the state path with a durable writable location owned by the build. Do not put secrets in the clock state. The state records timestamps and budgets, not claims or results. Preserve it in the handoff and use the same file on resume. Use one coordinator/writer; the helper does not lock out concurrent writers. Check the host UTC clock before starting and on recovery. A changed or incorrect system clock affects deadlines; resolve uncertainty conservatively and report it. The helper does not guarantee elapsed monotonic time across machine changes.

```text
python scripts/clock.py start /path/to/build-clock.json --mode shared --shared-seconds 900 --reserve-seconds 120
python scripts/clock.py status /path/to/build-clock.json
python scripts/clock.py begin-execution /path/to/build-clock.json
python scripts/clock.py hats 600
```

`start` creates the file exclusively and refuses an existing file so a retry cannot reset a deadline. `begin-execution` advances once; shared expiry stays unchanged. For separate budgets use `--mode separate` with either or both `--planning-seconds` and `--execution-seconds`. Omit a phase budget for regular timing in that phase. `--reserve-seconds` applies to a shared budget or timed execution; reserve planning review within the planning budget, including closing Blue. If planning expires before the transition, execution does not start automatically. For regular both phases use `--mode regular` with no budgets. Obtain status at every material checkpoint and before dispatch. `active`, `cutoff`, `expired` and `regular` describe the current phase. Transitions are explicit; inspect saved state and the original agreement after interruptions. A host shutdown does not pause deadlines.

The CLI uses UTC wall-clock time. Start the clock after setup, not when configuring the plan. Its atomic transition replacement reduces partial writes, but does not solve concurrent modifications or guarantee persistence after hardware failure. Preserve a verified backup in the authorized handoff when needed. Never create a new clock to evade an expired or missing deadline. If a state is missing, corrupt, conflicting, or the wall clock is unreliable, stop affected timed work and recover the agreed deadline from a trustworthy record; report uncertainty instead of manufacturing a fresh budget. A change to agreed timing requires the user's authorization.

## Without Python

Use a single coordinator and a durable shared record containing the agreed scope, UTC start, budget, review cutoff, expiry, phase, and owner. Calculate the same hat allocations above. On each checkpoint compare current UTC to those recorded deadlines and apply the same cutoff, expiry and handoff rules. Recover the original values after interruption; do not restart the clock. If the host cannot persist or reliably read UTC, report that limitation and keep timed execution pending until the deadline can be tracked reliably. This manual fallback depends on active participants and provides no automatic enforcement.
