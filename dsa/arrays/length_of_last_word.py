"""
Length of Last Word
===================
LeetCode #58 | Difficulty: Easy

Given a string `s`, return the length of the last word.

Approach: Strip trailing spaces, split, and take the last element.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def lengthOfLastWord(self, s):
    return len(s.strip().split()[-1])
