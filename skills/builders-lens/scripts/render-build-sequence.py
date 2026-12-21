"""Render a standalone Visual Thinking 18.3 milestone sequence."""

import argparse
import html
import json
import math
import sys
import textwrap
from pathlib import Path


def labels_for(data):
    if data.get("question_type", "sequence") != "sequence":
        raise ValueError("Choose a decision flow for branches or a relationship map for exchanges.")
    steps = data.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("Provide verified milestones in dependency order.")
    labels = []
    for step in steps:
        label = " ".join(step.get("label", "").split())
        if not label or len(label.split()) > 5:
            raise ValueError("Each milestone needs a label of one to five words.")
        labels.append(label)
    return steps, labels


def render_diagram(labels):
    width = max(480, len(labels) * 132 + 32)
    axis = 150
    spacing = (width - 32) / len(labels)
    output = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 286" '
        'role="img" aria-labelledby="diagram-title diagram-purpose">',
        '<title id="diagram-title">Build sequence</title>',
        '<desc id="diagram-purpose">Follow the milestones from left to right. '
        'The spacing represents order. Each number refers to a note below.</desc>',
        f'<line x1="25" y1="{axis}" x2="{width - 25}" y2="{axis}" class="rule"/>',
    ]
    for index, label in enumerate(labels, start=1):
        x = round(16 + spacing * (index - .5))
        above = index % 2 == 1
        end = axis - 30 if above else axis + 30
        lines = textwrap.wrap(label, width=15)
        line_height = 16
        y = end - 9 - line_height * (len(lines) - 1) if above else end + 18
        badge_x = x + 18
        badge_y = axis + 17 if above else axis - 17
        font_size = min(13, math.floor(95 / (0.62 * max(map(len, lines)))))
        spans = "".join(
            f'<tspan x="{x}" y="{y + offset * line_height}">{html.escape(line)}</tspan>'
            for offset, line in enumerate(lines)
        )
        output.extend([
            f'<line x1="{x}" y1="{axis}" x2="{x}" y2="{end}" class="rule"/>',
            f'<circle cx="{x}" cy="{axis}" r="4" class="dot"/>',
            f'<text x="{x}" y="{y}" class="milestone" font-size="{font_size}">{spans}</text>',
            f'<circle cx="{badge_x}" cy="{badge_y}" r="9.5" class="badge-circle"/>',
            f'<text x="{badge_x}" y="{badge_y}" class="badge">{index}</text>',
        ])
    return "\n".join(output + ["</svg>"])


def render_page(data):
    steps, labels = labels_for(data)
    title = html.escape(data.get("title", "").strip() or "Build sequence")
    question = html.escape(data.get("reader_question", "").strip()
                           or "What should be assembled or verified first?")
    notes = []
    for step, label in zip(steps, labels):
        action = step.get("action", "").strip() or "Unknown action."
        check = step.get("check", "").strip() or "Unknown completion check."
        notes.append(f"<li><strong>{html.escape(label)}</strong> "
                     f"{html.escape(action)} {html.escape(check)}</li>")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
@page {{ size: letter; margin: .65in; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; color: #172633; background: #f7f2e9; font: 1rem/1.5 system-ui, sans-serif; }}
main {{ width: min(100%, 54rem); margin-inline: auto; padding: clamp(1rem, 4vw, 3rem); }}
h1 {{ margin: 0; line-height: 1.12; }}
figure {{ margin: 1.5rem 0; }}
.diagram {{ overflow-x: auto; border: 1px solid #777; background: #faf5eb; }}
.diagram:focus-visible {{ outline: 2px solid #172633; outline-offset: 3px; }}
svg {{ display: block; width: 100%; min-width: 30rem; font-family: Consolas, monospace; }}
.rule {{ stroke: #172633; stroke-width: 1.6; }}
.dot, .milestone {{ fill: #172633; }}
.milestone, .badge {{ text-anchor: middle; }}
.badge-circle {{ fill: black; }}
.badge {{ fill: white; font-size: 11px; dominant-baseline: central; }}
figcaption {{ margin-top: .45rem; }}
ol {{ padding-left: 1.5rem; }}
li + li {{ margin-top: .65rem; }}
@media print {{
  body {{ background: white; }}
  main {{ padding: 0; }}
  .diagram {{ overflow: visible; }}
  svg {{ min-width: 0; }}
  figure, li {{ break-inside: avoid; }}
}}
</style>
</head>
<body>
<main>
<h1>{title}</h1>
<p>{question}</p>
<figure>
<div class="diagram" tabindex="0" role="region" aria-label="Timeline">
{render_diagram(labels)}
</div>
<figcaption>Read left to right. The spacing shows build order.</figcaption>
</figure>
<ol>
{chr(10).join(notes)}
</ol>
</main>
</body>
</html>
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        document = render_page(data)
        args.output.write_text(document, encoding="utf-8", newline="\n")
    except (OSError, TypeError, ValueError, AttributeError) as error:
        print(f"Build sequence: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

