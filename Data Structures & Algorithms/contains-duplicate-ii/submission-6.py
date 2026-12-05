class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set() #declare an empty window 
        left = 0 # left starts at 0

        for right in range(len(nums)):
            if right - left > k:
                # window is allowed to be less than or equal to k
                window.remove(nums[left])
                left += 1
            if nums[right] in window:
                return True
            window.add(nums[right])
        return False
