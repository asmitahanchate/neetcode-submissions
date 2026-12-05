class Solution:
    def maxProfit(self, prices: List[int]) -> int:

    # Sliding window approach
        left = 0 
        right = 1
        currProfit= 0
        minPrice = min(prices)
        maxProfit = 0

        while right < len(prices):
            if prices[left] < prices[right]:
                currentProfit = prices[right] - prices[left]
                maxProfit = max(maxProfit, currentProfit)
            else:
                left = right
            right += 1
        return maxProfit