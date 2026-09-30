"""
Move Zeroes
===========
LeetCode #283 | Difficulty: Easy

Move all 0's to the end of the array while maintaining the relative order
of the non-zero elements.

Approach: Collect non-zeros, then pad zeros.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def moveZeroes(self, nums):
    result = []
    zero_count = 0
    for num in nums:
        if num == 0:
            zero_count += 1
        else:
            result.append(num)
    for _ in range(zero_count):
        result.append(0)
    nums[:] = result
