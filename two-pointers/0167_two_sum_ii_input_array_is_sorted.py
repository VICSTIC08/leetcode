"""
167. Two Sum II - Input Array Is Sorted | Medium | Two Pointers
Pattern: sorted pair sum; too big -> right -= 1, too small -> left += 1
Time O(n), Space O(1)
Watch: add values, not indices; answer is 1-indexed
"""


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1
        while True:
            total = numbers[left] + numbers[right]
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return [left + 1, right + 1]
