class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = float('inf')
        profit = 0

        for price in prices:
            if (price < min):
                min = price
                continue
            if (price - min) > profit:
                profit = price - min
            
        return profit