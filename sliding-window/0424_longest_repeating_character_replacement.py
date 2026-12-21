"""
424. Longest Repeating Character Replacement | Medium | Sliding Window
Pattern: sliding window + counting dict of what's in the window
Key: changes needed = window length - most common count; more than k -> drop s[left] until valid
Time O(n), Space O(1)   (max over at most 26 counts each pass; dict holds at most 26 letters)
Watch: fill counts inside the loop, not up front; lower counts[s[left]] BEFORE left += 1
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        best = 0

        for right in range(len(s)):
            if s[right] not in counts:
                counts[s[right]] = 1
            else:
                counts[s[right]] += 1

            while (right - left + 1) - max(counts.values()) > k:  # too many changes
                counts[s[left]] -= 1
                left += 1

            length = right - left + 1
            if length > best:
                best = length

        return best
