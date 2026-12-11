# The Orchard Depth Sum
Topic: Trees
Difficulty: Easy

## Description

Each test case describes a complete binary tree using level-order values. The integer `-1` means that no node exists at that position.

Return the sum of all values at the greatest depth that contains at least one node.

For example, in the tree `[10, 4, 15, 2, 7, -1, -1]`, the greatest depth with nodes is depth 2, and the sum is `2 + 7 = 9`.

## Input Format

The first line contains `T`, the number of test cases.

Each test case starts with `n`, the number of level-order positions. The next line contains `n` integers.

## Output Format

For each test case, print one integer: the sum at the deepest occupied depth.

## Constraints

- `1 <= T <= 5`
- `0 <= n <= 8`
- Node values are between `0` and `100`
- `-1` denotes an empty position

## Examples

Input:
```text
3
7
10 4 15 2 7 -1 -1
7
8 3 12 6 -1 -1 2
5
5 -1 9 -1 11
```

Output:
```text
9
8
11
```

Input:
```text
2
1
0
0
```

Output:
```text
0
0
```

## Approach

For each node position `i`, skip `-1`. Find its depth by repeatedly dividing `i + 1` by 2. Track the greatest depth and the sum of all values at that depth.

Time complexity: O(n)
Space complexity: O(n)
