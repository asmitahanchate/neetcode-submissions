class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Finding the min or pivot
        n = len(nums)
        left, right = 0, len(nums) -1 
        while left <= right:
            mid = (left+right) // 2
            # Min is less than prev and next both
            prev = (mid-1) % n
            nxt = (mid+1) % n
            if nums[mid] < nums[prev] and nums[mid] < nums[nxt]:
                return nums[mid]
            # If this is not the case go towards unsorted portion
            elif nums[left] > nums[mid]:
                #Left is unsorted
                right = mid - 1
            elif nums[right] < nums[mid]:
                # Right is unsorted
                left = mid + 1 
            else:
                right = mid - 1
        return nums[0]