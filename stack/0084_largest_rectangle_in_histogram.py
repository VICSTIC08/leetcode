"""
84. Largest Rectangle in Histogram | Hard | Stack
Pattern: monotonic stack of (start, height); a shorter bar pops taller ones and inherits their start
Key: popped area = height * (i - start); leftovers reach the end: height * (n - start)
Time O(n), Space O(n)
"""


class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        best = 0
        stack = []  # (start, height)

        for i in range(len(heights)):
            start = i
            while len(stack) != 0 and heights[i] < stack[-1][1]:
                area = stack[-1][1] * (i - stack[-1][0])
                if area > best:
                    best = area
                start = stack[-1][0]  # inherit
                stack.pop()
            stack.append((start, heights[i]))

        for start, h in stack:
            area = h * (len(heights) - start)
            if area > best:
                best = area

        return best
