"""
Minimum Window Substring
=========================
LeetCode #76 | Difficulty: Hard

Find the minimum window in `s` which contains all characters of `t`.

Approach: Sliding window with character-frequency tracking.
Time Complexity : O(n)
Space Complexity: O(t)
"""


def minWindow(self, s, t):
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1

    left = 0
    ans = ""
    for right in range(len(s)):
        if s[right] in need:
            need[s[right]] -= 1
        while all(v <= 0 for v in need.values()):
            if ans == "" or right - left + 1 < len(ans):
                ans = s[left:right + 1]
            if s[left] in need:
                need[s[left]] += 1
            left += 1

    return ans
