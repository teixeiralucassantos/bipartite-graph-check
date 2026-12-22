"""Checking whether an undirected graph is bipartite, built from
scratch via two-coloring with BFS: a graph is bipartite exactly
when its nodes can be split into two groups with every edge
crossing between groups and none staying within one - which is
equivalent to successfully 2-coloring it so that no edge connects
two same-colored nodes, and that equivalence is what this function
directly tests."""

from __future__ import annotations

from collections import deque

__all__ = ["is_bipartite"]


def is_bipartite(graph: dict[int, list[int]]) -> bool:
    """Returns whether `graph` (an adjacency list mapping each
    node to its list of neighbors) is bipartite.

    Each connected component is colored independently via BFS,
    starting an arbitrary uncolored node at color 0 and alternating
    colors across every edge as the search expands. The moment an
    edge is found connecting two nodes already assigned the *same*
    color, the graph cannot be 2-colored and is therefore not
    bipartite - that contradiction is checked the instant a
    neighbor is examined, rather than after building a complete
    coloring and checking it, since there is no point continuing
    to color a graph already proven not bipartite.

    Every node is visited as a potential start of a new component,
    not just node 0, since a disconnected graph may have multiple
    components that must each be checked (a graph with an isolated
    odd cycle in a component unreachable from node 0 would
    otherwise be missed entirely).
    """
    color: dict[int, int] = {}

    for start in graph:
        if start in color:
            continue

        color[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False

    return True
