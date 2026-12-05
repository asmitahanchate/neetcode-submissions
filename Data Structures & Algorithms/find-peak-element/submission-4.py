class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 1, len(nums)-2
        n = len(nums)

        # Edge cases
        if n == 1:
            return 0
        if n > 1 and nums[0] > nums[1]:
            return 0
        if n > 1 and nums[-1] > nums[-2]:
            return n - 1
        
        # Main loop
        while left <= right:
            mid = (left+right) // 2 
            prev = (mid-1) % n
            nxt = (mid+1) % n

            if nums[mid] > nums[prev] and nums[mid] > nums[nxt]:
                return mid
            elif nums[nxt] > nums[mid]:
                left = mid + 1
            else:
                right = mid - 1