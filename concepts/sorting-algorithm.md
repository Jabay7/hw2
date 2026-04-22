# Sorting Algorithm

An algorithm that arranges elements of a list or array in a specific order (commonly
ascending or descending).

## Comparison-Based Algorithms

| Algorithm      | Best      | Average   | Worst     | Space  | Stable |
|----------------|-----------|-----------|-----------|--------|--------|
| Bubble Sort    | O(n)      | O(n²)     | O(n²)     | O(1)   | Yes    |
| Selection Sort | O(n²)     | O(n²)     | O(n²)     | O(1)   | No     |
| Insertion Sort | O(n)      | O(n²)     | O(n²)     | O(1)   | Yes    |
| Merge Sort     | O(n log n)| O(n log n)| O(n log n)| O(n)   | Yes    |
| Quick Sort     | O(n log n)| O(n log n)| O(n²)     | O(log n)| No    |
| Heap Sort      | O(n log n)| O(n log n)| O(n log n)| O(1)   | No     |
| Tim Sort       | O(n)      | O(n log n)| O(n log n)| O(n)   | Yes    |

## Non-Comparison Algorithms

For integers in a bounded range, beat the O(n log n) lower bound:
- **Counting Sort** — O(n + k) where k = range
- **Radix Sort** — O(nk) for k digit positions
- **Bucket Sort** — O(n) average for uniformly distributed data

## Stability

A **stable** sort preserves the relative order of equal elements.
Important when sorting by multiple keys.

## Python Built-in

Python uses **Timsort** (hybrid merge + insertion sort) for `list.sort()` and `sorted()`.
It is O(n log n) worst case and stable.
