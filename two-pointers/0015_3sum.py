"""
15. 3Sum | Medium | Two Pointers
Pattern: sort, fix i, Two Sum II on the rest for -nums[i]
Key: skip repeat i with i > 0 and ...; after a match move both, then skip repeat lefts
Time O(n^2), Space O(1) extra
Watch: don't return on a match; i is an index, since left = i + 1
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:  # same fixed number as before
                continue
            left = i + 1
            right = len(nums) - 1
            target = -nums[i]
            while left < right:
                total = nums[left] + nums[right]
                if total > target:
                    right -= 1
                elif total < target:
                    left += 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:  # same left value as the match
                        left += 1
        return result
