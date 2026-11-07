"""
Reverse String
==============
LeetCode #344 | Difficulty: Easy

Reverse a string in-place (given as a list of characters).

Approach: Slice reversal.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def reverseString(self, s):
    s[:] = s[::-1]
