# Minimum Distinct Span

Topic: Hashing
Difficulty: Medium

## Description

Given an array, find the shortest contiguous segment that contains at least `K` distinct values.
Print `0` if no such segment exists.

## Input Format

The first line contains an integer `T`, the number of test cases.
Each test case has:
- A line containing two integers `N` and `K`.
- The next line contains `N` integers `A[i]`.

## Output Format

For each test case, print one integer on a separate line: the minimum segment length, or `0`.

## Constraints

- `1 <= T <= 5`
- `1 <= N <= 100`
- `1 <= K <= 100`
- `1 <= A[i] <= 10^9`

## Examples

**Example 1**
```
1
5 3
2 1 2 3 2
```
Output:
```
3
```

**Example 2**
```
1
6 4
1 2 1 3 4 3
```
Output:
```
4
```

**Example 3**
```
1
1 2
7
```
Output:
```
0
```

## Approach

Use a hash map to count values in a sliding window. Move the right end forward, then shrink the left end while the window still has at least `K` distinct values.

Time complexity: O(N) per test case.
Space complexity: O(N) per test case.
