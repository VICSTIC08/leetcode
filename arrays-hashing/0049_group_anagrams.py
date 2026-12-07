"""
49. Group Anagrams | Medium | Arrays & Hashing
Pattern: grouping dict {key: [words]}, key = "".join(sorted(word))
Time O(n * k log k), Space O(n * k)   (k = word length)
Watch: value is a list of words, not a count; sorted() gives a list, join it to use as a key
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}  # {sorted letters: list of words}
        for s in strs:
            key = "".join(sorted(s))
            if key not in groups:  # start a new group
                groups[key] = [s]
            else:  # group exists, add to it
                groups[key].append(s)
        return list(groups.values())
