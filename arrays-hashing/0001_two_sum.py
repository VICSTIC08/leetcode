"""
1. Two Sum | Easy | Arrays & Hashing
Pattern: dict {number: index}, look up target - x
Time O(n), Space O(n)
Watch: check before storing, or x pairs with itself; seen[x] = i, not seen = {x: i}
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} # {number : index}
        for i, x in enumerate(nums): # grabs i -> x at once
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i