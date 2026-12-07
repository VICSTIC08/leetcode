"""
242. Valid Anagram | Easy | Arrays & Hashing
Pattern: counting dict {letter: count}, compare the two
Time O(n), Space O(1)   (26 letters max)
Watch: for ch in s gives letters; range(len(s)) gives indices
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        seen_s = {}
        for x in s:
            if x not in seen_s:
                seen_s[x] = 1
            else:
                seen_s[x] += 1

        seen_t = {}
        for x in t:
            if x not in seen_t:
                seen_t[x] = 1
            else:
                seen_t[x] += 1
        return seen_s == seen_t
