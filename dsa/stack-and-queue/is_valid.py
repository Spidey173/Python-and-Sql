"""
Valid Parentheses
=================
LeetCode #20 | Difficulty: Easy

Determine if the input string has valid bracket pairing.

Approach: Stack — push opening brackets, pop and match for closing.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def isValid(self, s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        else:
            if not stack:
                return False
            top = stack.pop()
            if top != pairs[ch]:
                return False
    return len(stack) == 0
