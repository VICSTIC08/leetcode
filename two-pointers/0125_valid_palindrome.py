"""
125. Valid Palindrome | Easy | Two Pointers
Pattern: two pointers from both ends moving inward
Insight: left starts at 0, right at the end; skip anything that isn't a letter or digit, compare the rest
         lowercased; one mismatch means False, pointers meeting means True
Time: O(n), Space: O(1)   (each character is visited at most once; no cleaned copy of the string)
Other approaches: build a cleaned lowercase string and check cleaned == cleaned[::-1], O(n) time, O(n) space

Mistakes:
- first plan looped with `for every char`; the pointers move on their own, so it's while left < right
- had True / False flipped: False goes inside the loop at the first mismatch, True after the loop
- one pass tried to skip on both sides and compare at once; use if / elif / else so each pass does one thing
- first version did s = s.lower() at the top, which copies the string (O(n) space)
- needed `continue` after moving on a match, or the code fell through to a `return False`

Notes:
- while left < right covers odd (pointers meet) and even (pointers cross) lengths
- pointers don't always move together: junk moves only that side; a match moves both
- .isalnum() is True for letters and digits; .lower() makes 'A' == 'a'
- check the mismatch first, then move both: nothing is left below for a match to fall into
- continue = jump to the next pass of the loop, skipping everything below it
- passing one example ("aba") isn't proof; "abba" exposed the missing continue
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            else:  # both are letters or digits: compare
                if s[left].lower() != s[right].lower():
                    return False
                left += 1
                right -= 1
        return True
