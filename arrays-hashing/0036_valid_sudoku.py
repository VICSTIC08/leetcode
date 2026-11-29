"""
36. Valid Sudoku | Medium | Arrays & Hashing
Pattern: "seen before?" with a set (Contains Duplicate), run once per row, column and 3x3 box
Insight: only check the filled cells for repeats; the board doesn't have to be solvable.
         A fresh set for each row / column / box is what keeps them separate.
Time: O(1), Space: O(1)   (the board is always 9x9 = 81 cells; each set holds at most 9 digits)
         (for an n x n board it would be O(n^2) time)
Other approaches: one pass over the board with three groups of sets, labelling each cell's box as (r // 3, c // 3)
                  (see the follow-up below); same Big-O, visits each cell once instead of three times

Mistakes:
- unsure whether a half-filled board can be valid: yes, empty cells are ignored
- stuck on how to walk the 3x3 boxes; solved with box corners (0, 3, 6) instead of //

Notes:
- board[r][c] = row r, column c (a list of lists, like buckets[2][0])
- continue skips the rest of this loop pass
- reset seen = set() for EACH row / column / box, or a '5' in row 0 "conflicts" with a '5' in row 1
- box corners: for box_r in (0, 3, 6), then range(box_r, box_r + 3)
- // divides and drops the remainder: r // 3 tells you which band of 3 rows (0, 1 or 2) a row is in;
  (r // 3, c // 3) labels the box, e.g. row 4, col 7 -> (1, 2) = middle-right box
- nested loops are fine when the size is fixed (always 81 cells)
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
