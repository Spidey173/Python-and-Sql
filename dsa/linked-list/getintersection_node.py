"""
Intersection of Two Linked Lists
=================================
LeetCode #160 | Difficulty: Easy

Find the node at which two singly linked lists intersect.

Approach: Two-pointer traversal — switch heads on reaching the end.
Time Complexity : O(m + n)
Space Complexity: O(1)
"""


def getIntersectionNode(self, headA, headB):
    p1 = headA
    p2 = headB
    while p1 != p2:
        p1 = p1.next if p1 else headB
        p2 = p2.next if p2 else headA
    return p1
