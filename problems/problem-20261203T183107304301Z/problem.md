# The Closest Relay Pair
Topic: Two pointers
Difficulty: Medium

## Description

You are given a sorted array of distinct integers. Each pair consists of two different elements, and its pair sum is the sum of the two elements.

For a target integer, find the pair whose sum is closest to the target. If several pairs have the same distance, choose the lexicographically smallest pair of 1-based indices.

## Input Format

The first line contains one integer `T`, the number of test cases.

Each test case starts with two integers `n` and `target`. The next line contains `n` distinct integers in nondecreasing order.

## Output Format

For each test case, print one line containing three integers: `i j sum`, where `i` and `j` are the 1-based indices of the chosen pair and `sum` is its pair sum.

## Constraints

- `1 <= T <= 5`
- `2 <= n <= 8`
- `-10^9 <= target, a[i] <= 10^9`
- The array elements are distinct and sorted in nondecreasing order.

## Examples

Example 1:
Input:
5 10
1 3 5 7 10

Output:
2 4 10

Example 2:
Input:
5 12
2 4 6 8 10

Output:
1 5 12

Example 3:
Input:
3 15
1 100 200

Output:
1 2 101

## Approach

Use an index `i` at the left end and `j` at the right end. If the current sum is below the target, move `i` right; otherwise, move `j` left. After each pair is considered, compare its absolute distance from the target and then compare index pairs lexicographically.

Time complexity: O(n)
Space complexity: O(1)
