---
name: visual-critique
description: Use when asked to critique or plan what people see in an interface or visual artifact, name why a design feels off, or check whether a built change fits the rendered site. Works as a standalone review or as a Roundtable lens.
---

# Visual Critique

Describe what the user sees, what should draw their attention, and what gets in their way. Be direct. Lead with the most consequential problems.

## Choose the focus

Use the request, artifact, audience, and stage to suggest the few categories that matter here. Say why in one line and start when the goal is clear. Ask one focused question if different readings would materially change what you examine. For a broad “what the heck am I looking at?”, start with the whole view and follow what looks wrong.

Use a short Roundtable-style pass by default. Look at the whole and its parts, walk through what the person needs to notice or do, challenge the result against nearby content and likely omissions, then identify the smallest check that could settle each important finding. Bring those perspectives together into one critique. As a Roundtable seat, suggest a focus during setup and follow the agreed agenda.

| Category | Look for |
| --- | --- |
| Visual hierarchy | Focal point, visual weight, relative scale, emphasis on the main action |
| Layout and composition | Regions, alignment, grouping, balance, reading order |
| Spacing and density | Margins, padding, gaps, whitespace, crowding |
| Viewport fit | What fits together before scrolling, clipping, overflow, reflow at other sizes |
| Typography and wording | Typeface, size, weight, line spacing, line length, headings, labels |
| Color and surfaces | Contrast, color cues, borders, backgrounds, shadows |
| Images and icons | Relevance, crop, scale, clarity of symbols and labels |
| Controls and feedback | Discoverability, focus, selected states, loading, error, success, motion |
| Consistency and character | Shared patterns, coherence across views, fit with the product |

## Check the work in context

- **Planning:** Turn the focus into questions for the first mockup or prototype. Ask what someone should see together, recognize, or be able to do.
- **Rendered work:** When accessible, enter as a user would and inspect the changed area in place. Compare its surroundings, neighboring steps, approved references, and shared styles or components. Check the screen sizes and states that matter. Use a screenshot to assess what it actually shows.
- **Delivery evidence:** Look for browser observations, captures, or recorded visual checks that match the route, size, and state. Say what you inspected, what existing evidence establishes, and what remains unverified. Code, passing builds, and standalone component previews each leave the integrated visual result unverified. Use attributable evidence for claims about who or what generated the work or whether someone reviewed it.

For each material issue, give its location, visible evidence, the design term in plain language, and the user consequence. Suggest a change or next check when it can move the work forward.

**Example.** “On the phone catalog, the large purple membership panel pushes the gear list below the first view and its link clips at the right edge. That’s viewport fit and hierarchy: shoppers lose sight of the catalog action they came for. Check both the panel and first product at the phone width after resizing it.”
