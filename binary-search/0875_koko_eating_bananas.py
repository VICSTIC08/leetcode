"""
875. Koko Eating Bananas | Medium | Binary Search
Pattern: binary search on the answer (speeds 1 .. max(piles)), not on a list
Key: hours at speed k = sum of each pile rounded up; fits in h -> save it, try slower; too slow -> go faster
Time O(n log m), Space O(1)   (m = max(piles); each check loops over all n piles)
Watch: round up (p // k + 1 if there's a remainder); don't return on hours == h, several speeds tie, keep going slower
"""


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left <= right:
            middle = (left + right) // 2

            hours = 0
            for p in piles:
                if p % middle == 0:
                    hours += p // middle
                else:
                    hours += p // middle + 1

            if hours <= h:  # fast enough: save it, try slower
                best = middle
                right = middle - 1
            else:  # too slow
                left = middle + 1

        return best
