class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currentMax, currentMin = 0,0
        globalMax, globalMin = nums[0], nums[0]
        total = 0

        for n in nums:
            # The idea is that whatever is remaining is minimum sum
            currentMax = max(currentMax + n, n)
            currentMin = min(currentMin + n, n) 
            total += n
            globalMin = min(currentMin, globalMin)
            globalMax = max(currentMax, globalMax)
        return max(total - globalMin, globalMax) if globalMax > 0 else globalMax 
        # We did this in case all the numbers in the array were negative