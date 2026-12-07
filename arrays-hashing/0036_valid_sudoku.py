"""
36. Valid Sudoku | Medium | Arrays & Hashing
Pattern: "seen before?" set, a fresh one per row / column / 3x3 box
Key: only filled cells matter; boxes via corners (0, 3, 6) or the label (r // 3, c // 3)
Time O(1), Space O(1)   (board is always 9x9)
"""
from collections import defaultdict


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for r in range(9):  # rows
            seen = set()
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)

        for c in range(9):  # columns
            seen = set()
            for r in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)

        for box_r in (0, 3, 6):  # boxes, by top-left corner
            for box_c in (0, 3, 6):
                seen = set()
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        cell = board[r][c]
                        if cell == ".":
                            continue
                        if cell in seen:
                            return False
                        seen.add(cell)
        return True


class SolutionOnePass:
    """Follow-up: one pass, every cell checks its row, column and box at once."""

    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)  # key = (r // 3, c // 3)
        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                box = (r // 3, c // 3)
                if cell in rows[r] or cell in cols[c] or cell in boxes[box]:
                    return False
                rows[r].add(cell)
                cols[c].add(cell)
                boxes[box].add(cell)
        return True
