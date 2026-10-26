"""
Reverse Nodes in k-Group
=========================
LeetCode #25 | Difficulty: Hard

Reverse every k nodes of a linked list. If the remaining nodes are fewer
than k, leave them as-is.

Approach: Iterative group reversal with a dummy head.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def reverseKGroup(self, head, k):
    dummy = ListNode(0)
    dummy.next = head
    group_prev = dummy

    while True:
        kth = group_prev
        for i in range(k):
            kth = kth.next
            if not kth:
                return dummy.next

        group_next = kth.next
        prev = group_next
        curr = group_prev.next

        while curr != group_next:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        temp = group_prev.next
        group_prev.next = kth
        group_prev = temp
