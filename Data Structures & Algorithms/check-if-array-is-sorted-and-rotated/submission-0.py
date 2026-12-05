class Solution:
    def check(self, nums: List[int]) -> bool:
        drop = 0

        for i in range(1,len(nums)):
            if nums[i-1] > nums[i]:
                drop += 1
        if nums[-1] > nums[0]:
            drop += 1
        return drop <= 1
