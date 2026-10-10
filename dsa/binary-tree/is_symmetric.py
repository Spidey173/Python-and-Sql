"""
Symmetric Tree
==============
LeetCode #101 | Difficulty: Easy

Check whether a binary tree is a mirror of itself.

Approach: Recursive mirror check comparing opposite subtrees.
Time Complexity : O(n)
Space Complexity: O(h)
"""


def isSymmetric(self, root):
    def mirror(left, right):
        if not left and not right:
            return True
        if not left or not right or left.val != right.val:
            return False
        return (mirror(left.left, right.right) and
                mirror(left.right, right.left))

    return mirror(root.left, root.right)
