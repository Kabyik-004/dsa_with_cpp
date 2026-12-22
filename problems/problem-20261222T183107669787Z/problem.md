# The Stable Crew Board
Topic: Sorting
Difficulty: Medium

## Description

A crew has several members, each with a unique integer ID and an integer score. Build the crew board by sorting members in descending order of score. If two members have the same score, sort them by ascending ID. Return the 1-based position of a specified member on this board.

## Input Format

The first line contains an integer `T`, the number of test cases.

For each test case:
- The first line contains `n`.
- The next `n` lines each contain two integers `id` and `score`.
- The final line contains `target`, the ID of the member whose position is required.

## Output Format

Print one integer for each test case: the 1-based position of `target` on the crew board.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- `-10^9 <= score <= 10^9`
- `1 <= id <= 10^9`
- All IDs in a test case are distinct.
- `target` is present among the IDs.

## Examples

### Example 1

```text
Input:
1
4
101 80
55 95
203 80
42 95
55

Output:
2
```

The board is `[42, 55, 101, 203]`, so ID `55` is at position 2.

### Example 2

```text
Input:
1
3
300 4
10 -1
25 4
25

Output:
1
```

The score-4 members are ordered by ID, giving `[25, 300, 10]`.

### Example 3

```text
Input:
1
5
9 12
1 12
8 12
3 12
5 12
8

Output:
4
```

Every score is equal, so ascending ID order gives `[1, 3, 5, 8, 9]`.

## Approach

Store each member's ID and score in an array. Sort by descending score and, for equal scores, ascending ID. Scan the sorted array to find `target` and print its 1-based index.

Time complexity: O(n^2) per test case

Space complexity: O(n)
