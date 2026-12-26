"""
33. Search in Rotated Sorted Array | Medium | Binary Search
Pattern: binary search where one half around mid is always sorted (only one break in the list)
Key: find the sorted half (nums[mid] < nums[right] -> right half), range-check target against its ends, keep that half or the other
Time O(log n), Space O(1)
Watch: <= on the outer end of each range (target can equal nums[left] / nums[right]); every branch must move a pointer
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle

            if nums[middle] < nums[right]:  # right half sorted
                if nums[middle] < target <= nums[right]:
                    left = middle + 1
                else:
                    right = middle - 1
            else:  # left half sorted
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1

        return -1
