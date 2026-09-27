"""
Merge Sorted Array
==================
LeetCode #88 | Difficulty: Easy

Merge `nums2` into `nums1` as one sorted array.
`nums1` has enough space (size m + n) to hold additional elements.

Approach: Concatenate then sort.
Time Complexity : O((m+n) log(m+n))
Space Complexity: O(m+n)
"""


def merge(self, nums1, m, nums2, n):
    merged = nums1[:m] + nums2[:n]
    merged.sort()
    nums1[:] = merged
