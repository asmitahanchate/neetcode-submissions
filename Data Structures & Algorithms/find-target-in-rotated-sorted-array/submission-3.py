
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # First pass find the picot index
        # Pivot index will be the idx of the min element of this sorted array
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid  = (left+right) // 2
            if target == nums[mid]:
                return mid
        # Left sorted portion. To always check we check nums[left] <= nums[mid]
            if nums[left] <= nums[mid]:
                if target > nums[mid] or target < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1
        # Right sorted portion
            else:
                if target < nums[mid] or target > nums[right]:
                    right = mid - 1
                else:
                    left = mid + 1
        return - 1
                    
