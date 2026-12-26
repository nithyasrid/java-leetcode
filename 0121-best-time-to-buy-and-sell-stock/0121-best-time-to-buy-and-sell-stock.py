class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low =prices[0]
        profit =0
        for price in prices:
            low = min(low, price)
            profit = max(profit , price - low )
        return profit 