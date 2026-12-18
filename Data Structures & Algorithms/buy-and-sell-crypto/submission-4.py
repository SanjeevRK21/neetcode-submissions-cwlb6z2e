class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        leastprice = prices[0]

        for i in prices:
            profit = max(profit, i - leastprice)
            leastprice = min(leastprice, i)

        return profit