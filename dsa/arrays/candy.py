"""
Candy
=====
LeetCode #135 | Difficulty: Hard

There are `n` children in a line. Each child has a rating. Distribute candies
such that each child gets at least one and children with a higher rating get
more candies than their neighbors. Return the minimum number of candies.

Approach: Two-pass greedy (left-to-right then right-to-left).
Time Complexity : O(n)
Space Complexity: O(n)
"""


def candy(self, ratings):
    n = len(ratings)
    candies = [1] * n

    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)

    return sum(candies)
