"""
Implement Queue using Stacks
=============================
LeetCode #232 | Difficulty: Easy

Implement a FIFO queue using only two stacks.

Approach: Lazy transfer — move elements from stack1 to stack2 only when needed.
Time Complexity : O(1) amortized per operation
Space Complexity: O(n)
"""


class MyQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x):
        self.stack1.append(x)

    def pop(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]

    def empty(self):
        return len(self.stack1) == 0 and len(self.stack2) == 0
