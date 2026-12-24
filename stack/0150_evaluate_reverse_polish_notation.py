"""
150. Evaluate Reverse Polish Notation | Medium | Stack
Pattern: stack of numbers; each operator pops the two most recent and pushes the result
Key: number -> push int(token); operator -> b = pop() (right), a = pop() (left), push a op b; answer = last item left
Time O(n), Space O(n)
Watch: pop b first (the right operand); check `token in "+-*/"`, not isdigit (negatives); int(a / b) truncates toward 0
"""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token in "+-/*":
                b = stack.pop()  # right operand
                a = stack.pop()  # left operand
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))  # truncate toward zero
            else:
                stack.append(int(token))

        return stack[-1]
