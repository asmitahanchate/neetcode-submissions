class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Binary search practice 
        left, right = 0, len(nums) -1
        while left <= right:
            mid = (left+right) // 2
            if nums[mid] < target:
                #Target somewhere on the right
                left = mid + 1
            elif nums[mid] > target:
                # Target somehwere on the left 
                right = mid - 1
            else:
                return mid
        return -1

        # Time complexity O(logn)
        # Space complexity O(1)