class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        currSum = 0
        length = float("inf")
        # len of subarray = roght-left + 1 as min as pssible
        for right in range(len(nums)):
            currSum += nums[right]
            while currSum >= target:
                length = min(right- left + 1, length)
                currSum -= nums[left]
                left += 1
        return 0 if length == float("inf") else length