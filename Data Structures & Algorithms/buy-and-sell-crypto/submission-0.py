class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        for i in range(len(prices)):
            val = prices[i]
            for j in range(i + 1, len(prices), 1):
                p = prices[j] - prices[i]
                profit = max(p, profit)

        return profit
        