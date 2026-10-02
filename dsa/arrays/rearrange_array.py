"""
Rearrange Array Elements by Sign
=================================
LeetCode #2149 | Difficulty: Medium

Rearrange the elements of `nums` so that every consecutive pair of integers
have opposite signs. Positive integers appear first.

Approach: Separate positives and negatives, then interleave.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def rearrangeArray(self, nums):
    positive = []
    negative = []
    for num in nums:
        if num > 0:
            positive.append(num)
        else:
            negative.append(num)
    result = []
    for i in range(len(positive)):
        result.append(positive[i])
        if i < len(negative):
            result.append(negative[i])
    return result
