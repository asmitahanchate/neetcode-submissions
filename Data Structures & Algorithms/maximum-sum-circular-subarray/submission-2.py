class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        
        # Instead of going into an actual circular array think of
        # Min subarray which automatically when subtracted from 
        # sum(nums) gives you the maxSubarray
        # The only edge case is when the entire array is negative
        # Then you just take the largest out of them and that's max sum
        maxSum,minSum = nums[0], nums[0]
        currMax, currMin = 0,0

        for num in nums:
            currMax = max (currMax+num, num)
            currMin = min(currMin+num, num)
            maxSum = max(maxSum,currMax)
            minSum = min(minSum,currMin)
        return max(maxSum, sum(nums)-minSum) if maxSum > 0 else maxSum