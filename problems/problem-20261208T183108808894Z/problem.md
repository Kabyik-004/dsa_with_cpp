# The Chain Middle
Topic: Linked lists
Difficulty: Easy

## Description
A chain is represented as a singly linked list of integers. Given the chain's values in order, return the value at its middle node.

If the chain has an odd number of nodes, the middle is the only central node. If it has an even number of nodes, the middle is the second of the two central nodes.

## Input Format
The first line contains an integer `T`, the number of chains.

For each chain, the first line contains `n`, the number of nodes. The next line contains `n` integers, in chain order.

## Output Format
For each chain, print the value of its middle node on a separate line.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 8`
- `-100 <= value <= 100`

## Examples

### Example 1
Input:
```
1
5
10 20 30 40 50
```

Output:
```
30
```

For five nodes, `30` is the single middle node.

### Example 2
Input:
```
1
4
1 2 3 4
```

Output:
```
3
```

There are two central nodes, `2` and `3`; the second one is returned.

### Example 3
Input:
```
1
1
-7
```

Output:
```
-7
```

A one-node chain is both the first and the only node.

## Approach
Build the singly linked list and use two pointers. Move one pointer one node at a time and the other pointer two nodes at a time. When the fast pointer reaches the end, the slow pointer points to the required middle.

Time complexity: O(n) per chain

Space complexity: O(n) because the chain is built from the input
