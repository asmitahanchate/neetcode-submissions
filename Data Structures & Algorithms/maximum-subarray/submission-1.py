class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's algorithm 
        currentSum = 0
        maxSum = nums[0]

        for n in nums:
            currentSum = max(currentSum + n, n)
            maxSum = max(maxSum,currentSum)
        return maxSum