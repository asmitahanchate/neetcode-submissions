class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        maxProfit = 0
        left, right = 0,0

        for right in range(len(prices)):
            profit = prices[right] - prices[left]
            while prices[left] > prices[right]:
                left += 1
            maxProfit = max(maxProfit, profit)
        return maxProfit

        # Time complexity - O(n)
        # Space complexity - O(1)

        