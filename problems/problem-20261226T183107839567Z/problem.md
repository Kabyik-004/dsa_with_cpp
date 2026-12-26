# Prefix Sum Threshold
Topic: Prefix sums
Difficulty: Easy

## Description
For each test case, read an integer array and a threshold. Return the 1-based position of the first prefix whose sum is greater than or equal to the threshold. If no prefix reaches the threshold, return -1.

## Input Format
The first line contains one integer `T`, the number of test cases.
Each test case has two lines:
- one line containing an integer `n`
- the next line containing `n` integers followed by the threshold

The threshold is the final integer on the line.

## Output Format
Print one integer on a separate line for each test case.

## Constraints
- 1 <= T <= 5
- 1 <= n <= 8
- Each array value and threshold has absolute value at most 100

## Examples
### Example 1
Input:
1
5
1 2 3 4 5 7

Output:
4

The prefix sums are 1, 3, 6, and 10. The first prefix reaching 7 is position 4.

### Example 2
Input:
1
6
5 5 5 5 5 5 1

Output:
1

The first prefix already has sum 5, so position 1 is returned.

### Example 3
Input:
1
4
-2 1 3 1 4

Output:
-1

The prefix sums are -2, -1, 2, and 3, so no prefix reaches 4.

## Approach
Build a running sum while traversing the array. After adding the current value, compare the sum with the threshold. Return the current 1-based position on the first match; otherwise return -1.

Time complexity: O(n) per test case

Space complexity: O(1) extra
