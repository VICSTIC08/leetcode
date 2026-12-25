"""
739. Daily Temperatures | Medium | Stack
Pattern: monotonic stack of indices still waiting for a warmer day (their temps go down from bottom to top)
Key: for each day i, while it's warmer than the top: answer[top] = i - top, pop; then push i. Leftovers stay 0
Time O(n), Space O(n)   (each index is pushed once and popped at most once)
Watch: stack holds indices, so compare temperatures[stack[-1]]; check the stack isn't empty first
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        stack = []  # indices of days still waiting

        for i in range(len(temperatures)):
            while len(stack) != 0 and temperatures[i] > temperatures[stack[-1]]:
                answer[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)

        return answer
