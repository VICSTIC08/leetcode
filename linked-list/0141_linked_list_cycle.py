"""
141. Linked List Cycle | Easy | Linked List
Pattern: fast and slow pointers (slow moves 1, fast moves 2)
Key: in a cycle fast gains 1 node per step, so they must meet; no cycle -> fast hits the end
Time O(n), Space O(1)   (a set of seen nodes also works but is O(n) space)
Watch: loop while fast and fast.next (fast.next.next needs both); None, not NULL
"""


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = head
        fast = head
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        return False
