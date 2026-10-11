"""
Valid Palindrome
================
LeetCode #125 | Difficulty: Easy

Determine if a string is a palindrome, considering only alphanumeric
characters and ignoring cases.

Approach: Two pointers moving inward, skipping non-alphanumeric chars.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def isPalindrome(self, s):
    left = 0
    right = len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
