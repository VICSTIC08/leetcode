"""
271. Encode and Decode Strings | Medium | Arrays & Hashing
Pattern: length prefix, each string becomes len + "#" + string
Key: while loop; i = start of the number, j = the "#"; word = s[j+1 : j+1+length]; next i = j + 1 + length
Time O(m), Space O(m + n)   (m = total characters)
Watch: i = ..., not i += ...
"""
from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0  # i = start of the length number
        while i < len(s):
            j = i  # j walks to the "#"
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            result.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return result
