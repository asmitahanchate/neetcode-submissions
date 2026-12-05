class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit, left = 0,0
        currProfit = 0
        for right in range(len(prices)):
            if prices[left] < prices[right]:
                currProfit = prices[right] - prices[left]
                maxProfit = max (maxProfit,currProfit)
            else:
                left = right
        return maxProfit
                
                
