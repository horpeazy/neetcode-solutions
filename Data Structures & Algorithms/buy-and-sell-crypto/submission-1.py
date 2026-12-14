class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r, profit = 0, 1, 0

        while l < r and r < len(prices):
            p = prices[r] - prices[l]
            profit = max(profit, p)

            if prices[r] < prices[l]:
                l = r
            
            r += 1

        return profit

        