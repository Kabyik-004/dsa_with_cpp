# The Quiet Ladder
Topic: Backtracking
Difficulty: Medium

## Description

You are given `n` rows, each containing a set of lowercase letters. Choose exactly one letter from each row to form a string of length `n`. No two adjacent chosen letters may be the same.

Return the lexicographically smallest valid string. Return `-1` if no valid string exists.

## Input Format

The first line contains an integer `T`, the number of test cases.

For each test case:
- The first line contains `n`.
- The next `n` lines each contain one string. The string contains only lowercase letters.

## Output Format

Print one string per test case: the smallest valid string or `-1`.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- Each row contains at least one lowercase letter.
- Each row length is at most 8.
- Adjacent choices must have different letters.

## Examples

### Example 1

Input:
```text
1
3
ab
bc
ac
```

Output:
```text
aba
```

Choose `a` from the first row, `b` from the second, and `a` from the third.

### Example 2

Input:
```text
1
4
a
ab
ac
b
```

Output:
```text
abab
```

The adjacent letters in `abab` are all different.

### Example 3

Input:
```text
1
2
a
a
```

Output:
```text
-1
```

There is no way to select different adjacent letters.

## Approach

Sort or compare the choices in each row from `a` to `z`. Use backtracking and try a choice only if it differs from the previous choice. Remember whether each `(row, previous letter)` state can reach the end, and return the first complete choice found, which is the lexicographically smallest result.

Time complexity: O(n * 26 * R) per test case, where R is the maximum row length.

Space complexity: O(n * 27)
