"""
Reverse Linked List II
======================
LeetCode #92 | Difficulty: Medium

Reverse the nodes of the list from position `left` to position `right`.

Approach: Iterative in-place reversal of the sub-list.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def reverseBetween(self, head, left, right):
    dummy = ListNode(0)
    dummy.next = head

    prev = dummy
    for i in range(left - 1):
        prev = prev.next

    curr = prev.next

    for i in range(right - left):
        temp = curr.next
        curr.next = temp.next
        temp.next = prev.next
        prev.next = temp

    return dummy.next
