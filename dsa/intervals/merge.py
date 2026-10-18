"""
Merge Intervals
===============
LeetCode #56 | Difficulty: Medium

Given an array of intervals, merge all overlapping intervals.

Approach: Sort by start, then merge greedily.
Time Complexity : O(n log n)
Space Complexity: O(n)
"""


def merge(self, intervals):
    intervals.sort()
    result = []

    for interval in intervals:
        if not result or result[-1][1] < interval[0]:
            result.append(interval)
        else:
            result[-1][1] = max(result[-1][1], interval[1])

    return result
