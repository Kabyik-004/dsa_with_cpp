# The Sorted Seat
Topic: Binary search
Difficulty: Easy

## Description
Given a sorted integer array, find the index of the first occurrence of a target value. Return `-1` if the target is not present. Array indices are 0-based.

## Input Format
The first line contains one integer `T`, the number of test cases.
Each test case has two lines: the first line contains `n` and `target`, and the second line contains `n` integers.

## Output Format
Print one integer for each test case: the 0-based index of the first occurrence of `target`, or `-1`.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 8`
- `-100 <= target, array[i] <= 100`
- The array is sorted in nondecreasing order.

## Examples
Example 1
```text
Input:
1
6 7
2 4 7 7 7 9
Output:
2
```

Example 2
```text
Input:
1
5 -3
-5 -3 -3 1 8
Output:
1
```

Example 3
```text
Input:
1
4 6
1 2 3 4
Output:
-1
```

## Approach
Binary-search for the smallest index whose value is greater than or equal to `target`. If that position contains `target`, print it; otherwise print `-1`.

Time complexity: `O(log n)` per test case

Space complexity: `O(n)` for the array
