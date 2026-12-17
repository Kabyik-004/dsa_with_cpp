# The Groupwise XOR And
Topic: Bit manipulation
Difficulty: Hard

## Description
Given an array of `n` integers, split it into exactly `k` nonempty consecutive groups. The value of a group is the XOR of all its elements. Find the maximum possible bitwise AND of the `k` group XOR values.

## Input Format
The first line contains one integer `T`, the number of test cases.
Each test case has two lines: the first contains `n` and `k`, and the second contains `n` integers `a[1] ... a[n]`.

## Output Format
Print `T` lines. Each line contains one integer: the maximum possible AND for that test case.

## Constraints
- `1 <= T <= 5`
- `1 <= k <= n <= 100`
- `0 <= a[i] <= 1000000000`
- Every XOR and answer fits in a 32-bit signed integer.

## Examples
**Example 1**

Input:
```text
1
3 2
1 2 3
```

Output:
```text
3
```

The split `[1,2]` and `[3]` gives group XORs `3` and `3`, whose AND is `3`.

**Example 2**

Input:
```text
1
3 3
1 2 3
```

Output:
```text
0
```

Each group contains one element, so the AND of `1`, `2`, and `3` is `0`.

**Example 3**

Input:
```text
1
2 2
7 7
```

Output:
```text
7
```

The only split containing two nonempty groups is `[7]` and `[7]`.

## Approach
Build the prefix XOR array. Determine the answer from the highest bit to the lowest. For a candidate bit mask, test whether it is possible to split the array into exactly `k` groups such that every group XOR contains every bit set in the mask. Use dynamic programming over the number of groups and the ending index. Add a bit to the answer mask only when this feasibility test succeeds.

Time complexity: O(k * n^2 * 30)

Space complexity: O(k * n)
