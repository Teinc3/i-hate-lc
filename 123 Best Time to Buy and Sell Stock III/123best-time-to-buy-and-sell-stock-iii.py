class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        h0 = r1 = h1 = r2 = float('-inf')

        for price in prices:
            r2 = max(r2, h1 + price)
            h1 = max(h1, r1 - price)
            r1 = max(r1, h0 + price)
            h0 = max(h0, -price)
        
        return max(r2, r1, 0)
