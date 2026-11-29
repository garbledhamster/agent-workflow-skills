# Inspect a software surface

Ask what the person wants to do and which screens belong in the review. For a single screen, set `maxRoutes` to 1 and use recipes for its menu, validation, focus or recovery states. For a journey, list the authorized screens and replay the actions from the normal entry. For a whole local app, omit `routes`, set the directory boundary and choose a route budget. List any additional routes or states the owner expects so a coverage gap stays visible.

## Run the print-desk example

The fixture opens offline, uses local system fonts, and includes its own artwork. The queue leads to a proof where an operator can check an edition size. An entry of 25 produces a real validation error. Correcting it to 4 confirms the edition size. Nothing is sent to a printer.

Use Node.js, Python 3, Playwright 1.49 or newer and an installed Chrome or Edge browser. From the skill directory, serve the fixture in one terminal.

```sh
python -m http.server 8765 --bind 127.0.0.1 --directory examples/software
```

Open `http://127.0.0.1:8765/index.html?design=before`. Use Tab, then Enter. On the proof screen try 25 and 4. In a second terminal run the same journey at both viewport sizes.

```sh
node scripts/inventory.cjs --channel msedge --entry "http://127.0.0.1:8765/index.html?design=before" --plan examples/software/plan.json --out inventory-before
node scripts/inventory.cjs --channel msedge --entry "http://127.0.0.1:8765/index.html" --plan examples/software/plan.json --out inventory-after
```

Use `--channel chrome` for Google Chrome or `--channel chromium` for Playwright's matching Chromium browser. The runner enables the Chromium sandbox and opens a fresh browser context for each route and recipe. Use an existing Playwright installation visible to the script or point `VISUAL_DESIGN_PLAYWRIGHT` at its module directory. For a disposable project with npm, `npm install --no-save --package-lock=false playwright` from the skill directory supplies the driver. An installed Chrome or Edge avoids a separate Chromium download. Stop the local server with Ctrl+C.

## Compare the treatments

The original 21-pixel-high “Continue” link leads to the print proof. Both treatments keep that destination, give it a visible name, and provide at least 48 pixels of target height. The full-width treatment gives the action more visual weight. The outlined treatment leaves more emphasis on the print. Open the second candidate at `index.html?design=outline`. All three treatments share the same proof screen.

| Original | Full-width action | Outlined action |
| --- | --- | --- |
| ![Original queue with Continue link](../examples/software/previews/before.png) | ![Full-width blue Open print proof action](../examples/software/previews/full-width.png) | ![Compact outlined Open print proof action](../examples/software/previews/outline.png) |

For an open brief, show the images in chat and ask which emphasis fits this queue. A candidate image records a proposal. Attach the user's choice and stated reason to the example only after they make that choice. If they delegate the queue change, choose within that screen and check that the proof still looks and works the same.

## Read the evidence

Open `inventory.md` and the matching images. The runner uses a 1280 × 800 pointer viewport and a 390 × 844 touch-enabled viewport, with reduced motion, a 1× pixel ratio and the same locale. The narrow view is desktop Chromium with touch emulation. Inspect a real phone if device behavior matters. Each PNG captures the current viewport. Scroll-dependent and below-fold states need additional inspection.

`inventory.json` records reached routes and states, replay steps, viewport, screenshots, grouped visible elements and sample target sizes. It includes computed type, color, spacing, border, focus and motion properties, local asset paths, an ARIA snapshot, visual review prompts, omitted elements and coverage gaps. Grouped roles and labels are presentation heuristics. Use the ARIA snapshot to check exposed names and roles. Inspect images to judge hierarchy, color use, responsive layout, and the fit of a proposed asset. The script's prompts are leads for review.

An interaction counts as reached when its normal-entry replay ends on the declared route and its marker is visible. Recipes can also assert text, a hidden error, and the focused control. The example's exploratory press-authorization marker has no reachable implementation. Its gap records the expected marker, replay and last visible screenshot. A failed observation on another app establishes only what this run could reach.

## Bring another app

Copy `examples/software/plan.json`. Set `pathPrefix` to the authorized directory, including its trailing slash. A `routes` list limits navigation to those exact paths, queries and fragments plus the entry itself. Relative references resolve against the entry URL. Use `$entry` in expectations to reuse the same plan across treatments.

Write a short sequence per hidden or interactive state. A `tab` step uses real sequential focus. `focusIs` checks where focus landed. `key` sends the named key to that control. `activate` clicks on desktop and taps in the narrow profile. `fill` enters a supplied string, and `hover` applies to pointer profiles. Every recipe starts over at the entry. A state must assert a visible selector and route. Optional `expect.text`, `expect.hidden`, and `expect.focus` test the specific outcome. Use `profiles: ["desktop"]` for a hover-only check. Keep expected missing states as exploratory probes. Failed required recipes and unreachable declared routes return exit code 2. Setup failures return 1. Each run requires a new output directory.

Use a disposable app with synthetic data. Rendered copy, accessibility names, selector strings, form recipes, local resource names and screenshots appear in the evidence. The runner loads same-origin GET resources under the directory boundary, blocks service workers, HTTP redirects, WebSockets and other request methods, and skips visible download and new-window links. Verify that loading the app and operating the chosen controls is appropriate for the copy under review. Recipes drive real controls and can change local app state.

Budgets are 1–32 routes, up to 24 recipes, 24 steps per recipe and 700 reviewed elements per view. The crawler follows visible anchors. Menus, in-page states, canvas content, shadow roots, iframes, dynamic lists, signed-in surfaces, API-backed writes, redirects and unmounted screens can require other authorized review methods. Record what remains open. The traversal covers a bounded local browser journey. It does not establish complete application coverage, assistive-technology compatibility or owner approval.
