class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums) - 1
        first, last = float("inf"), float("-inf")

        # First pass to find the first occurence
        while left <= right:
            mid = (right+left) // 2
            if target < nums[mid]:
                right = mid - 1
            elif target > nums[mid]:
                left = mid + 1
            elif target == nums[mid]:
                first = min(mid,first)
                right = mid - 1
            
        # Second pass to get the last occurence
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (right+left) // 2
            if target < nums[mid]:
                right = mid - 1
            elif target > nums[mid]:
                left = mid + 1
            elif target == nums[mid]:
                last = max(mid,first)
                left = mid + 1
            
        
        return [first,last] if first != float("inf") else [-1,-1]