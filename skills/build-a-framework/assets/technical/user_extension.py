"""Example user-owned extension; replace or adapt independently of the host."""
from copy import deepcopy


def transform(graph):
    result = deepcopy(graph)
    result["nodes"].append({"id": "review", "label": "Review the result", "detail": "Decide what to change next."})
    result["edges"].append({"from": "quick", "to": "review", "label": "after the test"})
    return result
