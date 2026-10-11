"""
3Sum
====
LeetCode #15 | Difficulty: Medium

Find all unique triplets in the array which give the sum of zero.

Approach: Sort + two-pointer scan for each fixed element.
Time Complexity : O(n²)
Space Complexity: O(1) excluding output
"""


def threeSum(self, nums):
    nums.sort()
    ans = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s == 0:
                ans.append([nums[i], nums[l], nums[r]])
                while l < r and nums[l] == nums[l + 1]:
                    l += 1
                while l < r and nums[r] == nums[r - 1]:
                    r -= 1
                l += 1
                r -= 1
            elif s < 0:
                l += 1
            else:
                r -= 1
    return ans
