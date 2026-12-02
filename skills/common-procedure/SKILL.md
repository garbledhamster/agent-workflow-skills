---
name: common-procedure
description: Build an illustrated PDF for someone using an existing product. Use when asked for a common procedure or a screen-aware walkthrough with numbered click targets. Setup, rebuild, and reset-from-scratch instructions belong to the SOP workflow.
---

# Common Procedure

Teach one observable task in a working product per page. Name the page for what the reader will accomplish. A common procedure covers everyday use. An SOP covers setting something up or reproducing a setup from scratch. Keep the two document types and their terminology separate.

## Work from the screen

1. Identify the starting state, audience, product version and visible sign of success. Walk the normal route or use verified captures of that route. Start at the menu, tab or picker that opens the screen. Include each required click in order and distinguish clicks from things the reader should look for.
2. Capture the entire application viewport at readable resolution, including navigation. Use the actual interface state for each step. When a menu, dialog or changed screen reveals a target, capture that state too. A close-up from the same capture can accompany the full view when a control is small. Use a clean example profile where appropriate. Remove sensitive details from the image pixels before embedding.
3. Aim for one task per page. A longer task may span pages at natural transitions. Carry the numbering forward and preserve enough full-screen context for the reader to locate each detail.
4. Enclose the whole target with a high-contrast unfilled outline. For a button with an icon and text, include both with breathing room. Use an oval for a wide control, a circle for a compact target, or a rectangle for a row or field. Place the number on the edge facing the middle of the screenshot. A target on the left gets a right-edge badge, a target on the right gets a left-edge badge, and a target near the middle gets a top-center badge. Let the badge straddle the outline with room around the numeral. Adjust the outline bounds so the badge clears the target text and the neighboring controls. Measure in original screenshot pixels and preserve the aspect ratio.
5. Put a matching numbered list beside or below the image. Write three short sentences per step when using the bundled renderer. Name the action and visible label, locate it relative to a stable screen landmark, and tell the reader what changes or what to look for. For an observation step, say what to read and how to interpret it. Keep each sentence useful. A short heading can sit above these sentences.
6. Export the PDF with selectable explanation text. Render every finished page and inspect it at reading size. Check every number against its target, follow the route from the first control to the stated result, and confirm that each badge touches its outline without hiding the control. Fix and re-render any crowded page.

## Render a page

Use the bundled [PDF renderer](scripts/render.py) for a full-view screenshot with numbered vector overlays. It requires Python, Pillow and ReportLab. From the skill folder, run `python scripts/render.py procedure.json output.pdf`. Use absolute paths for the JSON file and PDF if they are in a different folder. Choose a new path for the PDF unless you intend to replace the file at that path. Screenshot paths are relative to the JSON file unless absolute. Each page has a title and a screenshot. Supply one step per target in reading order. Coordinates are [left, top, right, bottom] in screenshot pixels. Choose `rectangle`, `ellipse` or `circle` (square bounds). Omit `edge` for automatic placement. A target whose midpoint is in the middle fifth of the screenshot gets a top-center badge. For other targets the badge goes on the inward-facing side. Inspect the result at reading size and adjust the bounds or specify the appropriate edge if the visual center differs. The default layout puts the list below the image. Set `layout` to `side` for tall screens. For complex states, use more pages or compose full views and faithful detail crops before annotating.

```json
{
  "product": "Example desktop app",
  "pages": [{
    "title": "Open the download queue",
    "image": "queue.png",
    "steps": [{
      "heading": "Open Downloads",
      "sentences": ["Click Downloads in the navigation bar.", "It sits beside Files at the top of the window.", "The queue shows the status of each request."],
      "box": [120, 110, 235, 146],
      "shape": "ellipse"
    }]
  }]
}
```
