"""
Min Stack
=========
LeetCode #155 | Difficulty: Medium

Design a stack that supports push, pop, top, and retrieving the minimum
element in constant time.

Approach: Two stacks — one for values, one tracking minimums.
Time Complexity : O(1) per operation
Space Complexity: O(n)
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, x):
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self):
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
