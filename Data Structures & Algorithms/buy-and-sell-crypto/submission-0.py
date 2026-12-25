class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        
        best = 0
        
        for p in prices:
            min_price = min(p, min_price)
            best = max(best, p - min_price)
        
        return best