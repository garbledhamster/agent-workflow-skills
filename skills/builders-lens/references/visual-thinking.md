# Visual Thinking

Use this reference when a seat must explain a choice, system, behavior or procedure visually. The seat owns facts for its subject. The verified local [authoring snapshot](visual-thinking/inventory.json) supplies the selection and drawing method.

## Agree on what the reader needs

1. Identify the reader, their question, the evidence, the intended use and the format. When several mindsets share a subject, write one question for each first. Sort examples by what they answer, even when the material arrives in a different order. Strategy asks which direction the business should choose. Architecture asks what parts exchange or depend on. Engineering asks how the system decides or makes the result. Operations asks what the person sees and does. Support may use any of these under the reader’s actual job, such as an Operations recovery view.
2. Use **Mindset → Audience → View**. Read the [approved menu](visual-thinking/references/view-menu.md), then open just the selected worked reference. Rank by question and evidence. Recommend the strongest view and up to two genuinely different alternatives. Explain what the positions, marks, connectors or sequence would mean. Add a companion only when the other view answers a distinct question.
3. Follow the snapshot’s [alignment and document agreement](visual-thinking/workflow.md#grill-and-agree-on-the-deliverable) and [grilling examples](visual-thinking/references/grilling.md). For an illustrated deliverable developed by questioning, confirm the contents before drawing. Include reader and intended use, each view and its scope, labels and marks, matching notes, relevant assumptions, exclusions, medium and size. Reuse confirmed choices. Reconfirm just the part changed by a later answer. An explicit request to draw an already agreed brief can move straight to rendering. A Visual Thinking tag starts its own alignment and leaves any unrelated approval pending.

For example, if a returns team supplies a cashier journey, a pilot expansion decision, a record exchange and an eligibility rule in that order, use four different questions. Ask what the business owner needs to see before expansion, which parts exchange return records, how the service evaluates eligibility, and what the cashier does when return processing fails. A workflow form can serve any of the four when its contents answer that question.

## Construct and verify the chosen view

1. Find the view ID and treatment, then read the construction rule, numbering and worked SVG in the snapshot. Use [the inventory](visual-thinking/inventory.json) for the structured record and numbered part meanings. Search by ID and treatment, then read only that entry. The worked SVG is the construction sketch. The scheme fixes the meanings of lines, grouping, scale and note placement. Replace illustrative names, values, timings, relationships and counts with facts for the current brief. Check each new mark against its meaning and evidence. Keep unsupported relationships and quantities visibly unknown.
2. Apply [drawing conventions](visual-thinking/references/drawing.md). Number each diagram from 1 with small black badges and nearby notes. Use up to five words per shape. Give connectors the intended endpoints and meaning. Use straight arrowless links when labels or order carry direction. For a decision, place each outcome on its marked branch. When conditions or actors are unknown, show the gap where it matters and retain confirmed parts. The Letter atlas uses 8.5 × 11 inches and 7 pt Consolas. Use verified size and reflow or zoom for screen use.
3. Open the output in its agreed medium. Trace each connector, compare each number to its note, check labels, spacing, quantities, fit and legibility, then supply the rendered view and its matching notes. Provide meaningful text alongside it. If a required renderer or asset is missing, give the usable text and identify the missing view, reason and next check. Keep rendering unverified until it can be observed.

The [worked 12.2 reference](visual-thinking/references/architecture.md#122--cto--logical-architecture) has two treatments. Choose the relationship map when the reader needs dependencies or exchanges among parts. Use the decision flow when a conditional interaction determines what happens next. Internal choices that the reader needs to design or verify belong under the Engineering question. A separate hands-on recovery question can use Operations 24.3.

## 18.3 · Build sequence

Use when the reader needs to know what must be assembled or verified first. The [stock sketch](visual-thinking/assets/examples/18-3.svg) uses one horizontal line, numbered milestones from left to right and alternating labels. The spacing represents order. Add a time axis only when the brief requires an elapsed time or date scale. A branch, concurrent relationship or data exchange changes the view.

For each milestone supply the short label, prerequisite or action and observable check. Continue only where the plan grants authority and prerequisites are satisfied. If a check or dependency is unknown, leave it visible in the note with an owner or next verification. Use the number of markers the actual sequence needs. If the steps change, redraw only the affected parts and recheck that every number, note and order still matches.

- [Hours page](../assets/build-sequence/hours.html) uses the hours decision, page edit, phone check and owner handback. [Editable inputs](../assets/build-sequence/hours.json).
- [Room booking](../assets/build-sequence/booking.html) uses the overlap rule, shared writer guard, competing requests and conflict recovery. [Editable inputs](../assets/build-sequence/booking.json).

Open the [optional Python renderer](../scripts/render-build-sequence.py) when the agreed output is a standalone HTML milestone timeline. Copy an editable input and give each entry a label, action and check. Invoke `python scripts/render-build-sequence.py input.json output.html` from the skill directory or use absolute paths to the script and files. Python is optional. Draw the same structure using an available renderer for a different medium or when Python is absent.

## Source and verification limits

The 72 worked drawings and the PDF atlas come from the Builder’s Lens project owner’s Visual Thinking build for the fictional Maple Street Repair Fair. The original selection workflow, view menus and diagram constructions have their own worked examples. The six audience-to-picture starting points credit Dan Roam’s [Draw to Win](https://www.penguinrandomhouse.com/books/535717/draw-to-win-by-dan-roam/).

The snapshot is versioned from the maintained Visual Thinking source. The inventory records source and snapshot hashes and the [package license](../LICENSE.md) records attribution and the atlas font terms. Maintain the source once and regenerate the snapshot outside the installed skill. Recheck source drift, rights for new files, rendered samples and both independent entrypoints after a refresh.

The public snapshot corrects view 14.3. Use the event-page map as the control and the embedded email map as the variant. Part numbers, outcomes and reading order stay the same. The inventory carries the original source hashes and the corrected snapshot hashes.

