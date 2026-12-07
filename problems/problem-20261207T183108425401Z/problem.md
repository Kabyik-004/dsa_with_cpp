# Separated Bell Flags
Topic: Backtracking
Difficulty: Easy

## Description
A row has `n` positions. A position may contain a flag (`1`) or be empty (`0`). Count arrangements that contain exactly `k` flags and do not have two flags in adjacent positions.

## Input Format
The first line contains one integer `t`, the number of cases.

Each case occupies one line containing two integers `n` and `k`.

## Output Format
Print one integer on each line: the number of valid arrangements for that case.

## Constraints
- `1 <= t <= 5`
- `1 <= n <= 8`
- `0 <= k <= n`

## Examples

**Example 1**
```text
Input:
1
5 2
Output:
6
```

**Example 2**
```text
Input:
1
6 3
Output:
4
```

**Example 3**
```text
Input:
1
1 0
Output:
1
```

## Approach
Try every position in order. At a position, first try leaving it empty, then try placing a flag if the position on the left is empty and enough flags remain. Count a completed arrangement when exactly `k` flags are used.

Time complexity: O(n * 2^n)

Space complexity: O(n)
