"""
Rotate Image
=============
LeetCode #48 | Difficulty: Medium

Rotate an n×n 2D matrix by 90 degrees clockwise in-place.

Approach: Transpose the matrix, then reverse each row.
Time Complexity : O(n²)
Space Complexity: O(1)
"""


def rotate(self, matrix):
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse each row
    for row in matrix:
        row.reverse()
