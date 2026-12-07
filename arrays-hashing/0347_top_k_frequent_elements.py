"""
347. Top K Frequent Elements | Medium | Arrays & Hashing
Pattern: count dict, then bucket sort (index = count), read buckets from the top
Time O(n), Space O(n)   (inner loop runs at most n times in total)
Watch: [[] for _ in range(n + 1)], not [[]] * (n + 1); stop when len(result) == k
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}  # {number: count}
        for x in nums:
            if x not in counts:
                counts[x] = 1
            else:
                counts[x] += 1

        # index = count (0 stays empty), each bucket = list of numbers with that count
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, c in counts.items():
            buckets[c].append(num)

        result = []
        for c in range(len(buckets) - 1, 0, -1):  # highest count first
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result
        return result  # only reached if k > number of unique values
