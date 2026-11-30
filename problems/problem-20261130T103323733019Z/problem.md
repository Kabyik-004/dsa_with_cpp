# Vowel-Consonant Fence

Topic: Strings
Difficulty: Easy

## Description
Given a lowercase string, determine whether it alternates between vowels and consonants. A string alternates if every adjacent pair has one vowel and one consonant. The vowels are `a`, `e`, `i`, `o`, and `u`. Strings of length one alternate by definition.

## Input Format
The first line contains an integer `T`, the number of test cases.
Each of the next `T` lines contains one lowercase string `s`.

## Output Format
Print `YES` if `s` alternates; otherwise print `NO`. Print one answer per test case.

## Constraints
- `1 <= T <= 5`
- `1 <= |s| <= 8`
- `s` contains only lowercase English letters.

## Examples
**Example 1**
Input:
```
aba
```
Output:
```
YES
```
Position 1 is vowel, position 2 is consonant, and position 3 is vowel, so every adjacent pair differs in type.

**Example 2**
Input:
```
ae
```
Output:
```
NO
```
Both characters are vowels, so they cannot be adjacent in an alternating string.

**Example 3**
Input:
```
x
```
Output:
```
YES
```
A single character has no adjacent pair and is valid.

## Approach
Use a helper-like condition to mark whether the first character is a vowel. Scan the string from index 1 and reject a pair whenever two adjacent characters have the same vowel/consonant type.

Time complexity: O(|s|)
Space complexity: O(1)
