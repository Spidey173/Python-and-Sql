"""
Valid Sudoku
============
LeetCode #36 | Difficulty: Medium

Determine if a 9×9 Sudoku board is valid (no repeats in rows, columns, boxes).

Approach: Sets for each row, column, and 3×3 box.
Time Complexity : O(81) = O(1)
Space Complexity: O(81) = O(1)
"""
from typing import List


def isValidSudoku(self, board: List[List[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            box_idx = (r // 3) * 3 + c // 3
            if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                return False
            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)

    return True
