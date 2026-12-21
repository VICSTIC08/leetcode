"""
3. Longest Substring Without Repeating Characters | Medium | Sliding Window
Pattern: sliding window + set of what's in the window
Key: repeat? remove s[left] and left += 1 until it's gone; then add s[right]; length = right - left + 1
Time O(n), Space O(k)   (each char added once, removed at most once; k = distinct chars)
Watch: order is shrink -> add -> measure; remove from the set AND move left together
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        left = 0
        best = 0

        for right in range(len(s)):
            while s[right] in window:  # shrink until the old copy is gone
                window.remove(s[left])
                left += 1
            window.add(s[right])
            length = right - left + 1

            if length > best:
                best = length

        return best
