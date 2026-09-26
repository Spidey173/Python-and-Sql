"""
Two Sum
=======
LeetCode #1 | Difficulty: Easy

Given an array of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`.

Approach: Brute Force — check every pair.
Time Complexity : O(n²)
Space Complexity: O(1)
"""


def twosum(self, nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
