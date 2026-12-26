class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low1 = low2 = prices[0]
        profit1 = profit2 = 0
        for price in prices:
            low1 = min(low1, price)
            profit1 = max(profit1 , price - low1)
            low2 = min(low2, price-profit1)
            profit2 = max(profit2, price- low2)
        return profit2