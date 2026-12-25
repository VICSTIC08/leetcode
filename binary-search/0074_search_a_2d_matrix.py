"""
74. Search a 2D Matrix | Medium | Binary Search
Pattern: treat the grid as one long sorted list (without building it) and binary search positions 0 .. m*n - 1
Key: row = mid // n (full rows before it), col = mid % n (leftover = spot in the row); compare matrix[row][col]
Time O(log(m * n)), Space O(1)
Watch: m = len(matrix) rows, n = len(matrix[0]) columns
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)  # rows
        n = len(matrix[0])  # columns
        left = 0
        right = m * n - 1

        while left <= right:
            middle = (left + right) // 2
            row = middle // n
            col = middle % n

            if matrix[row][col] < target:
                left = middle + 1
            elif matrix[row][col] > target:
                right = middle - 1
            else:
                return True
        return False
