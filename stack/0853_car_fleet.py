"""
853. Car Fleet | Medium | Stack
Pattern: sort cars by position, turn each into its arrival time, monotonic stack of fleet times
Key: back to front: while this car's time >= the top (the car ahead is slower, so it's caught), pop; push time. Fleets = len(stack)
Time O(n log n), Space O(n)   (the sort dominates; the stack pass is O(n))
Watch: sort first with sorted(zip(position, speed)); while, not if (one car can swallow several fleets); a fleet moves at its slowest car
"""


class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        stack = []  # arrival times, one per fleet
        cars = sorted(zip(position, speed))  # back of the road -> front

        for pos, spd in cars:
            time = (target - pos) / spd
            while len(stack) != 0 and time >= stack[-1]:  # faster cars behind get stuck behind this one
                stack.pop()
            stack.append(time)

        return len(stack)
