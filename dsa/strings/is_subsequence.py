"""
Is Subsequence
==============
LeetCode #392 | Difficulty: Easy

Check whether `s` is a subsequence of `t`.

Approach: Two pointers — advance s-pointer only on match.
Time Complexity : O(n) where n = len(t)
Space Complexity: O(1)
"""


def isSubsequence(self, s, t):
    i = 0
    j = 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1
    return i == len(s)
