# Alternating Relay Windows

Topic: Arrays
Difficulty: Easy

## Description

Each relay station has an integer label. Count contiguous windows of exactly k
stations in which each pair of consecutive labels has opposite parity and the
first and last labels are equal. A one-station window meets both conditions.

## Input Format

The first line contains the number of cases t. For each case, read n and k,
then read n labels.

## Output Format

Print the number of qualifying windows for each case, one per line.

## Constraints

- 1 <= t <= 20
- 1 <= k <= n <= 200000
- The sum of n across cases is at most 200000.
- 0 <= label <= 1000000000

## Examples

Input
```text
2
7 3
2 1 2 4 3 4 4
4 1
2 0 1 1
```

Output
```text
2
4
```

The first case counts [2, 1, 2] and [4, 3, 4]. Every one-station
window qualifies in the second case.

## Approach

Track the length of the alternating suffix ending at the current index.
An equal-parity pair resets the suffix length to one. Otherwise, extend it.
Once the suffix is at least k stations long, compare the current label
with the label k - 1 positions earlier.

Time complexity: O(n) per case.
Space complexity: O(n) per case to store the labels.
