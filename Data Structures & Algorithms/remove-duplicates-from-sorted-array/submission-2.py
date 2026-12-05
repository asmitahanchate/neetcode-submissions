class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # left,right = 0,0
        # while right < len(nums):
        #     nums[left] = nums[right]
        #     while right < len(nums) and nums[right] == nums[left]:
        #         right += 1
        #     left += 1
        # return left 

        # Second way of doing it as the explnation said
        left, right = 1,1
        while right < len(nums):
            if nums[right] == nums[right-1]:
                right += 1
            else:
                nums[left] = nums[right]
                left += 1
                right += 1
        return left