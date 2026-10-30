"""
Longest Substring Without Repeating Characters
===============================================
LeetCode #3 | Difficulty: Medium

Find the length of the longest substring without repeating characters.

Approach: Sliding window with a set to track characters in current window.
Time Complexity : O(n)
Space Complexity: O(min(n, m)) where m is the character set size
"""


def lengthOfLongestSubstring(self, s):
    char_set = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len
