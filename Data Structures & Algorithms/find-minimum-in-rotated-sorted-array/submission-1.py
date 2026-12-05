class Solution:
    def findMin(self, nums: List[int]) -> int:
        # This is O(n) return min(nums)
        n = len(nums)
        # Rotation can be done between 1...n times 
        # if we find the rotation nums[rotation-1] is the answer
        # If the nums is rotated len(nums) times then first element is 1
        # Compare with the left most value because there's 2 portions
        # Left sorted portion which has numbers greater than the right sorted portion
        # The general idea is that after rotation left sorted portion will ALWAYS have bigger values
        # Unless its rotated len(nums) times then its a normal sorted array
        left = 0 
        right = len(nums) - 1
        result = nums[left]

        while left <=right:
            if nums[left] < nums[right]:
                result = min(result,  nums[left])
            mid = (left+right) // 2
            result = min(result, nums[mid])

            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1
        return result




            