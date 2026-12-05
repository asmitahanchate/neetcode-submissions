class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = float("-inf")
        currSum = 0

        for num in nums:
            currSum += num
            currSum = max(currSum,num)
            maxSum = max(maxSum,currSum)
        return maxSum 
        
        #Kadane's algorithm set it to 0 but you can't set it to 0
        # If all numbers are negative so compare currSum to num directly 