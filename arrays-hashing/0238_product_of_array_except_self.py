"""
238. Product of Array Except Self | Medium | Arrays & Hashing
Pattern: prefix products x suffix products, two separate passes
Key: left[i] = left[i-1] * nums[i-1], both start at 1; follow-up keeps left in the answer for O(1) space
Time O(n), Space O(n)
Watch: no division; range(n - 2, -1, -1) to reach index 0
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left = [1] * len(nums)  # left[i] = product of everything left of i
        for i in range(1, len(nums)):
            left[i] = left[i - 1] * nums[i - 1]

        right = [1] * len(nums)  # right[i] = product of everything right of i
        for i in range(len(nums) - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        result = []
        for i in range(len(nums)):
            result.append(left[i] * right[i])
        return result


class SolutionO1Space:
    """Follow-up: O(1) extra space (the output list doesn't count)."""

    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1] * n
        p = 1  # product of everything passed so far, going right
        for i in range(n):
            ans[i] = p
            p *= nums[i]
        s = 1  # product of everything passed so far, going left
        for i in range(n - 1, -1, -1):
            ans[i] *= s
            s *= nums[i]
        return ans
