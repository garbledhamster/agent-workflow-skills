# Exporting a decision graph

The optional standard-library helper turns a structured graph into three local files: editable Mermaid source (`graph.mmd`), a self-contained printable HTML report (`graph.html`), and a CSV table (`graph.csv`). The HTML is a text report of nodes and connections, not a rendered diagram. Use a Mermaid-compatible editor or renderer to edit and display the diagram. The helper needs Python 3.8 or later and no packages or network access.

## Input

Provide a UTF-8 JSON object (with or without a UTF-8 byte-order mark) with an optional string `title`, a `nodes` array, and an `edges` array. Each node has a unique nonempty string `id`, a nonempty string `label`, and an optional string `detail`. Each edge has `from` and `to` IDs matching existing nodes and an optional string `label`. The bundled `assets/technical/example-graph.json` is a complete example. IDs are used for connections; displayed labels need not be unique, and the HTML report shows IDs alongside connection labels. Extra properties are ignored. Strings are escaped for their output formats; CSV cells that could be interpreted as spreadsheet formulas are prefixed with an apostrophe.

From the skill directory, run:

```sh
python scripts/export_graph.py assets/technical/example-graph.json ./my-export
```

The destination is created if needed. All three filenames must be absent: the helper refuses to overwrite any of them. Pick a fresh directory for another run. Invalid JSON, duplicate IDs, dangling connections, and incorrectly typed fields produce an error rather than a partial export. If a write fails, the helper attempts to remove files it created during that run.

## Extension starter and worked example

`assets/technical/starter.py` is a small neutral host. An independently editable extension provides `transform(graph)`, returning a valid graph without mutating the graph passed in. `user_extension.py` demonstrates the contract by adding a review node and connection. It expects the included example graph's `quick` node. `check_compatibility.py` runs the extension, checks the input is unchanged, validates its output, and exercises missing, invalid, and mutating extensions. This is a lightweight contract example, not a plugin sandbox or a guarantee that arbitrary code is safe.

From the skill directory, the following creates an extended input and exports it. Both destinations must be new:

```sh
python assets/technical/check_compatibility.py ./extended.json
python scripts/export_graph.py ./extended.json ./extended-export
```

Run the checks without writing a file by omitting the optional output argument. An extension can be adapted separately, then checked against the host. The host executes Python code supplied by the extension, so only run extensions you trust.
