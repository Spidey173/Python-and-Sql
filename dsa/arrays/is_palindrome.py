"""
Palindrome Number
=================
LeetCode #9 | Difficulty: Easy

Determine whether an integer is a palindrome.

Approach: Convert to string and compare with its reverse.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def isPalindrome(self, x):
    return str(x) == str(x)[::-1]
