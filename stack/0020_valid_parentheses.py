"""
20. Valid Parentheses | Easy | Stack
Pattern: stack, last in first out; each closing bracket must match the most recent open one
Key: opening -> push; closing -> stack empty or top isn't its partner = False, else pop; end -> valid only if empty
Time O(n), Space O(n)
Watch: compare stack[-1] with pairs[bracket] (its partner), not bracket itself; else lines up with the outer if
"""


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}  # closing -> opening

        for bracket in s:
            if bracket in pairs:  # closing
                if len(stack) == 0:
                    return False
                if pairs[bracket] != stack[-1]:
                    return False
                stack.pop()
            else:  # opening
                stack.append(bracket)

        return len(stack) == 0
