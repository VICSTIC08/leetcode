"""
21. Merge Two Sorted Lists | Easy | Linked List
Pattern: dummy (sentinel) node + tail pointer
Key: attach the smaller front node to tail.next, move that list and tail forward; leftovers attach in one line
Time O(n + m), Space O(1)
Watch: loop while list1 and list2; move tail after every attach; return dummy.next
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        if list1:  # rest is already linked and sorted
            tail.next = list1
        else:
            tail.next = list2

        return dummy.next
