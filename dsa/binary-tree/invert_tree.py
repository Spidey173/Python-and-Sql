"""
Invert Binary Tree
==================
LeetCode #226 | Difficulty: Easy

Invert a binary tree (mirror it).

Approach: Recursive swap of left and right children.
Time Complexity : O(n)
Space Complexity: O(h)
"""


def invertTree(self, root):
    if root is None:
        return None
    root.left, root.right = root.right, root.left
    self.invertTree(root.left)
    self.invertTree(root.right)
    return root
