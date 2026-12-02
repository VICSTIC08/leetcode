"""
15. 3Sum | Medium | Two Pointers
Pattern: sort, fix one number, then Two Sum II (two pointers) on the rest for target = -fixed
Insight: for each fixed nums[i], left = i + 1 and right = end walk inward like Two Sum II;
         skip repeat fixed numbers and repeat left values after a match so no triplet is saved twice
Time: O(n^2), Space: O(1) extra besides the output   (sort is O(n log n), then n fixed numbers x O(n) pass;
                                                      keep the bigger term; Python's sort itself uses up to O(n))
Other approaches: three nested loops over every triplet, O(n^3), plus a set to remove duplicate triplets;
                  fix one number + a hash set for the pair, O(n^2) time but O(n) space and messier duplicate handling

Mistakes:
- forgot to sort first (two pointers needs a sorted array)
- range(nums) instead of range(len(nums))
- put result = [] inside the for loop (reset every i) and forgot return result
- result.append(a, b, c): append takes one thing, so wrap it: append([a, b, c])
- put the duplicate skip in the while condition, then at the top of each pass, then after every pass;
  it only belongs right after a match, or it skips a left value that equals the fixed number ([-1, -1, 2])
- started the for loop at range(1, ...) to avoid nums[-1]: that drops index 0 as a fixed number ([0, 0, 0] -> [])
- used x for the loop variable at first; it must be an index (i), because left = i + 1 is a position

Notes:
- if i > 0 and nums[i] == nums[i - 1]: continue   (i > 0 is checked first, so nums[-1] is never read at i = 0)
- nums[-1] in Python is the LAST element, not an error
- on a match, don't return: one fixed number can have several pairs; save, move both, keep going
- skipping repeats on left alone is enough; a new left value needs a different right value anyway
- if / elif / else covers every case for numbers (>, <, ==), so an extra else: continue is dead code
- no answer needs no special case: loops end on their own and result stays []
- O(n log n) is FASTER than O(n^2); in a total, the bigger term (n^2) wins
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
