"""
11. Container With Most Water | Medium | Two Pointers
Pattern: pointers from both ends, move the shorter line
Key: area = (right - left) * min(height[left], height[right])
Time O(n), Space O(1)
"""


class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            best = max(best, area)
            if height[left] <= height[right]:  # move the shorter line
                left += 1
            else:
                right -= 1
        return best
