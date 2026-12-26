class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:
        low = [prices[0]] * (k+1)
        high = [prices[0]]*(k+1)
        profit = [0] *(k+1)
        for price in prices:
            for i in range(k,0 , -1):
                profit[i] = max(profit[i],price- low[i],high[i] - price)
                low[i] = min(low[i], price - profit[i-1])
                high[i] = max(high[i] , price + profit[i-1])
                
        return profit[k]
        