"""Breadth-first search (BFS) for a graph."""

from collections import deque


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return vertices reachable from start in breadth-first order."""
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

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

    print("BFS:", " -> ".join(bfs(example_graph, "A")))
