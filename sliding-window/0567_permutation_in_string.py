"""
567. Permutation in String | Medium | Sliding Window
Pattern: fixed-size sliding window + counting dicts (Valid Anagram check on every window)
Key: need = counts of s1; slide a len(s1) window over s2; s2[right] comes in, s2[right - len(s1)] goes out
Time O(n), Space O(1)   (each dict compare is at most 26 letters)
Watch: del the key when a count hits 0, or == fails; check the first window too; index vs letter in del
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        need = {}
        for letter in s1:
            if letter not in need:
                need[letter] = 1
            else:
                need[letter] += 1

        window = {}  # first window: s2[0 : len(s1)]
        for i in range(len(s1)):
            if s2[i] not in window:
                window[s2[i]] = 1
            else:
                window[s2[i]] += 1
        if window == need:
            return True

        for right in range(len(s1), len(s2)):
            out = right - len(s1)  # index falling off the front

            if s2[right] not in window:
                window[s2[right]] = 1
            else:
                window[s2[right]] += 1

            window[s2[out]] -= 1
            if window[s2[out]] == 0:
                del window[s2[out]]

            if window == need:
                return True

        return False
