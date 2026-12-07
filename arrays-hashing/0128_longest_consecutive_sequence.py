"""
128. Longest Consecutive Sequence | Medium | Arrays & Hashing
Pattern: set, only count from the start of a run (x - 1 not in the set)
Time O(n), Space O(n)   (each number is counted once)
Watch: build the set first; longest starts at 0; don't name things max or set
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest = 0
        num_set = set(nums)

        for x in num_set:
            if x - 1 in num_set:  # not the start of a run
                continue
            length = 0
            while (x + length) in num_set:  # count up from the start
                length += 1
            if length > longest:
                longest = length
        return longest
