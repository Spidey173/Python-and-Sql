"""
Jump Game II
============
LeetCode #45 | Difficulty: Medium

Return the minimum number of jumps to reach the last index.

Approach: Greedy — BFS-style level traversal.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def jump(self, nums):
    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest

    return jumps
