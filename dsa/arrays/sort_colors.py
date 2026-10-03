"""
Sort Colors (Dutch National Flag)
==================================
LeetCode #75 | Difficulty: Medium

Sort an array with values 0, 1, and 2 in-place using one pass.

Approach: Dutch National Flag algorithm with three pointers.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def sortColors(self, nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
