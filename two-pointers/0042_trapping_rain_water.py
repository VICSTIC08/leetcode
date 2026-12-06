"""
42. Trapping Rain Water | Hard | Two Pointers
Pattern: prefix max + suffix max (same shape as Product of Array Except Self, with max instead of *)
Insight: water above bar i = min(tallest bar on its left, tallest on its right) - height[i];
         include the bar itself in both maxes so the result is never negative (no if needed)
Time: O(n), Space: O(n)   (three passes; two extra lists of length n)
Other approaches: brute force, max(height[:i + 1]) and max(height[i:]) for every i, O(n^2);
                  two pointers with running left_max / right_max, move the side with the smaller max,
                  O(n) time and O(1) space (see the follow-up below)

Mistakes:
- first plan compared the maxes with the index instead of height[i] (values vs indices)
- looped `for x in height` (values) when the left/right question needs the index i
- [] * len(height) is still empty; use [0] * len(height)
- first rule only covered "new bar is taller"; max(left_max[i - 1], height[i]) also carries the old max forward
- range(1, len(height) - 1) skipped the last index (range stops BEFORE its end value)
- used max instead of min for the water level: the SHORTER wall caps the water (same as Container)

Notes:
- height[:i + 1] = start up to and including i; height[i:] = i to the end
- left_max[0] = height[0], then for i in range(1, n): left_max[i] = max(left_max[i - 1], height[i])
- right_max[-1] = height[-1], then for i in range(n - 2, -1, -1): right_max[i] = max(right_max[i + 1], height[i])
- break a Hard into one small question first: "how much water sits on ONE bar?"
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
