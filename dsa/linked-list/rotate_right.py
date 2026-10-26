"""
Rotate List
===========
LeetCode #61 | Difficulty: Medium

Rotate the list to the right by k places.

Approach: Connect tail to head (make circular), then break at new tail.
Time Complexity : O(n)
Space Complexity: O(1)
"""


def rotateRight(self, head, k):
    if not head or not head.next or k == 0:
        return head

    length = 1
    tail = head
    while tail.next:
        tail = tail.next
        length += 1

    k = k % length
    if k == 0:
        return head

    tail.next = head  # make circular

    steps_to_new_tail = length - k - 1
    new_tail = head
    for _ in range(steps_to_new_tail):
        new_tail = new_tail.next

    new_head = new_tail.next
    new_tail.next = None

    return new_head
