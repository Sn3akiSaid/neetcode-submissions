class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minBuy = prices[0]
        # Go through prices
        for sell in prices:
            # Calculate the largest profit possible
            maxP = max(maxP, sell - minBuy)
            # Find the smallest price to buy
            minBuy = min(minBuy, sell)

        return maxP