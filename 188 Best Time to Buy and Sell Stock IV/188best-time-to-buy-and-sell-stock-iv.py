class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        hold = [float('-inf')] * k # h_0-h_k-1
        rest = [float('-inf')] * (k+1) # r_0-r_k
        rest[0] = 0
        
        for i, price in enumerate(prices):
            for j in range(min(k - 1, i), -1, -1):
                # r2 = max(r2, h1 + price)
                # h1 = max(h1, r1 - price)
                rest[j+1] = max(rest[j+1], hold[j] + price)
                hold[j] = max(hold[j], rest[j] - price)
        
        return max(rest)
