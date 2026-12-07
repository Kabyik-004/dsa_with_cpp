# One-Repair Mirror Check
Topic: Recursion
Difficulty: Medium

## Description
Given an integer array, determine whether it is possible to make the array a palindrome by removing at most one element. A palindrome reads the same from left to right and right to left. Print `YES` if it is possible and `NO` otherwise.

## Input Format
The first line contains an integer `T`, the number of test cases. For each test case, the first line contains `n`, the array length, and the next line contains `n` integers.

## Output Format
For each test case, print exactly `YES` or `NO` on its own line.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 2000`
- `-10^9 <= each array value <= 10^9`

## Examples
**Example 1**

Input:
```text
1
6
1 2 3 2 9 1
```
Output:
```text
YES
```
Removing `9` leaves the palindrome `1 2 3 2 1`.

**Example 2**

Input:
```text
1
4
1 2 3 4
```
Output:
```text
NO
```

**Example 3**

Input:
```text
1
4
1 2 2 1
```
Output:
```text
YES
```
No removal is needed.

## Approach
Recursively compare the values at the two ends of the current range. If they match, recurse inward. At the first mismatch, try removing either end; no more removals are allowed afterward. An empty or single-element range is a palindrome.

Time complexity: O(n) per test case.
Space complexity: O(n) recursion stack.
