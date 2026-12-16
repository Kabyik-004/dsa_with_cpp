# The Ladder Rung Ledger
Topic: Dynamic programming
Difficulty: Easy

## Description
A ladder has `n` rungs, numbered 1 through `n`. Starting on the ground, count the ways to reach rung `n` by taking steps of 1 or 2 rungs at a time.

## Input Format
The first line contains an integer `T`, the number of test cases.
Each of the next `T` lines contains one integer `n`.

## Output Format
For each test case, print one integer: the number of ways to reach rung `n`.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 30`

## Examples
Example 1:
Input:
```
1
1
```
Output:
```
1
```

Example 2:
Input:
```
1
3
```
Output:
```
3
```
The ways are `1+1+1`, `1+2`, and `2+1`.

Example 3:
Input:
```
1
5
```
Output:
```
8
```

## Approach
Let `dp[i]` be the number of ways to reach rung `i`. Initialize `dp[0] = 1` and `dp[1] = 1`. For each `i` from 2 to `n`, set `dp[i] = dp[i-1] + dp[i-2]`.

Time complexity: O(n) per test case
Space complexity: O(n)
