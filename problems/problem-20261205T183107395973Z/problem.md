# Prefix Beacon
Topic: Prefix sums
Difficulty: Easy

## Description

Given an array of positive integers, find the position of the earliest prefix whose sum is at least a target value. The position is 1-based. If no prefix reaches the target, output `-1`.

## Input Format

The first line contains an integer `T`, the number of test cases.

For each test case:
- One line contains two integers `N` and `K`: the number of elements and the target sum.
- The next line contains `N` integers `A[1] ... A[N]`.

## Output Format

Print `T` lines. Each line contains the first 1-based position whose prefix sum is at least `K`, or `-1` if every prefix sum is below `K`.

## Constraints

- `1 <= T <= 5`
- `1 <= N <= 8`
- `1 <= K <= 100`
- `1 <= A[i] <= 100`

## Examples

### Example 1

Input:
```
1
4 10
2 4 1 8
```

Output:
```
4
```

The prefix sums are `2, 6, 7, 15`, so position `4` first reaches `10`.

### Example 2

Input:
```
1
5 20
5 5 5 5 5
```

Output:
```
4
```

The first four prefix sums are `5, 10, 15, 20`, so position `4` reaches `20`.

### Example 3

Input:
```
1
3 25
8 8 8
```

Output:
```
-1
```

The final prefix sum is `24`, which is below `25`.

## Approach

Maintain `sum` as the sum of elements seen so far. For each position `i`, add `A[i]` to `sum`; if `sum >= K`, print `i` and stop. If the loop finishes without reaching `K`, print `-1`.

Time complexity: O(N) per test case
Space complexity: O(1) extra space
