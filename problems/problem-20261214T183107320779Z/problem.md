# The Island Relay
Topic: Graphs
Difficulty: Easy

## Description

A small island network has `n` stations numbered from `1` to `n`. Some pairs of stations are joined by two-way relay links. Stations that are directly or indirectly connected belong to one relay group.

Given the stations and links, print the number of relay groups.

## Input Format

The first line contains one integer `T`, the number of test cases.

For each test case, the first line contains two integers `n` and `m`: the number of stations and links. The next `m` lines each contain two integers `a` and `b`, describing a two-way link between stations `a` and `b`.

## Output Format

Print exactly `T` lines. Each line contains one integer: the number of relay groups for that test case.

## Constraints

- `1 <= T <= 5`
- `1 <= n <= 8`
- `0 <= m <= n * (n - 1) / 2`
- `1 <= a, b <= n`

The links have no repeated pair and do not connect a station to itself.

## Examples

### Example 1

Input:
```text
1
5 3
1 2
2 3
4 5
```

Output:
```text
2
```

Stations 1, 2, and 3 form one group, while station 4 and station 5 form another.

### Example 2

Input:
```text
1
4 0
```

Output:
```text
4
```

With no links, every station is in a separate group.

### Example 3

Input:
```text
1
3 3
1 2
2 3
3 1
```

Output:
```text
1
```

Every station is reachable from every other station.

## Approach

Start with every station as its own group. For each link, join the two groups containing its endpoints. Union-find can perform these joins and then count how many distinct group roots remain.

Time complexity: O((n + m) alpha(n)) per test case
Space complexity: O(n)
