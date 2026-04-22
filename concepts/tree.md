# Tree

A hierarchical, non-linear data structure consisting of nodes connected by edges,
with a single root node and no cycles.

## Terminology

```
         root
          A
         / \
        B   C
       / \   \
      D   E   F
            leaf
```

- **Root** — the topmost node (no parent)
- **Leaf** — a node with no children
- **Height** — length of the longest path from root to leaf
- **Depth** — distance from root to a given node
- **Subtree** — a node and all its descendants

## Types of Trees

| Type             | Description                                     |
|------------------|-------------------------------------------------|
| Binary Tree      | Each node ≤ 2 children                          |
| Binary Search Tree | Ordered binary tree for fast search           |
| AVL / Red-Black  | Self-balancing BSTs                             |
| Heap             | Complete binary tree; parent ≤ children (min-heap) |
| Trie             | Prefix tree; used for string/autocomplete       |
| B-Tree           | Balanced multi-way tree; used in databases      |
| N-ary Tree       | Each node can have up to N children             |

## Traversals

- **DFS**: in-order, pre-order, post-order
- **BFS**: level-order traversal using a queue

## Applications

- File systems (directory tree)
- HTML/XML DOM
- Decision trees (ML)
- Compiler syntax trees (AST)
- Database indexes (B-trees)
