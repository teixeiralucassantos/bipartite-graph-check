# bipartite-graph-check

Checking whether an undirected graph is bipartite, built entirely
from scratch via BFS-based two-coloring.

## Decisions worth knowing

- **Bipartite is equivalent to 2-colorable with no edge connecting
  two same-colored nodes** - this equivalence is exactly what the
  function tests directly, rather than attempting any other
  characterization (such as explicitly searching for an odd
  cycle, which would need separate logic).
- **Every node is visited as a potential start of a new connected
  component**, not just one arbitrary starting node - a
  disconnected graph can have multiple components, and a
  non-bipartite one hiding in a component unreachable from the
  first node checked would otherwise be missed entirely. This is
  exactly what `test_a_disconnected_graph_with_one_odd_component_is_not_bipartite`
  checks.
- **A same-color contradiction is detected the instant a neighbor
  is examined**, not after completing a full coloring attempt and
  checking it afterward - there's no value in continuing to color
  a graph already proven non-bipartite, so the function returns
  `False` immediately on the first contradiction found.

## Usage

```python
from bipartite_graph_check import is_bipartite

graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}  # a 4-cycle
is_bipartite(graph)  # True

triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
is_bipartite(triangle)  # False - odd cycles are never bipartite
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: an applicant/skill
assignment-graph scenario, even vs. odd cycles, a disconnected
graph with one bad component, degenerate cases, and 100 random
graphs matched against an exhaustive brute-force 2-coloring
search.

- `test_many_random_graphs_match_an_exhaustive_coloring_search` is
  the strongest available correctness check - confirming the
  early-contradiction BFS approach is exactly equivalent to
  genuine 2-colorability (verified by literally trying every
  possible 2-coloring), across many random graph shapes.

## Known limitations

- The graph is represented as a plain adjacency-list dict; there
  is no validation that the adjacency list is symmetric (i.e. that
  every edge `a -> b` has a corresponding `b -> a`), which a
  caller passing a directed-graph-style adjacency list by mistake
  would not be warned about.
- Node identifiers must be hashable (used as dict keys), which is
  the only requirement on the node type - any hashable value
  works, not just integers.
