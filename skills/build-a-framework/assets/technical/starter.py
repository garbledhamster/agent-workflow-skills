"""A tiny host for a user-supplied decision-graph extension.

Contract: transform(graph) accepts and returns a graph dictionary without mutating
its input. It may add nodes or edges; graph IDs and references must stay valid.
"""
from copy import deepcopy


def run_extension(graph, extension):
    transform = getattr(extension, "transform", None)
    if not callable(transform):
        raise TypeError("extension must provide callable transform(graph)")
    original = deepcopy(graph)
    working = deepcopy(graph)
    result = transform(working)
    if working != original:
        raise ValueError("extension mutated its input")
    validate_graph(result)
    return result


def validate_graph(graph):
    if not isinstance(graph, dict) or not isinstance(graph.get("nodes"), list) or not isinstance(graph.get("edges"), list):
        raise ValueError("graph must contain nodes and edges arrays")
    ids = set()
    for node in graph["nodes"]:
        if not isinstance(node, dict) or not all(isinstance(node.get(k), str) and node[k].strip() for k in ("id", "label")):
            raise ValueError("node requires nonempty id and label")
        if node["id"] in ids:
            raise ValueError("duplicate node ID")
        if not isinstance(node.get("detail", ""), str):
            raise ValueError("node detail must be a string")
        ids.add(node["id"])
    for edge in graph["edges"]:
        if not isinstance(edge, dict) or not isinstance(edge.get("from"), str) or not isinstance(edge.get("to"), str) or edge["from"] not in ids or edge["to"] not in ids or not isinstance(edge.get("label", ""), str):
            raise ValueError("edge must reference nodes and have a string label")
    if not isinstance(graph.get("title", "Decision graph"), str):
        raise ValueError("title must be a string")
