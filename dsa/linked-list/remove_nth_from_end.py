"""
Remove Nth Node From End of List
=================================
LeetCode #19 | Difficulty: Medium

Remove the nth node from the end of the list and return its head.

Approach: Two-pointer with n+1 gap.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def removeNthFromEnd(self, head, n):
    dummy = ListNode(0)
    dummy.next = head

    slow = dummy
    fast = dummy

    for i in range(n + 1):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next
