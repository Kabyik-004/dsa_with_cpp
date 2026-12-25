# The Vendor Shelf
Topic: Sliding window
Difficulty: Medium

## Description
A shelf contains one row of labeled products. Given an array of product labels and an integer `k`, find the longest contiguous section of the shelf that contains no more than `k` distinct labels.

Return the length of that section.

## Input Format
The first line contains `t`, the number of test cases.
Each test case begins with a line containing two integers `n` and `k`.
The next line contains `n` integers `a[0], a[1], ..., a[n-1]`.

## Output Format
Print exactly `t` lines. On line `i`, print one integer: the longest section length for test case `i`.

## Constraints
- `1 <= t <= 5`
- `1 <= n <= 8`
- `1 <= k <= n`
- `-10^9 <= a[i] <= 10^9`

## Examples

### Example 1
Input:
```
1
6 2
1 2 1 2 3 1
```
Output:
```
4
```
The section `1 2 1 2` has two distinct labels and length 4. No longer section has at most two distinct labels.

### Example 2
Input:
```
1
5 1
4 4 3 4 4
```
Output:
```
2
```
The section `4 4` appears twice and is the longest section using only one distinct label.

### Example 3
Input:
```
1
7 3
3 1 3 2 2 1 4
```
Output:
```
6
```
The first six values use exactly three distinct labels.

## Approach
Move a right index across the array and count labels in the current window. If the window has more than `k` distinct labels, move the left index until it is valid. Update the maximum valid length after every move of the right index.

Time complexity: O(n)
Space complexity: O(k)
