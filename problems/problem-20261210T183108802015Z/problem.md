# Queue Rotation Relay
Topic: Queues
Difficulty: Easy

## Description

There are `n` numbered packets in a queue, listed from front to back.
One rotation means removing the front packet and placing it at the back.
Perform exactly `k` rotations and print the final queue.

## Input Format

The first line contains `T`, the number of test cases.
Each test case has two lines:
- an integer `n`, followed by an integer `k`
- `n` packet numbers

## Output Format

For each test case, print the packet numbers from front to back separated by
single spaces.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- `0 <= k <= 1000000000`
- `-1000 <= packet number <= 1000`

## Examples

**Example 1**

Input:
```text
1
3 2
10 20 30
```

Output:
```text
30 10 20
```

After two rotations, the front packet becomes 30.

**Example 2**

Input:
```text
1
1 7
42
```

Output:
```text
42
```

A one-packet queue has the same order after every rotation.

**Example 3**

Input:
```text
1
4 0
8 1 6 3
```

Output:
```text
8 1 6 3
```

Zero rotations leave the original queue unchanged.

## Approach

Store the packet numbers in a queue. Since rotating `n` times restores the
queue, reduce `k` modulo `n`, then perform that many queue operations.

Time complexity: O(n + k mod n)

Space complexity: O(n)
