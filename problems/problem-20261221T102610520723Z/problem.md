# The First Revisit
Topic: Strings
Difficulty: Easy

## Description

Given a string containing only lowercase English letters, find the length of its longest prefix whose characters are all distinct.

The prefix stops before the first character that has appeared earlier in the string.

## Input Format

The first line contains one integer `T`, the number of test cases.

Each test case is given on a separate line as a single string `s`.

## Output Format

Print `T` lines. Each line contains the length of the longest prefix with all distinct characters.

## Constraints

- `1 <= T <= 5`
- `1 <= |s| <= 8`
- Every character in `s` is a lowercase English letter.

## Examples

### Example 1
Input:
1
abcda

Output:
4

The prefix `abcd` is distinct, and the next character `a` repeats.

### Example 2
Input:
1
abc

Output:
3

All characters in `abc` are distinct.

### Example 3
Input:
1
aab

Output:
1

The second character `a` repeats the first character.

## Approach

Scan the string from left to right. Use an array of 26 boolean values to remember letters already seen. Stop at the first letter that was seen before, and return the number of letters accepted before that point.

Time complexity: O(|s|)

Space complexity: O(1)
