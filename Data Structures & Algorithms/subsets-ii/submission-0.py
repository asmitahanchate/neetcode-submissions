class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        subsets = []
        # nums = nums.sort() This apparently sorts in place and returns None
        nums = sorted(nums)
        def helper(i, nums, result, subsets):
            # Base case 
            if i >= len(nums):
                result.append(subsets.copy())
                return  # We go back to function on hold
            # Decision to inlude nums[i]
            subsets.append(nums[i])
            helper(i + 1, nums, result, subsets)
            subsets.pop() # Backtracking step

            # Decision not to include nums[i]
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1 # Keep incrementing until numbers are the same
            helper(i + 1, nums, result, subsets)
        
        helper(0, nums, result, subsets)
        return result