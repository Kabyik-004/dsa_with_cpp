# The Strongest Window
Topic: Sliding window
Difficulty: Easy

## Description
You are given an array of integers and a positive window size `k`. For every group of exactly `k` adjacent elements, calculate the sum of that group. Print the largest sum found.

## Input Format
The first line contains one integer `t`, the number of test cases.

Each test case begins with two integers `n` and `k`. The next line contains `n` integers `a[1]`, `a[2]`, ..., `a[n]`.

## Output Format
For each test case, print exactly one integer: the maximum sum of `k` adjacent elements.

## Constraints
- `1 <= t <= 5`
- `1 <= n <= 8`
- `1 <= k <= n`
- `-100 <= a[i] <= 100`

## Examples
Example 1:
Input:
1
5 3
2 1 5 1 3

Output:
8

Explanation: The three-element sums are 8, 7, and 9. The maximum sum is 9.

Example 2:
Input:
1
6 2
4 -2 3 1 5 2

Output:
7

Explanation: Sliding the size-two window gives sums 2, 1, 4, 6, and 7.

Example 3:
Input:
1
4 4
-3 -1 -2 -4

Output:
-10

Explanation: There is only one size-four window, whose sum is -10.

## Approach
Compute the sum of the first `k` elements. Then move the window one position right: add the entering element and subtract the leaving element. Update the maximum after each possible window.

Time complexity: O(n) per test case
Space complexity: O(n) for the input array
