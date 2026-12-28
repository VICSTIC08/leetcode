"""
287. Find the Duplicate Number | Medium | Linked List
Pattern: treat each value as an arrow to an index (i -> nums[i]); the duplicate is where the cycle starts (Floyd)
Key: step 1 fast/slow until they meet; step 2 reset slow2 to 0, move both one jump, they meet at the duplicate
Time O(n), Space O(1)   (a set works too but is O(n) space, which the problem bans)
Watch: while True + break (both start at 0); step 2 compares indices (slow != slow2), not nums[...]
"""


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = 0
        fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:  # somewhere inside the loop
                break

        slow2 = 0
        while slow2 != slow:  # meet at the loop's entrance = duplicate
            slow = nums[slow]
            slow2 = nums[slow2]
        return slow
