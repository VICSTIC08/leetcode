"""
22. Generate Parentheses | Medium | Stack (recursion / backtracking)
Pattern: build the string one character at a time with a function that calls itself
Key: add "(" if open < n; add ")" if close < open; save when len == 2n. Each call tries each choice once (if, not while)
Time O(4^n / sqrt(n)), Space O(n) recursion depth (plus the output)
Watch: pass current + "(" (the grown string), not current; call build("", 0, 0) to start
"""


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []

        def build(current, open_bracket, close_bracket):
            if len(current) == 2 * n:  # finished
                result.append(current)
                return

            if open_bracket < n:
                build(current + "(", open_bracket + 1, close_bracket)

            if close_bracket < open_bracket:  # a ")" needs an unclosed "(" before it
                build(current + ")", open_bracket, close_bracket + 1)

        build("", 0, 0)
        return result
