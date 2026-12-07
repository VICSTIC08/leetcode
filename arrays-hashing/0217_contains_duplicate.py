"""
217. Contains Duplicate | Easy | Arrays & Hashing
Pattern: set, "seen before?"
Time O(n), Space O(n)
Watch: set(), not {} (that's a dict)
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False