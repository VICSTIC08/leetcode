"""
153. Find Minimum in Rotated Sorted Array | Medium | Binary Search
Pattern: binary search for the break between the two sorted runs, comparing with nums[right]
Key: nums[mid] < nums[right] -> right = mid (mid could be the min); else left = mid + 1; return nums[left]
Time O(log n), Space O(1)
Watch: while left < right (not <=); compare with right, not left
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            middle = (left + right) // 2
            if nums[middle] < nums[right]:  # mid..right going up: min at mid or before
                right = middle
            else:  # mid is in the higher run
                left = middle + 1
        return nums[left]
