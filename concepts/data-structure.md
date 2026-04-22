# Data Structure

A way of organizing and storing data so that it can be accessed and modified efficiently.

The right data structure for a problem can mean the difference between an O(n²) and
an O(n log n) solution. Choosing well requires understanding access patterns, memory
constraints, and operation frequency.

## Classification

### Linear
Elements arranged sequentially:
- Array, Linked List, Stack, Queue, Deque

### Non-Linear
Elements arranged hierarchically or arbitrarily:
- Tree, Graph, Heap

### Hash-Based
Key-value lookup via hashing:
- Hash Table, Hash Set

## Abstract Data Types vs Concrete Structures

An **Abstract Data Type (ADT)** defines behavior (what operations are supported).
A **data structure** is a concrete implementation of that ADT.

| ADT       | Possible Implementations  |
|-----------|---------------------------|
| List      | Array, Linked List         |
| Stack     | Array, Linked List         |
| Map       | Hash Table, BST            |
| Priority Queue | Binary Heap, Fibonacci Heap |
