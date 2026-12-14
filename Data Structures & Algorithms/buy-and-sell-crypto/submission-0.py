class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy = prices[0]
        maxP = 0
        for i in range(len(prices)):
            current_price = prices[i]
            maxP = max(maxP,current_price - minBuy)
            minBuy = min(minBuy,current_price)
        return maxP
        