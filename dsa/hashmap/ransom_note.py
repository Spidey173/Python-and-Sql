"""
Ransom Note
===========
LeetCode #383 | Difficulty: Easy

Given two strings `ransomNote` and `magazine`, return true if `ransomNote`
can be constructed using the letters from `magazine`.

Approach: Character frequency counting with a hashmap.
Time Complexity : O(m + n)
Space Complexity: O(1) — at most 26 lowercase letters
"""


def canConstruct(self, ransomNote, magazine):
    count = {}
    for ch in magazine:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    for ch in ransomNote:
        if ch not in count or count[ch] == 0:
            return False
        count[ch] -= 1

    return True
