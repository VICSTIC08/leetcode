"""
155. Min Stack | Medium | Stack
Pattern: two stacks moving together; stack_min[i] = smallest value from the bottom up to level i
Key: push -> append value, and append min(value, stack_min[-1]) to stack_min; pop -> pop both; getMin -> stack_min[-1]
Time O(1) per method, Space O(n)
Watch: self. on every attribute; always append to stack_min (never overwrite), so both lists stay the same length
"""


class MinStack:

    def __init__(self):
        self.stack = []
        self.stack_min = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if len(self.stack_min) == 0 or value < self.stack_min[-1]:
            self.stack_min.append(value)  # new min
        else:
            self.stack_min.append(self.stack_min[-1])  # min unchanged, repeat it

    def pop(self) -> None:
        self.stack.pop()
        self.stack_min.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack_min[-1]
