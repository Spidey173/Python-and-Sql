"""
Isomorphic Strings
==================
LeetCode #205 | Difficulty: Easy

Two strings are isomorphic if characters in `s` can be replaced to get `t`
with a consistent one-to-one mapping.

Approach: Two hashmaps for bidirectional character mapping.
Time Complexity : O(n)
Space Complexity: O(1) — bounded by character set
"""


def isIsomorphic(self, s, t):
    map1 = {}
    map2 = {}
    for i in range(len(s)):
        if s[i] in map1 and map1[s[i]] != t[i]:
            return False
        if t[i] in map2 and map2[t[i]] != s[i]:
            return False
        map1[s[i]] = t[i]
        map2[t[i]] = s[i]
    return True
