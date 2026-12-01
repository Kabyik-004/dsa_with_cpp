# Neighboring Shelf Gap
Topic: Sorting
Difficulty: Easy

## Description

A librarian has `n` bookshelves. Given their integer heights, sort the heights in
nondecreasing order and find the sum of the absolute gaps between neighboring
heights.

## Input Format

The first line contains an integer `T`, the number of test cases.
Each test case starts with `n`, followed by `n` integer heights on the same line.

## Output Format

Print one integer for each test case on a separate line.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- `-100 <= height <= 100`

## Examples

### Example 1

Input:
```text
1
4
5 1 8 3
```

Output:
```text
7
```

Sorted order: `1 3 5 8`. Gaps: `2 + 2 + 3 = 7`.

### Example 2

Input:
```text
1
5
-4 2 2 -1 6
```

Output:
```text
10
```

Sorted order: `-4 -1 2 2 6`. Gaps: `3 + 3 + 0 + 4 = 10`.

### Example 3

Input:
```text
1
1
42
```

Output:
```text
0
```

With one height, there are no neighboring pairs.

## Approach

Sort the heights in nondecreasing order. Traverse adjacent positions and add
the absolute difference to the answer.

Time complexity: O(n log n) per test case

Space complexity: O(n) for the height array
