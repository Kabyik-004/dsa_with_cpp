# The Target Pair Ledger
Topic: Binary search trees
Difficulty: Medium

## Description
You are given a set of distinct integers. Insert them, in the given order, into an initially empty binary search tree. Then count the unordered pairs of distinct nodes whose values add to the target.

The BST insertion rule is standard: an integer smaller than a node is inserted in the left subtree, and an integer greater than a node is inserted in the right subtree.

## Input Format
The first line contains an integer `T`, the number of cases.

Each case begins with a line containing two integers `N` and `X`, the number of values and the target sum.

The next line contains `N` distinct integers.

## Output Format
For each case, print exactly one integer on a line: the number of unordered pairs.

## Constraints
- `1 <= T <= 5`
- `1 <= N <= 8`
- `-100 <= X <= 100`
- `-100 <= each value <= 100`
- All values within a case are distinct

## Examples
**Example 1**

Input:
```text
1
7 12
5 3 7 2 4 6 8
```

Output:
```text
2
```

The pairs are `(5, 7)` and `(4, 8)`.

**Example 2**

Input:
```text
1
6 7
1 2 3 4 5 6
```

Output:
```text
3
```

The pairs are `(1, 6)`, `(2, 5)`, and `(3, 4)`.

**Example 3**

Input:
```text
1
5 0
-4 -2 0 3 1
```

Output:
```text
0
```

No pair of distinct nodes has sum `0`.

## Approach
Perform an inorder traversal to obtain the keys in sorted order. Two pointers, one at the left end and one at the right end, can then count pairs whose sum is `X`. Move the left pointer right when the sum is too small, and the right pointer left when the sum is too large.

Time complexity: O(N^2) worst case and O(N log N) average for BST insertion, plus O(N) for traversal and pair counting.

Space complexity: O(N) for the BST and inorder array.
