"""
Remove Duplicates from Sorted List II
======================================
LeetCode #82 | Difficulty: Medium

Remove all nodes that have duplicate numbers, leaving only distinct numbers.

Approach: Dummy head + skip all nodes with duplicate values.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def deleteDuplicates(self, head):
    dummy = ListNode(0)
    dummy.next = head

    prev = dummy
    curr = head

    while curr:
        if curr.next and curr.val == curr.next.val:
            duplicate = curr.val
            while curr and curr.val == duplicate:
                curr = curr.next
            prev.next = curr
        else:
            prev = curr
            curr = curr.next

    return dummy.next
