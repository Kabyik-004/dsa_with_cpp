# The Repeated Badge
Topic: Hashing
Difficulty: Easy

## Description
An office computer reads badge numbers in order. When a badge number has appeared before, record it as repeated. Find the first badge number that is read for the second or later time. Print `-1` if no badge is repeated.

## Input Format
The first line contains `T`, the number of test cases.
Each test case starts with an integer `N`, the number of badge numbers.
The next line contains `N` integers.

## Output Format
Print one integer per test case: the first repeated badge number, or `-1` if there is none.

## Constraints
- `1 <= T <= 5`
- `0 <= N <= 8`
- `-10^3 <= badge[i] <= 10^3`

## Examples
Example 1:
Input:
```
1
5
3 1 4 1 3
```
Output:
```
1
```
The first repeated number is `1`, because it appears again at position 4.

Example 2:
Input:
```
1
6
0 0 5 5 5 5
```
Output:
```
0
```
The number `0` is encountered twice before `5`.

Example 3:
Input:
```
1
1
7
```
Output:
```
-1
```
There is only one badge number, so no number is repeated.

## Approach
Use a hash set to remember badge numbers that have already been read. Scan the array from left to right. On each badge, return it immediately if it is already in the set; otherwise insert it.

Time complexity: O(N) average per test case
Space complexity: O(N)
