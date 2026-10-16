"""
Group Anagrams
==============
LeetCode #49 | Difficulty: Medium

Group strings that are anagrams of each other.

Approach: Use sorted string as hashmap key.
Time Complexity : O(n × k log k) where k is max string length
Space Complexity: O(n × k)
"""


def groupAnagrams(self, strs):
    freq = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in freq:
            freq[key] = []
        freq[key].append(word)
    return list(freq.values())
