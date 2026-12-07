"""
121. Best Time to Buy and Sell Stock | Easy | Sliding Window
Pattern: sliding window, buy = left, sell = right, both only move forward
Key: cheaper price -> buy jumps to sell; otherwise check the profit; sell moves every pass
Time O(n), Space O(1)
Watch: one loop, not two; sell += 1 every pass, outside the if/else (no continue)
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = 0
        sell = 1
        best = 0

        while sell < len(prices):
            if prices[sell] <= prices[buy]:  # cheaper day to buy
                buy = sell
            else:
                profit = prices[sell] - prices[buy]
                if profit > best:
                    best = profit
            sell += 1
        return best
