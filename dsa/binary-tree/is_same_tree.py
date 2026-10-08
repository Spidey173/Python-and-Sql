"""
Same Tree
=========
LeetCode #100 | Difficulty: Easy

Given the roots of two binary trees, check if they are the same.

Approach: Recursive comparison of values and subtrees.
Time Complexity : O(n)
Space Complexity: O(h)
"""


def isSameTree(self, p, q):
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False

    return self.isSameTree(p.left, q.left) and \
           self.isSameTree(p.right, q.right)
