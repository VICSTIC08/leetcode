"""
11. Container With Most Water | Medium | Two Pointers
Pattern: two pointers from both ends, always move the SHORTER line inward
Insight: area = (right - left) * min(height[left], height[right]); start at the widest container;
         the shorter line caps the water, so moving the taller one can only shrink the area
Time: O(n), Space: O(1)   (each step drops one line for good; just a few integers)
Other approaches: brute force, every pair with nested loops, O(n^2) time (times out at 100,000 lines)

Mistakes:
- none in the code; needed the brute force shown to see the nested-loop version

Notes:
- water level = the SHORTER line: min(height[left], height[right])
- width = right - left (distance between the two indices)
- equal heights: move either one; both cap the water
- keep best = max(best, area), starting at 0
- while left < right: when they meet there is no width left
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
