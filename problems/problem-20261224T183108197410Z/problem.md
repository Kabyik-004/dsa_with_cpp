# The Budgeted Pair Count
Topic: Two pointers
Difficulty: Easy

## Description

Given an array sorted in nondecreasing order and an integer limit, count the pairs of distinct elements whose sum is at most the limit.

A pair is identified by two different positions, so equal values at different positions can form a pair.

## Input Format

The first line contains an integer `T`, the number of test cases.

Each test case has two lines:
- The first line contains `n` and `limit`.
- The second line contains `n` sorted integers.

If `n` is 0, the second line is empty.

## Output Format

Print one integer on a separate line for each test case: the number of pairs with sum at most `limit`.

## Constraints

- `1 <= T <= 5`
- `0 <= n <= 8`
- `-10^9 <= limit <= 10^9`
- `-10^9 <= a[i] <= 10^9`
- `a[0] <= a[1] <= ... <= a[n-1]`

## Examples

### Example 1

Input:
```
1
4 6
1 2 3 4
```

Output:
```
5
```

The valid pairs are `(1,2)`, `(1,3)`, `(1,4)`, `(2,3)`, and `(2,4)`.

### Example 2

Input:
```
1
4 3
1 1 1 2
```

Output:
```
6
```

The three pairs of two `1`s contribute 3, and each of the three `1`s pairs with `2` contributes 3 more.

### Example 3

Input:
```
1
4 3
-2 0 3 5
```

Output:
```
4
```

The valid pairs are `(-2,0)`, `(-2,3)`, `(-2,5)`, and `(0,3)`.

## Approach

Use one pointer at the start and one at the end of the array.
If the two pointed-to values sum to at most `limit`, every pair from the start through the end with the end value is valid, so add `right - left` and move the start pointer right.
Otherwise, move the end pointer left.

Time complexity: O(n) per test case
Space complexity: O(n)
