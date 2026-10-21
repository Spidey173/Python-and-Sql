"""
Reverse Linked List
===================
LeetCode #206 | Difficulty: Easy

Reverse a singly linked list iteratively.

Approach: Three-pointer iteration (prev, current, next).
Time Complexity : O(n)
Space Complexity: O(1)
"""


def reverseList(self, head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev
