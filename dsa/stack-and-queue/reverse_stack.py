"""
Reverse a Stack
===============
Difficulty: Easy

Reverse a stack using an auxiliary stack.

Approach: Pop all elements into a temporary stack.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def reverse_stack(stack):
    temp = []
    while stack:
        temp.append(stack.pop())
    return temp
