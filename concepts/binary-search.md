# Binary Search

An efficient search algorithm that finds an element in a sorted array by repeatedly
halving the search space.

## How It Works

1. Start with the full sorted array.
2. Compare the target with the middle element.
3. If equal — found. If target is less — search left half. If greater — search right half.
4. Repeat until found or the range is empty.

## Complexity

| Case    | Time     | Space |
|---------|----------|-------|
| Best    | O(1)     | O(1)  |
| Average | O(log n) | O(1)  |
| Worst   | O(log n) | O(1)  |

## Prerequisite

The array **must be sorted** before binary search can be applied.

## Example (Python)

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
