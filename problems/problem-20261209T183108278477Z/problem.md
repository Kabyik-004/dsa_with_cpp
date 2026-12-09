# Elastic Cargo Bands
Topic: Stacks
Difficulty: Medium

## Description
A cargo line holds weights as an ordered stack. Process weights from left to right.

For each weight, place it on top of the stack. Then, while the stack contains at least two weights and the sum of its top two weights is divisible by `k`, remove both weights and place their sum on the stack.

After all weights are processed, print the sum of the weights remaining in the stack.

## Input Format
The first line contains one integer `T`, the number of test cases.

Each test case starts with two integers `n` and `k`. The next line contains `n` space-separated integers.

## Output Format
For each test case, print one integer: the sum of the weights remaining in the stack.

## Constraints
- `1 <= T <= 5`
- `1 <= n <= 8`
- `1 <= k <= 10^9`
- `1 <= weight <= 10^9`
- In every test case, no sum is larger than `10^18`.

## Examples
### Example 1
**Input**
```text
1
3 5
1 4 5
```

**Output**
```text
10
```

`1` and `4` merge into `5`, then `5` and `5` merge into `10`.

### Example 2
**Input**
```text
1
4 2
2 2 2 2
```

**Output**
```text
8
```

Each adjacent pair is merged as it is read, ending with one weight of `8`.

### Example 3
**Input**
```text
1
1 1
1000000000
```

**Output**
```text
1000000000
```

There is only one weight, so no merge is possible.

## Approach
Use a stack and process the weights one at a time. After every insertion, repeatedly check the top two weights. A weight pair that does merge is always removed and replaced once, so a later merge can continue without revisiting earlier positions. The vector elements are the bottom-to-top stack.

Time complexity: O(n) per test case
Space complexity: O(n)
