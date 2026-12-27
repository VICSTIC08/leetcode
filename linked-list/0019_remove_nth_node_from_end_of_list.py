"""
19. Remove Nth Node From End of List | Medium | Linked List
Pattern: dummy node + two pointers n apart
Key: move right n ahead, then move both until right is None; left stops one before the target; left.next = left.next.next
Time O(n), Space O(1)
Watch: dummy = ListNode(0, head) (linked to the list) so deleting the head works; Python frees the skipped node
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        for c in range(n):
            right = right.next

        while right:
            right = right.next
            left = left.next

        left.next = left.next.next  # skip the target
        return dummy.next
