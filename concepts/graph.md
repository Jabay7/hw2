# Graph

A data structure consisting of a set of nodes (vertices) connected by edges, used
to model pairwise relationships between objects.

## Types

- **Directed (Digraph)** — edges have direction (A → B ≠ B → A)
- **Undirected** — edges are bidirectional
- **Weighted** — edges have numeric weights
- **Cyclic / Acyclic** — may or may not contain cycles
- **DAG** (Directed Acyclic Graph) — directed, no cycles; used for dependency graphs

## Representations

| Structure        | Space  | Edge check | Neighbors  |
|------------------|--------|------------|------------|
| Adjacency matrix | O(V²)  | O(1)       | O(V)       |
| Adjacency list   | O(V+E) | O(degree)  | O(degree)  |

## Common Algorithms

- **BFS** — shortest path in unweighted graphs
- **DFS** — cycle detection, topological sort, connected components
- **Dijkstra** — shortest path in weighted graphs (non-negative weights)
- **Bellman-Ford** — shortest path with negative weights
- **Kruskal / Prim** — minimum spanning tree

## Real-World Applications

Social networks, road maps, dependency resolution, web page ranking (PageRank).
