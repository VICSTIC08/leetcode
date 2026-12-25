"""
704. Binary Search | Easy | Binary Search
Pattern: binary search template; check the middle, throw away the half that can't hold the target
Key: while left <= right: m = (left + right) // 2; too big -> right = m - 1; too small -> left = m + 1
Time O(log n), Space O(1)
Watch: compute m inside the loop; // not /; <= so the last single element still gets checked
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            m = (left + right) // 2
            if nums[m] > target:
                right = m - 1
            elif nums[m] < target:
                left = m + 1
            else:
                return m
        return -1
