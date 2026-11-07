"""
First Non-Repeating Character
==============================
Difficulty: Easy

Find the first character in a string that does not repeat.

Approach: Count frequencies, then find the first with count 1.
Time Complexity : O(n)
Space Complexity: O(1) — bounded by character set
"""


def first_non_repeating(s):
    count = {}
    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    for ch in s:
        if count[ch] == 1:
            return ch
    return None
