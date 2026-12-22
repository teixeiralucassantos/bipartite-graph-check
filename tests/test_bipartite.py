import random
from itertools import product

from bipartite_graph_check import is_bipartite


def _brute_force(graph):
    nodes = list(graph.keys())
    n = len(nodes)
    index = {node: i for i, node in enumerate(nodes)}
    for colors in product([0, 1], repeat=n):
        if all(
            colors[index[node]] != colors[index[neighbor]]
            for node in nodes
            for neighbor in graph[node]
        ):
            return True
    return False


class TestIsBipartite:
    def test_an_even_cycle_is_bipartite(self):
        graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
        assert is_bipartite(graph) is True

    def test_an_odd_cycle_is_not_bipartite(self):
        graph = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        assert is_bipartite(graph) is False

    def test_a_disconnected_graph_with_one_odd_component_is_not_bipartite(self):
        """Every connected component must be checked independently
        - a disconnected graph can have a perfectly bipartite
        component alongside a non-bipartite one, and the overall
        answer must reflect the worst component, not just the one
        reachable from an arbitrary starting node."""
        graph = {0: [1], 1: [0], 2: [3, 4], 3: [2, 4], 4: [2, 3]}
        assert is_bipartite(graph) is False

    def test_an_empty_graph_is_vacuously_bipartite(self):
        assert is_bipartite({}) is True

    def test_a_single_isolated_node_is_bipartite(self):
        assert is_bipartite({0: []}) is True


class TestRandomStressAgainstBruteForce:
    def test_many_random_graphs_match_an_exhaustive_coloring_search(self):
        """The core correctness property: the BFS two-coloring
        result must match an independent brute-force search trying
        every possible 2-coloring - confirming the "contradiction
        detected as soon as found" logic is exactly equivalent to
        genuine 2-colorability, across many random graph shapes."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(1, 7)
            nodes = list(range(n))
            adjacency = {i: set() for i in nodes}
            for a in nodes:
                for b in nodes:
                    if a < b and rng.random() < 0.3:
                        adjacency[a].add(b)
                        adjacency[b].add(a)
            graph = {k: sorted(v) for k, v in adjacency.items()}
            assert is_bipartite(graph) == _brute_force(graph)
