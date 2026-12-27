"""
206. Reverse Linked List | Easy | Linked List
Pattern: three pointers (prev, cur, nxt) walking the list once
Key: save nxt = cur.next first, flip cur.next = prev, then move prev and cur up; return prev
Time O(n), Space O(1)
Watch: save the next node before flipping or the rest of the list is lost; don't name it next (built-in)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        cur = head
        while cur:
            nxt = cur.next  # save the rest of the list
            cur.next = prev  # flip the pointer backwards
            prev = cur
            cur = nxt
        return prev
