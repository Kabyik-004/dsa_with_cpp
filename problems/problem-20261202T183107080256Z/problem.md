# The First Qualifying Score
Topic: Binary search
Difficulty: Easy

## Description
A student has scores in a list that is already sorted from lowest to highest. Given a passing score, find the index of the first score that is greater than or equal to the passing score.

If no score qualifies, output `-1`.

Indices are zero-based.

## Input Format
The first line contains one integer `T`, the number of cases.

Each case contains two lines:
- An integer `n`, followed by a line containing `n` sorted integers.
- One integer `target`, the passing score.

## Output Format
For each case, print one integer on its own line: the first qualifying index, or `-1`.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 8`
- `-100 <= scores[i] <= 100`
- `scores` is in nondecreasing order
- `-100 <= target <= 100`

## Examples
Example 1:

Input:
1
5
1 4 7 7 9
7

Output:
2

The first score at least `7` is at index `2`.

Example 2:

Input:
1
6
2 3 3 5 8 10
4

Output:
3

The scores at indices `0` through `2` are below `4`, so index `3` qualifies.

Example 3:

Input:
1
4
1 2 3 3
4

Output:
-1

No score is at least `4`.

## Approach
Search the sorted array with binary search. Keep the left and right bounds of the remaining range. If the middle score is at least `target`, remember this index and search the left half; otherwise search the right half.

Time complexity: O(log n) per case
Space complexity: O(1)
