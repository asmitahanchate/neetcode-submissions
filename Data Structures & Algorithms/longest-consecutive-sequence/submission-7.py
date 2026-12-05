class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Two pointer or maybe sliding window solution
        nums = sorted(set(nums))
        if len(nums) == 1:
            return 1
        left = 0
        curr = 1
        maxlen = 0

        for right in range(1, len(nums)):
            if nums[right] == nums[right-1] +1:
                curr += 1
            else:
                curr = 1
                left = right
            maxlen = max(maxlen, curr)
        return maxlen
        