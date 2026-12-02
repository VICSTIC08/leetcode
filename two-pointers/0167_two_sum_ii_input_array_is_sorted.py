"""
167. Two Sum II - Input Array Is Sorted | Medium | Two Pointers
Pattern: two pointers from both ends on a SORTED array
Insight: sum too big -> right -= 1 (swap in a smaller number); sum too small -> left += 1 (swap in a bigger number);
         each step moves one pointer inward, so the answer is never skipped
Time: O(n), Space: O(1)   (at most n pointer moves; just two integers, no dict)
Other approaches: Two Sum's {number: index} dict, O(n) time but O(n) space (breaks the O(1) rule);
                  for each number, binary search for target - number, O(n log n)

Mistakes:
- first plan swept one pointer "until the end"; each step moves exactly ONE pointer by one place
- added the indices (left + right) instead of the values (numbers[left] + numbers[right])
- used s instead of numbers
- computed total once before the loop, so it never changed (infinite loop); recompute it every pass

Notes:
- the answer is 1-indexed: return [left + 1, right + 1]
- while True + return inside works only because an answer is guaranteed;
  otherwise loop while left < right and return [] after
- pointers only ever move inward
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
