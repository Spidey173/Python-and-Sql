"""
Linked List Cycle
=================
LeetCode #141 | Difficulty: Easy

Determine if a linked list has a cycle.

Approach: Floyd's Tortoise and Hare (slow & fast pointers).
Time Complexity : O(n)
Space Complexity: O(1)
"""


def hasCycle(self, head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
