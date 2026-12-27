"""
143. Reorder List | Medium | Linked List
Pattern: fast/slow to find the middle, reverse the second half, weave the two halves
Key: second = slow.next before slow.next = None; reverse from second; weave saving both next nodes first
Time O(n), Space O(1)
Watch: start the weave from prev (reversed head), not the old second; None, not NULL
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        # split the list in half
        slow = head
        fast = head
        while fast != None and fast.next != None:
            fast = fast.next.next
            slow = slow.next

        second = slow.next
        slow.next = None

        # reverse the second half
        prev = None
        cur = second
        while cur != None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        # weave: one node from each half in turn
        first = head
        second = prev
        while second != None:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
