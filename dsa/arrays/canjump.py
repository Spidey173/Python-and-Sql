"""
Jump Game
=========
LeetCode #55 | Difficulty: Medium

Determine if you can reach the last index starting from the first index.
`nums[i]` represents the maximum jump length at position `i`.

Approach: Greedy — track the farthest reachable index.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def canJump(self, nums):
    farthest = 0
    for i in range(len(nums)):
        if i > farthest:
            return False
        farthest = max(farthest, i + nums[i])
    return True
