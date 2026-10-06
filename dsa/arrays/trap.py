"""
Trapping Rain Water
===================
LeetCode #42 | Difficulty: Hard

Given `n` non-negative integers representing an elevation map, compute how
much water it can trap after raining.

Approach: Two-pointer technique — track left_max and right_max.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def trap(self, height):
    left = 0
    right = len(height) - 1
    left_max = 0
    right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1

    return water
