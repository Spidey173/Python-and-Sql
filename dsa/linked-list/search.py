"""
Search Element in Linked List
=============================
Difficulty: Easy

Search for a value in a singly linked list.

Approach: Linear traversal.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def search(head, value):
    current = head
    while current:
        if current.val == value:
            return True
        current = current.next
    return False
