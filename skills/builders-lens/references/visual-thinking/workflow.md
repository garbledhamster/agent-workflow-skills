---
name: visual-thinking
description: Recommend and build visuals that answer a reader's question. Use for diagram or flowchart selection, physical and logical architecture, visual explanations, or grilling before an illustrated handout, report, chart, map, or timeline.
---

# Visual Thinking

Help the requester choose a picture that lets the reader understand something, decide, or act. Apply this across subjects. Match the picture to the reader's question and the evidence available.

## Choose the view

1. Establish the reader, what they need to understand or do, and the smallest useful scope. Read relevant supplied material first. Work from choices already stated.
2. Choose **Mindset → Audience → View**. Mindset and Audience determine the starting menu. Rank those views for the actual question and the facts available. Infer obvious choices and state them briefly so the user can correct them. Use the person's responsibilities when a job title is absent.
3. Use the [approved menu](references/view-menu.md). Recommend the strongest view first and give up to two genuinely different alternatives when useful. Say what each would show and what its links, marks, positions, or sequence would mean. Give a reason to choose each. A companion view is useful when there are two different reader questions.
4. Read the matching worked reference before building. The index links **71 worked examples** and the [Letter atlas](assets/example-atlas.pdf). Use the layout, parts and meaning from the selected example. Substitute the current subject and facts. If a different view is a better fit, explain why and identify the closest reference.

| Mindset | Reader's question |
| --- | --- |
| Strategy | What direction should the strategy or business operations owner choose? Show the objective, investment or operating trade-offs, and the evidence that lets them continue, expand, adjust, or stop. For a flow, make those decisions the milestones. |
| Architecture | How does this connect to the reader's other systems, skills, people, or components? Show boundaries, dependencies and the specific things they exchange or control. |
| Engineering | How does the system make its choices or produce its result? Show the inputs, checks, criteria, branches and outcomes needed to design or verify that behavior. |
| Operations | How would the person who uses or operates this do their job? Start at their normal entry point and show what they see, do, hand off or recover, including where they need to act. |

When asked for several mindsets on one subject, keep the subject and relevant examples consistent. Write one reader question per mindset, place each example or step under the question it actually answers, then choose from the menu. A flow can serve any mindset. Its steps follow the business decision in Strategy, the exchange across boundaries in Architecture, the system's logic in Engineering, or the person's actions in Operations.

Audience starting points from Dan Roam · CEO **why**, visual equation. CMO **who or what**, portrait. CFO **how much**, chart. CSO **where**, map. COO **when**, timeline. CTO **how**, diagram or flowchart. Use these as lenses. The actual reader question controls the form.

A **physical architecture** view traces actual placement, parts and attachments. It often supports fault tracing. A **logical architecture** view explains interactions or behavior. Use a relationship diagram for dependencies and exchanges, or a flow for ordered behavior and decisions. Either view can zoom in on one part, such as wireless attachment versus authentication. Put operating checks, handoffs and recoveries in an operations view when the reader needs actions. A flowchart is useful for sequence and branching. Choose a network map for attachments, a timeline for change over time, a chart for comparable quantities, or another form when its visual marks better match the question.

## Grill and agree on the deliverable

When the user invokes `$visual-thinking` by name or skill tag, begin with a short alignment grill. A tag on its own, including as a reply to another workflow's approval question, starts Visual Thinking. Leave that approval question open until the user actually answers it.

Read back the subject, proposed reader and what the reader should be able to understand, decide or do. Recommend an agenda and working setup. Ask the user to confirm the alignment in chat and wait for their answer before starting substantive questions or creating visuals. Carry forward explicit choices. When the user explicitly asks to skip the interview, draw directly, or render an already agreed visual, use that brief and ask only about material missing information.

After alignment, ask only the unresolved questions whose answers can change the visual or document. Number the questions. Put your viable recommended answer on its own ➡️ line under every question. If you propose contents and need confirmation or facts in the same reply, list those asks as numbered questions with recommended answers too. Ask independent questions together and keep dependent questions for the next round. Investigate facts within authorized access before asking the user to supply them. Distinguish a real decision from missing evidence.

Recommend the strongest view and up to two genuinely different alternatives when useful. Explain what each would show and what its marks or connections mean. Ask which should be included. If two views answer different reader questions, recommend a companion and explain its purpose.

Before making a grilled deliverable, give the requester a short proposed contents list and get their confirmation. Include the actual proposed view or views, the scope of each, what its labels or relationships mean, the surrounding prose and key if needed, any assumptions, and the file or page constraints. Ask what should be included or left out when it affects usefulness. If a later answer changes what belongs in the document, update that list and confirm the affected portion. A request for a standalone picture needs a shorter readback. See [grilling and viability](references/grilling.md) for decision checks and examples.

## Build and check

Once the user confirms the contents, render each agreed view as a diagram, chart or map in the agreed format. Open the rendered views and show them or link to them directly in the reply. An interactive view can fulfill the agreement when the user chooses that format. If a required view cannot be rendered, state which view is missing and why before treating the deliverable as complete.

Use [drawing and document conventions](references/drawing.md) for the user's visual style, shape semantics, number placement and print layout. Use connected straight lines without arrowheads as the default when numbers, lanes or labels already make order clear. Add direction marks only if the reader needs them or requests a directional notation. Apply the requested format and available capability. A deterministic vector drawing works well for exact labels and geometry. Use an existing framework when the user asks for a coded interactive product.

Before delivery, check that the result answers the chosen reader question, connections and quantities match the evidence, and unknowns stay visible. Verify that every number maps to the intended note, labels and lines are readable, and the deliverable matches the agreed page or screen. Open the rendered output and check the requested device sizes where possible. Report actual verification limits.

