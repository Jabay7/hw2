# Binary Tree

A tree data structure where each node has at most two children, referred to as left and right.

## Node Structure

```
      10
     /  \
    5    15
   / \     \
  3   7    20
```

## Traversal Orders

- **In-order** (left, root, right) — produces sorted output for a BST
- **Pre-order** (root, left, right) — useful for copying the tree
- **Post-order** (left, right, root) — useful for deletion

## Special Forms

- **Binary Search Tree (BST)** — left < root < right at every node
- **Complete Binary Tree** — all levels filled except possibly the last
- **Perfect Binary Tree** — all leaves at same depth, all internal nodes have 2 children
- **AVL / Red-Black Tree** — self-balancing BSTs

## Height

For a balanced binary tree with *n* nodes, height ≈ O(log n).
For a degenerate (skewed) tree, height = O(n).
