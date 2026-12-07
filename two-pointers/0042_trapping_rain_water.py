"""
42. Trapping Rain Water | Hard | Two Pointers
Pattern: prefix max + suffix max (Product of Array, with max)
Key: water on bar i = min(left_max[i], right_max[i]) - height[i]
Time O(n), Space O(n)   (two-pointer follow-up is O(1) space)
Watch: [0] * n, not [] * n; min, not max (the shorter wall caps the water)
"""


class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        left_max = [0] * n  # tallest bar from 0 up to i
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])

        right_max = [0] * n  # tallest bar from i to the end
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])

        water = 0
        for i in range(n):
            water += min(left_max[i], right_max[i]) - height[i]
        return water


class SolutionTwoPointers:
    """Follow-up: O(1) space. The side with the smaller max decides that side's water."""

    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        left_max = right_max = 0
        water = 0
        while left < right:
            if height[left] < height[right]:
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1
        return water
