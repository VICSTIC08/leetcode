"""
125. Valid Palindrome | Easy | Two Pointers
Pattern: pointers from both ends; skip non-alnum, compare lowercased
Time O(n), Space O(1)
Watch: while left < right, not for; if / elif / else so each pass does one thing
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
