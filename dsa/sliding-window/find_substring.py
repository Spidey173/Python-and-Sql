"""
Substring with Concatenation of All Words
==========================================
LeetCode #30 | Difficulty: Hard

Find all starting indices of substrings in `s` that are a concatenation
of each word in `words` exactly once.

Approach: Sliding window with word-frequency hashmap.
Time Complexity : O(n × m × k) where n=len(s), m=len(words), k=word length
Space Complexity: O(m × k)
"""
from typing import List


def findSubstring(self, s: str, words: List[str]) -> List[int]:
    if not s or not words:
        return []

    word_len = len(words[0])
    total_len = word_len * len(words)
    word_count = {}
    for w in words:
        word_count[w] = word_count.get(w, 0) + 1

    result = []
    for i in range(len(s) - total_len + 1):
        seen = {}
        j = 0
        while j < len(words):
            word = s[i + j * word_len: i + (j + 1) * word_len]
            if word in word_count:
                seen[word] = seen.get(word, 0) + 1
                if seen[word] > word_count[word]:
                    break
            else:
                break
            j += 1
        if j == len(words):
            result.append(i)

    return result
