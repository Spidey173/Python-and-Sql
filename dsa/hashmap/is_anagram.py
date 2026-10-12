"""
Valid Anagram
=============
LeetCode #242 | Difficulty: Easy

Return true if `t` is an anagram of `s`.

Approach: Sort and compare.
Time Complexity : O(n log n)
Space Complexity: O(n)
"""


def isAnagram(self, s, t):
    if len(s) != len(t):
        return False
    return sorted(s) == sorted(t)
