class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        left = 0
        maxSum = 0
        currentSum = 0 

        for right in range(len(nums)):
            if nums[right] == 1:
                currentSum += 1
            else:
                left = right
                currentSum = 0
            maxSum = max(currentSum,maxSum)
        return maxSum
        