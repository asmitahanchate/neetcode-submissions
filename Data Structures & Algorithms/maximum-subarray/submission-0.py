class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currentSum = 0
        maxSum = nums[0]
        
        # Kadane's algorithm
        for n in nums:
            currentSum = max(currentSum, 0) #If the sum ever becomes negative we reset it back to 0
            currentSum += n
            maxSum = max(maxSum,currentSum)
        return maxSum