class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        length = float("inf")
        left = 0
        currSum = 0

        for right in range(len(nums)):
            currSum += nums[right]
            while currSum >= target:
                length = min(length, right-left + 1)
                currSum -= nums[left]
                left += 1 # Shift the left pointer
        return length if length != float("inf") else 0




        