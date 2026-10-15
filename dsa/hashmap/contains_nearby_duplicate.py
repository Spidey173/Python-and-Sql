"""
Contains Duplicate II
=====================
LeetCode #219 | Difficulty: Easy

Return true if there are two distinct indices `i` and `j` such that
`nums[i] == nums[j]` and `abs(i - j) <= k`.

Approach: Hashmap storing the last-seen index of each value.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def containsNearbyDuplicate(self, nums, k):
    last_seen = {}

    for i in range(len(nums)):
        if nums[i] in last_seen:
            if i - last_seen[nums[i]] <= k:
                return True
        last_seen[nums[i]] = i

    return False
