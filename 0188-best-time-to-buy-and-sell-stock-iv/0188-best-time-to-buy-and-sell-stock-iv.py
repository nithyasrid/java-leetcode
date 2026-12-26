class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        low = [prices[0]]*(k+1) 
        profit = [0]*(k+1)
        for price in prices:
            for i in range(1,k+1):
                low[i] = min(low[i],price - profit[i-1])
                profit[i] = max(profit[i], price - low[i])
        return profit[k]