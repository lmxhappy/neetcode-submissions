class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = prices[0]

        maxP = 0
        for p in prices:
            if p < minPrice:
                minPrice = p
            
            maxP = max(maxP, p - minPrice)
            
        return maxP
        