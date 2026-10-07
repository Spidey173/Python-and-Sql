"""
Maximum Depth of Binary Tree
=============================
LeetCode #104 | Difficulty: Easy

Given the root of a binary tree, return its maximum depth.

Approach: Recursive DFS — depth = 1 + max(left, right).
Time Complexity : O(n)
Space Complexity: O(h) where h is the height of the tree
"""


def maxDepth(self, root):
    if root is None:
        return 0

    left = self.maxDepth(root.left)
    right = self.maxDepth(root.right)

    return 1 + max(left, right)
