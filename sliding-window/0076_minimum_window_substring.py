"""
76. Minimum Window Substring | Hard | Sliding Window
Pattern: sliding window + two count dicts (need = counts of t, window = counts between left and right)
Key: grow right; while the window has everything, record it (length AND start), then drop s[left]
Time O(n * k), Space O(k)   (k = distinct letters in t; valid() checks each one)
Watch: valid means window[c] >= need[c] for every c, not ==; track best_left to return the substring
"""


class Solution:
    def minWindow(self, s: str, t: str) -> str:

        def valid(window, need):
            for c in need:
                if window.get(c, 0) < need[c]:
                    return False
            return True

        need = {}
        for char in t:
            if char not in need:
                need[char] = 1
            else:
                need[char] += 1

        window = {}
        left = 0
        best = float("inf")
        best_left = 0

        for right in range(len(s)):
            if s[right] not in window:
                window[s[right]] = 1
            else:
                window[s[right]] += 1

            while valid(window, need):  # shrink while it still has everything
                length = right - left + 1
                if length < best:
                    best = length
                    best_left = left
                window[s[left]] -= 1
                left += 1

        if best == float("inf"):
            return ""
        return s[best_left : best_left + best]


class SolutionHaveCount:
    """Follow-up: keep a running count of satisfied letters so the valid check is O(1). O(n) time."""

    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for char in t:
            need[char] = need.get(char, 0) + 1

        window = {}
        have = 0  # letters whose window count has reached need
        required = len(need)
        left = 0
        best = float("inf")
        best_left = 0

        for right in range(len(s)):
            c = s[right]
            window[c] = window.get(c, 0) + 1
            if c in need and window[c] == need[c]:
                have += 1

            while have == required:
                if right - left + 1 < best:
                    best = right - left + 1
                    best_left = left
                out = s[left]
                window[out] -= 1
                if out in need and window[out] < need[out]:
                    have -= 1
                left += 1

        if best == float("inf"):
            return ""
        return s[best_left : best_left + best]
