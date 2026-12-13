# The Top Reward Batch
Topic: Heaps
Difficulty: Easy

## Description
A festival organizer has a batch of reward points. For each test case, choose the `k` largest values and print their sum.

Use a heap to keep only the `k` largest values seen so far.

## Input Format
The first line contains one integer `T`, the number of test cases.

Each test case starts with two integers `n` and `k`. The next line contains `n` integers representing the reward points.

## Output Format
For each test case, print one integer on a separate line: the sum of the `k` largest reward points.

## Constraints
- `1 <= T <= 5`
- `1 <= k <= n <= 8`
- `-100 <= each reward <= 100`

## Examples

**Example 1**

Input:
```text
1
5 3
7 1 9 4 6
```

Output:
```text
22
```

The three largest values are `9`, `7`, and `6`, whose sum is `22`.

**Example 2**

Input:
```text
1
1 1
42
```

Output:
```text
42
```

There is only one reward, so it is the answer.

**Example 3**

Input:
```text
1
6 6
11 -2 5 0 -2 8
```

Output:
```text
20
```

When `k` equals `n`, all rewards are included; their sum is `20`.

## Approach
Create a min-heap containing at most `k` reward values. For each value, insert it into the heap. If the heap has more than `k` values, remove its smallest value. After all values are processed, add the values remaining in the heap.

Time complexity: O(n log k) per test case

Space complexity: O(k)
