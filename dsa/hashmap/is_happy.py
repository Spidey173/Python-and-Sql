"""
Happy Number
============
LeetCode #202 | Difficulty: Easy

A happy number is one where repeatedly replacing the number by the sum of
the squares of its digits eventually reaches 1.

Approach: Cycle detection using a hash set.
Time Complexity : O(log n) per step
Space Complexity: O(log n)
"""


def isHappy(self, n):
    seen = set()
    while n != 1:
        if n in seen:
            return False
        seen.add(n)
        total = 0
        while n > 0:
            digit = n % 10
            total += digit * digit
            n = n // 10
        n = total
    return True
