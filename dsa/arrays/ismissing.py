"""
Missing Number
==============
LeetCode #268 | Difficulty: Easy

Given an array `nums` containing n distinct numbers in the range [0, n],
return the missing number.

Approach: Math — expected sum minus actual sum.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def ismissing(self, nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum
