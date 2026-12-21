# Illustrated procedures and recovery SOPs

Any seat can teach its own work. Use the task, reader, actual product version, starting state, authority, environment and visible success as inputs. Record unknowns and the person who can resolve them. The fictional [fair example](../assets/support/fair-checkin.html) is a local teaching fixture, not a customer's system or proof of a real upload.

## Everyday task: Common Procedure

Follow the user's usual entry path. Capture each needed state at a readable size, with enough of the full viewport to show navigation and opened controls. Redact sensitive pixels before placing the capture and keep its proportions. Use a close-up when it helps the reader identify a target. Give each target an unfilled outline and put its numbered badge along the inner edge where it leaves the control legible. Match every badge to selectable text that says what to do or notice, where to look and what changes. Use one page for each task when it fits, and continue the numbering if the task needs a second page.

Render and inspect every page at reading size; follow the route and check targets, badges and notes against the actual screens. Repeat the changed-state route. If capture or rendering is unavailable, provide usable text steps with expected results and mark the missing evidence and inspection open. Do not substitute a schematic for a customer capture or claim the walkthrough completed.

## Setup, rebuild and recovery: SOP

Record audience, starting state, authority, versions and dependencies. Give ordered actions, observed and expected results, stopping conditions, safe recovery and completion checks. Pair captures with the actual observed state. Record walker, date, environment, revision, evidence, outcome and untried steps. A written recovery path alone is documented, not tested. Stop at a failed prerequisite or unexpected destructive action; preserve evidence and name the owner and safe resumption condition.

### Reuse the procedure page

1. **Start** · Replace the reader, task, product revision, normal entry point and required access with the current details.
2. **Act** · Pair each numbered target with what to do, where to do it and what should change. Use a fresh redacted capture for the actual screen when available.
3. **Check or recover** · Record visible success, the first stop condition, and the approved retry or recovery step. Use the same target number for its note.
4. **Verify** · Record who walked the steps, on which revision, what they observed and which steps remain open. Leave any missing capture or untried recovery visible.

For setup or recovery, add the prerequisites and the evidence that the restored result works. When a menu or screen changes, recapture that state and repeat the affected steps. Use the [editable example manifest](../assets/support/fair-procedure.json) to see the captured states and numbered notes together.

## Method provenance and use

The [method provenance](../assets/support/method-provenance.json) records the original Common Procedure and Local SOP Writer sources behind this project's adaptation. The example's manifest, captures, rendered output and walkthrough notes live under `assets/support/`. The [package license](../LICENSE.md) covers the project's original examples and text. Recheck the source, rights, walkthrough and rendered pages before sharing revised material.

The packaged walkthrough and PDFs can be read directly. To regenerate the modified Alder Fair example with the [optional correction script](../assets/handoff/correct_example.py), supply an initial example directory, a new output directory, and `--renderer` with the path to an authorized local Common Procedure renderer. The capture step uses Playwright with Microsoft Edge.
