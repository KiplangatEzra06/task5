# Breadth-First Search (BFS) and Depth-First Search (DFS)

These algorithms traverse all vertices reachable from a starting vertex in a
graph represented by an adjacency list.

## Breadth-First Search (BFS)

BFS explores the graph level by level. It uses a FIFO queue.

```text
BFS(graph, start):
    visited = {start}
    queue = [start]
    order = []

    while queue is not empty:
        vertex = remove front of queue
        append vertex to order

        for each neighbor of vertex:
            if neighbor is not in visited:
                add neighbor to visited
                add neighbor to back of queue

    return order
```

## Depth-First Search (DFS)

DFS follows one path as far as possible before backtracking. It uses a LIFO
stack.

```text
DFS(graph, start):
    visited = {start}
    stack = [start]
    order = []

    while stack is not empty:
        vertex = remove top of stack
        append vertex to order

        for each neighbor of vertex, in reverse adjacency-list order:
            if neighbor is not in visited:
                add neighbor to visited
                push neighbor onto stack

    return order
```

## Complexity

With an adjacency-list representation, both algorithms take **O(V + E)** time,
where **V** is the number of vertices and **E** is the number of edges. They
use **O(V)** additional space for the visited set and queue or stack.
