# The Deadline Ledger
Topic: Greedy algorithms
Difficulty: Medium

## Description

A freelance platform has `n` tasks. Task `i` has a positive reward `reward[i]` and a deadline `deadline[i]`, measured as a slot number from `1` to `n`.

The platform may schedule at most one task in each slot. A task with deadline `d` must be scheduled in a slot no later than `d`. Each task may be scheduled at most once. Find the maximum possible sum of rewards.

## Input Format

The first line contains the number of test cases `T`.

Each test case starts with `n`. The next line contains `n` space-separated integers `reward[i]`. The following line contains `n` integers `deadline[i]`.

## Output Format

Print `T` lines. Each line contains one integer: the maximum reward for that test case.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- `1 <= reward[i] <= 1000`
- `1 <= deadline[i] <= n`

## Examples

**Example 1**

Input:
```text
1
5
100 90 80 70 60
2 1 2 1 3
```

Output:
```text
250
```

The tasks worth 100 and 90 occupy slots 2 and 1. The 60-reward task uses slot 3.

**Example 2**

Input:
```text
1
4
50 40 30 20
1 2 2 1
```

Output:
```text
90
```

The 50- and 40-reward tasks fill slots 1 and 2.

**Example 3**

Input:
```text
1
3
5 5 5
1 2 3
```

Output:
```text
15
```

All three tasks fit in different deadline slots.

## Approach

Sort tasks from highest reward to lowest reward. For each task, assign it to the latest unoccupied slot at or before its deadline. A disjoint-set structure records each slot and finds the highest free slot quickly.

Time complexity: O(n log n)
Space complexity: O(n)
