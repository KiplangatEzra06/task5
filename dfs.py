"""Depth-first search (DFS) for a graph."""


def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return vertices reachable from start in depth-first order."""
    visited = {start}
    stack = [start]
    order = []

    while stack:
        vertex = stack.pop()
        order.append(vertex)

        # Reverse neighbors so they are visited in their listed order.
        for neighbor in reversed(graph.get(vertex, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return order


if __name__ == "__main__":
    example_graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }

    print("DFS:", " -> ".join(dfs(example_graph, "A")))
