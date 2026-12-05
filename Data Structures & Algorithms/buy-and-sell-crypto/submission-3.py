class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Sliding window approach
        left = 0
        maxProfitPrice = 0
        currentProfit = 0

        for right in range(len(prices)):
            if prices[left] > prices[right]:
                left = right
            else:
                currentProfit = prices[right] - prices[left]
                maxProfitPrice = max(maxProfitPrice, currentProfit)
        return maxProfitPrice