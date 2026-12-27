"""
2. Add Two Numbers | Medium | Linked List
Pattern: column addition digit by digit + dummy node (don't convert to whole numbers)
Key: total = v1 + v2 + carry; write total % 10, carry = total // 10; loop while l1 or l2 or carry
Time O(max(m, n)), Space O(max(m, n)) for the new list
Watch: a finished list counts as 0 (v1 = l1.val if l1 else 0); only move a list if it exists; move tail; return dummy.next
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0
        dummy = ListNode()
        tail = dummy
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v1 + v2 + carry
            digit = total % 10
            carry = total // 10

            tail.next = ListNode(digit)
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            tail = tail.next

        return dummy.next
