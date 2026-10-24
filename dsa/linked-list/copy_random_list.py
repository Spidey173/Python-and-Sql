"""
Copy List with Random Pointer
==============================
LeetCode #138 | Difficulty: Medium

Deep copy a linked list where each node has an additional random pointer.

Approach: Hashmap to map original nodes to their copies.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def copyRandomList(self, head):
    if not head:
        return None

    d = {}

    cur = head
    while cur:
        d[cur] = Node(cur.val)
        cur = cur.next

    cur = head
    while cur:
        d[cur].next = d.get(cur.next)
        d[cur].random = d.get(cur.random)
        cur = cur.next

    return d[head]
