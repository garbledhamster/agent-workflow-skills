#!/usr/bin/env python3
"""Export a small decision graph to editable Mermaid, printable HTML and CSV."""
import argparse
import csv
import html
import io
import json
from pathlib import Path
import sys


def load_graph(path):
    with path.open(encoding="utf-8-sig") as source:
        data = json.load(source)
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list) or not isinstance(data.get("edges"), list):
        raise ValueError("input must be an object with nodes and edges arrays")
    title = data.get("title", "Decision graph")
    if not isinstance(title, str):
        raise ValueError("title must be a string")
    ids = set()
    for node in data["nodes"]:
        if not isinstance(node, dict) or not all(isinstance(node.get(k), str) and node[k].strip() for k in ("id", "label")):
            raise ValueError("each node needs nonempty string id and label")
        if node["id"] in ids:
            raise ValueError("node IDs must be unique")
        if not isinstance(node.get("detail", ""), str):
            raise ValueError("node detail must be a string")
        ids.add(node["id"])
    for edge in data["edges"]:
        if not isinstance(edge, dict) or not isinstance(edge.get("from"), str) or not isinstance(edge.get("to"), str) or edge["from"] not in ids or edge["to"] not in ids:
            raise ValueError("each edge must reference existing node IDs in from and to")
        if not isinstance(edge.get("label", ""), str):
            raise ValueError("edge label must be a string")
    return data, title


def mermaid_text(value):
    # Mermaid accepts HTML entities in quoted labels; encode delimiters and line breaks.
    return html.escape(value, quote=True).replace("|", "&#124;").replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br/>")


def render(data, title):
    ids = {node["id"]: f"n{i}" for i, node in enumerate(data["nodes"])}
    lines = ["flowchart TD"]
    for node in data["nodes"]:
        lines.append(f'    {ids[node["id"]]}["{mermaid_text(node["label"])}"]')
    for edge in data["edges"]:
        label = mermaid_text(edge.get("label", ""))
        arrow = f'-->|"{label}"|' if label else "-->"
        lines.append(f'    {ids[edge["from"]]} {arrow} {ids[edge["to"]]}')
    names = {node["id"]: node["label"] for node in data["nodes"]}
    esc = lambda s: html.escape(s, quote=True).replace("\n", "<br>\n")
    nodes = "\n".join(f'<tr><td>{esc(n["id"])}</td><td>{esc(n["label"])}</td><td>{esc(n.get("detail", ""))}</td></tr>' for n in data["nodes"])
    edges = "\n".join(f'<tr><td>{esc(names[e["from"]])} <small>(ID: {esc(e["from"])})</small></td><td>{esc(e.get("label", ""))}</td><td>{esc(names[e["to"]])} <small>(ID: {esc(e["to"])})</small></td></tr>' for e in data["edges"])
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}</title>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:65rem;margin:2rem auto;padding:0 1rem;color:#20242a}} table{{border-collapse:collapse;width:100%;margin-bottom:2rem}} th,td{{border:1px solid #aaa;padding:.5rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}} @media print{{body{{margin:0;max-width:none}}tr{{break-inside:avoid}}}}</style></head>
<body><h1>{esc(title)}</h1><h2>Nodes</h2><table><thead><tr><th>ID</th><th>Label</th><th>Detail</th></tr></thead><tbody>{nodes}</tbody></table><h2>Connections</h2><table><thead><tr><th>From</th><th>Decision or relationship</th><th>To</th></tr></thead><tbody>{edges}</tbody></table></body></html>\n'''
    def safe_cell(value):
        # Prevent common spreadsheet formula execution when opening the CSV.
        return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["record_type", "id_or_from", "label", "detail_or_to"])
    for n in data["nodes"]:
        writer.writerow(["node", *(safe_cell(v) for v in (n["id"], n["label"], n.get("detail", "")))])
    for e in data["edges"]:
        writer.writerow(["edge", *(safe_cell(v) for v in (e["from"], e.get("label", ""), e["to"]))])
    return {"graph.mmd": "\n".join(lines) + "\n", "graph.html": page, "graph.csv": output.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON graph")
    parser.add_argument("output_dir", type=Path, help="directory for three new files")
    args = parser.parse_args()
    try:
        graph, title = load_graph(args.input)
        outputs = render(graph, title)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        paths = [args.output_dir / name for name in outputs]
        if any(path.exists() for path in paths):
            raise FileExistsError("output already exists; choose an empty directory")
        created = []
        try:
            for path, content in zip(paths, outputs.values()):
                with path.open("x", encoding="utf-8", newline="") as dest:
                    created.append(path)
                    dest.write(content)
        except Exception:
            for path in created:
                path.unlink(missing_ok=True)
            raise
        for path in paths:
            print(path)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"export failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
