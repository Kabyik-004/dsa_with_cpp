# The Recursive Target Finder
Topic: Recursion
Difficulty: Easy

## Description
Given an integer array and a target, find the first position of the target in the array. Use a recursive function to search the array from left to right. Array positions are 0-based. Print `-1` if the target is not present.

## Input Format
The first line contains an integer `T`, the number of test cases.

Each test case has two lines:
- The first line contains `n` and `target`, separated by a space.
- The second line contains `n` integers separated by spaces.

## Output Format
For each test case, print the 0-based index of the target's first occurrence, or `-1` if it does not occur.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 8`
- `-100 <= target <= 100`
- `-100 <= each array element <= 100`

## Examples

**Example 1**
Input:
```
1
5 7
2 7 1 7 3
```
Output:
```
1
```
The first occurrence of `7` is at index `1`.

**Example 2**
Input:
```
1
4 9
1 3 5 7
```
Output:
```
-1
```
The target `9` does not occur.

**Example 3**
Input:
```
1
6 -2
-2 0 -2 5 3 -2
```
Output:
```
0
```
The target first occurs at index `0`.

## Approach
Define a recursive function `find(arr, n, target, index)`. If `index == n`, return `-1`. Otherwise, if `arr[index] == target`, return `index`; else recursively call the function with `index + 1`.

Time complexity: O(n)

Space complexity: O(n)
