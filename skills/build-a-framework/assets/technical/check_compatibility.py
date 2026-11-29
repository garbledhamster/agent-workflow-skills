"""Run: python check_compatibility.py [optional output JSON path]."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import starter
import user_extension


def main():
    graph = json.loads(Path(__file__).with_name("example-graph.json").read_text(encoding="utf-8"))
    before = deepcopy(graph)
    result = starter.run_extension(graph, user_extension)
    assert graph == before and any(n["id"] == "review" for n in result["nodes"])
    for bad in (SimpleNamespace(), SimpleNamespace(transform=lambda g: {"nodes": [], "edges": [{"from": "x", "to": "y"}]})):
        try:
            starter.run_extension(graph, bad)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("invalid extension was accepted")
    def mutate(g):
        g["nodes"].clear()
        return g
    try:
        starter.run_extension(graph, SimpleNamespace(transform=mutate))
    except ValueError:
        pass
    else:
        raise AssertionError("mutation was accepted")
    if len(sys.argv) > 2:
        raise SystemExit("usage: python check_compatibility.py [new-output.json]")
    if len(sys.argv) == 2:
        with Path(sys.argv[1]).open("x", encoding="utf-8") as output:
            json.dump(result, output, ensure_ascii=False, indent=2)
            output.write("\n")
    print("Compatibility checks passed: extension result, host input, invalid contracts, mutation.")


if __name__ == "__main__":
    main()
