class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold = sold = float('-inf')

        for price in prices:
            sold = max(sold, hold + price)
            hold = max(hold, -price)
        
        return max(0, sold)
