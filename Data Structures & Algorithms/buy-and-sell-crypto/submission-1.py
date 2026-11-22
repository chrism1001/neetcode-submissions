class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0

        i, j = 0, 1
        max_profit = 0
        while j < len(prices):
            if prices[j] < prices[i]:
                i = j
            else:
                current_profit = prices[j] - prices[i]
                max_profit = max(max_profit, current_profit)
            j += 1

        return max_profit
