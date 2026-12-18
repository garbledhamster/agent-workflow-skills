---
name: showcase
description: Use when creating a visual showcase, character sheet, layout study, or print-ready presentation of a subject or collection.
---

# Showcase

Turn the supplied subject and constraints into a visual composition. Character Showcase is the developed starting specialty; adapt the same decisions to other subjects. Keep personal and source assets private unless the user explicitly authorizes sharing.

## Start with what is known

Read the request and available context first. Carry forward existing images, sketches, decisions, dimensions, title, and purpose. Do not repeat intake. Identify what is approved, what remains open, and what you recommend. When visuals are available, show an actual rendered choice early; make it clear what is a faithful baseline and what is a proposal. If a requested creative decision is still open, ask at the point it matters. A proof is not approval.

Offer the level of help that fits: **guided** recommends and explains one decision at a time; **collaborative** explores alternatives with the user; **surprise** gives the agent creative latitude but still presents a proof for review. Teach terms in context with the visual atlas, not a vocabulary quiz.

Separate three decisions: **layout** (where items sit), **art style** (how the subject is depicted), and **page presentation** (colors, background, type and finish). A chosen layout does not approve an art style or presentation. Show relevant examples in [the atlas](assets/layout-atlas.pdf): each layout has five successive pages: wireframe, measured guide, labeled anatomy, populated sample, and clean template. Recipes in order: central-hero, radial, quadrant, editorial, contact-sheet, gallery, cinematic, technical, collage, custom. The fifth page in each set is a starting template, not final artwork. These are generic original examples; they do not represent the user's subject.

## Make and verify

For a character, establish an identity reference and lock its distinguishing traits; maintain a slot-by-slot asset manifest so a revision to one pose does not silently change the rest. Distinguish user-provided references, approved traits, and suggested additions. Generate or edit art only when requested and supported by available tools; request approval of substantive identity changes. A layout renderer cannot invent accurate new poses or expressions from a single image. Label placeholders and incomplete art plainly.

For a collection, record shared rules (identity, page size, palette, type, and output) separately from each item's variation (pose, expression, asset, layout, and exceptions). Reuse a chosen recipe, adapt slot geometry to the content, and add new recipes without replacing existing ones. Use contrast, grouping, scale, edges, overlap and negative space intentionally; check the focal point and eye path as well as craft and legibility. Offer an alternative with a different visual tactic where helpful.

Stop at the deliverable the user requested: prompt, generated artwork, or assembled page. Do not imply that a mockup is finished artwork. For a print page use [the renderer guide](references/renderer.md), inspect the rendered PDF or PNG at actual proportions, and review its JSON proof: page size, asset resolution, slot positions, margins and overlap pairs. Check title and art collisions, unintended clipping, identity, ordering, and visible details. Flag low-resolution source art and printer-specific safe areas rather than inventing print certification. Present the rendered proof and the remaining decision before treating the result as approved.

When art style is unresolved and generation is available, make small same-subject proof crops in two styles while keeping layout and identity constant. Explain the difference, show both, and save the selected reference and approved identity traits. If generation is unavailable, say so and use existing references; do not present a text description as a rendered choice. For page presentation, hold the chosen art and layout fixed, render two specs with different background, ink, and title settings, then show both. Save the chosen style fields. Render, check, and show each proof before asking for the next unresolved choice; carry decisions into the next spec.

A reusable collection can be recorded in a small manifest, alongside versioned specs and assets:

```yaml
collection: Field Notes
shared: {page: letter-portrait, layout: central-hero, identity_reference: refs/character.png, palette: warm-ink, title_font: Helvetica-Bold}
members:
  - id: explorer
    spec: members/explorer-v1.json
    approved_exceptions: [blue background]
  - id: maker
    spec: members/maker-v1.json
    approved_exceptions: []
```

Keep original member specs and assets; save revisions as new versions. Update shared rules only when the user approves their effect across the collection. The manifest is a human/agent working record, not input to the renderer.
