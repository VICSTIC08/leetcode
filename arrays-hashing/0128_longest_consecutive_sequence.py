"""
128. Longest Consecutive Sequence | Medium | Arrays & Hashing
Pattern: set for O(1) lookups + only count from the START of a run
Insight: x starts a run only if x - 1 is NOT in the set; from each start, count up x+1, x+2, ... until one is missing
Time: O(n), Space: O(n)   (each number is counted at most once, because counting only happens from a start;
                           same "count total runs of the inner loop" idea as Top K's buckets)
Other approaches: sort, then walk and count runs, O(n log n), breaks the O(n) rule;
                  count up from every number, O(n^2) on one long run

Mistakes:
- first thought of a dict {number: number + 1}; only yes/no is needed, so a set is enough
- confused whether to look ahead or behind: look BEHIND once (x - 1) to find starts, count AHEAD from starts
- started longest at 1, so [] returned 1 instead of 0
- named a variable max (shadows the built-in max())
- wrote `in set` (the type) instead of `in num_set`
- used longest before creating it (NameError)

Notes:
- build the whole set FIRST, so a start check sees numbers that come later in the list
- loop over the set, not nums, so duplicates are skipped for free
- longest = max(longest, length) is the same as: if length > longest: longest = length
- keep only the best so far, not a list of every run
- continue = skip the rest of this pass (same as Sudoku)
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
