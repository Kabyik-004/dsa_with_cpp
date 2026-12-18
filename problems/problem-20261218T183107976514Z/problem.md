# The Sparse Window
Topic: Arrays
Difficulty: Medium

## Description
Given an array of integers and a number k, find the length of the longest contiguous subarray that contains at most k distinct values.

## Input Format
The first line contains one integer T, the number of test cases.
Each test case contains two lines:
- The first line contains n and k.
- The second line contains n integers a1, a2, ..., an.

## Output Format
Print T lines. Each line contains one integer: the longest subarray length for that test case.

## Constraints
- 1 <= T <= 5
- 1 <= n <= 200000
- 0 <= k <= n
- 1 <= ai <= 1000000000

## Examples
Example 1:
Input:
1
7 2
1 2 1 2 3 2 1

Output:
4

The subarray [1, 2, 1, 2] has 2 distinct values and length 4.

Example 2:
Input:
1
5 1
4 4 4 4 4

Output:
5

All values are 4, so the entire array qualifies.

Example 3:
Input:
1
4 0
5 6 7 8

Output:
0

No nonempty subarray may contain a value, so the longest subarray has length 0.

## Approach
Use a sliding window and track the frequency of values in the current window. Move the right end forward, then move the left end forward until the window has at most k distinct values. Update the maximum length after each valid right-end position.

Time complexity: O(n)
Space complexity: O(k)
