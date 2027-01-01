# From a bench question to a utility

The design advice here is a synthesis. The numbers in brackets refer to the [MRI guide](mri-architecture-reference.md#evidence-register). Keep historical observations distinct from decisions about new software.

## Start with the decision

Get one real sentence from the operator. “After I sign in, which entry starts this updater?” makes a better first release than “manage startup.” It tells you which user matters, what counts as an answer, and what an empty screen could hide. For an existing application, check its data path, permission boundaries and nearby screens before proposing a new one.

Draw the shortest useful path. **Symptom → scoped observation → interpretation → next check → verified result.** For an inspector, the result may simply be that the operator can find the source and see exactly what was covered. If the problem is already solved by a native view, consider opening that view with the relevant context. Build custom behavior where it saves a repeat lookup, preserves evidence or resolves ambiguity.

## Lessons worth carrying across

| Starting point in the research | Design judgment for a new tool | Failure worth simulating |
| --- | --- | --- |
| Launcher and guided runs [S1, S3, S5, S6] | Show a tool's availability and reason. Record outcomes by selected step. A missing optional tool need only block its dependents. | Launcher opens with a missing payload. One step succeeds before cancellation. |
| Startup Manager [S1 pp. 4–12] | Keep the source entry, the command and each referenced file distinct. Tie a change to the exact source. | Two entries share a name or file. A valid publisher appears beside unexpected arguments. |
| Boot Profiler [S2 pp. 3–15] | For long jobs, save useful observations incrementally and let viewers reopen a partial result. Mark timing gaps and incomplete coverage. | The writer stops early. Replay shows the last durable observation and the missing interval. |
| Temp Cleaner and live inspection [S1 pp. 3, 13, S4, S5] | Preview individual targets, counts and size. Recheck eligibility before an authorized change. Measure the outcome separately. | A file becomes locked or changes after selection. A completed command leaves the original symptom. |
| FACE and scan engines [S5–S7, S10–S11] | Report engine availability, definition freshness, attempted scope and findings separately. Require manual review where the evidence conflicts. | An engine skips a target or cannot load its definitions. A zero finding count covers only completed checks. |
| PC-Doctor [S5, S12, S16, S22] | Keep the launch path and the exact tests that ran. Distinguish a dependency failure from a hardware finding. | The suite requests fewer tests than the standalone tool. A licensing error prevents a test from starting. |
| FMOD [S6, S21] | Compare the intended set with per-item destination evidence. Retain conflicting messages and report unverified items explicitly. | A transfer reports completion with a skipped item. Check destination content against the agreed verification rule. |
| Environments [S3, S10–S12] | Record host, target installation, component architecture, user scope and relevant versions independently. | A launcher runs under emulation while a component fails. An offline installation has a different volume mapping. |

## Pick the smallest delivery form that fits

| Form | When it earns its keep | What belongs at the edge |
| --- | --- | --- |
| Script | One operator, a narrow question and a known machine. | Inputs, a plain report, bounded execution and a clear partial-result signal. Keep acquisition separate from formatting even in one file. |
| CLI | Repeatable use or another program needs the result. | Explicit scope arguments, documented exit behavior, machine-readable stdout, diagnostics on stderr, stable field names and no surprise prompts in batch mode. |
| Standalone app | A person needs to inspect, filter, compare or revisit findings. | Keep selection stable across refresh, show source details on demand, support cancellation, and preserve partial results and evidence export. |
| Suite | Several tools share the same target, case history or evidence. | Let the shell own navigation, case context, permissions prompts and report assembly. Each tool owns its source semantics, applicability, validation and verification. |

Choose the runtime around the working environment. In Python, a plain function can turn captured records into findings, with a small OS reader and a separate formatter. Keep the interpreter and dependency story explicit for a technician’s machine. In TypeScript, use a discriminated result type and validate data crossing a process boundary at runtime. Keep native access behind a narrow host operation. For an Electron project, make the renderer request a known operation with validated inputs. For other stacks preserve the same semantics using the host’s native mechanisms.

Share a small set of example inputs and expected results first. A single-language app can reuse a library directly. Across runtimes, exchange a versioned result document when needed. Add a long-lived service only if a real scheduling, isolation or privilege requirement warrants it. A second implementation should earn its maintenance cost.

## Worked design · What starts this updater?

**First slice.** A Python report reads the current user’s Run entries on installed Windows. It explicitly names the included source and any omissions. If the question spans users, inventory only the selected accessible profiles, with a coverage result per requested profile. Never silently treat the current user as everyone. Compare a disposable example against the underlying value and the matching subset in Autoruns [M1]. The proposed scope is narrower than the historical Startup List.

**Identity.** Use the installation, user identifier, registry view, key and value name to identify a registration. Keep raw command, arguments, resolved target when unambiguous, signer evidence, time and read status as observations. A registration may invoke a host that opens another file. Preserve ambiguity. Represent a failed source read even if it yielded no rows.

**Example observations** (invented fixture)

| Scope and source | Observation | Appropriate result |
| --- | --- | --- |
| User A, Run, Updater | Expected publisher, unusual target directory | Show both signals and inspect the source and actual target. |
| User B, Run, Updater | Different target, expected directory | Keep this as a second record even if the display name matches. |
| User C, Run | Access denied | Report partial coverage with the two readable items. |
| User A, next read | Command changed after selection | Mark the selected evidence stale. Require a new review before acting. |

**Same case in four forms.** The script prints the two entries and the coverage gap. A CLI can return the same entries and source states as JSON with documented exit codes (for example 0 complete, 2 partial, 1 unable to inspect). A desktop view keeps the two identities separate and exposes the command for the selected row. A suite adds the case ID and links related observations. Changing format should never change which observations qualify as available. A complete inventory can contain warnings. Keep findings distinct from collection success.

**If a change is requested later.** Keep it out of refresh and polling. Identify who may act, the exact target, anticipated impact, available recovery and what can be lost. Check the current source against the reviewed value at the point of action. Stop for a conflict. Use a conditional write where supported and disclose any remaining race. Request only the privilege needed. Record the attempt even on partial failure, then re-read the source and check the original symptom in the relevant session. Before retrying a timeout, check what actually changed. A backup of a registration can only help restore that registration. Recovery of a file requires separate, tested coverage.

**Evidence to return.** Name the supported sources, time window, omitted profiles and failed reads. Preview and redact paths, user identifiers and command arguments before sharing. Verify the fixture in every promised format, including a genuinely empty source, cancellation, access denial, changed target, and a successful operation with an unresolved symptom. Mark unexecuted checks as proposed.

## A second decision · When to combine tools

For a dropped Wi-Fi connection, show the selected adapter and interval, align presence changes with service observations and readable events, and expose gaps. An absent adapter changes the next check. A running service observed now leaves its earlier state open. If the existing monitor already collects this evidence, extend the adapter view first. A suite earns a shared timeline when several investigations reuse it. A one-off report can stop at a timestamped table. A DNS cache action needs a name-resolution symptom and a separate follow-up query [M3, M4].

For a build request, finish with one recommended shape, the evidence behind it, the smallest end-to-end case and the failure that would make it misleading. Match the depth to the question.
