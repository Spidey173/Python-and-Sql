"""
Intersection of Two Arrays
===========================
LeetCode #349 | Difficulty: Easy

Given two integer arrays, return an array of their intersection.
Each element in the result must be unique.

Approach: Linear scan with membership check.
Time Complexity : O(n × m)
Space Complexity: O(min(n, m))
"""


def intersection(self, nums1, nums2):
    result = []
    for num in nums1:
        if num in nums2 and num not in result:
            result.append(num)
    return result
