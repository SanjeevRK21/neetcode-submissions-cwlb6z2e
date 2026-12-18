class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            high = 0
            for j in range(i+1, len(prices)):
                high = max(high, prices[j])
            profit = max(profit, high-prices[i])

        return profit