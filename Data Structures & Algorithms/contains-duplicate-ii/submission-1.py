from collections import Counter
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        left = 0

        for right in range(len(nums)):
            if right - left > k:  #This cannot exceed the window size
                window.remove(nums[left]) # If this happens that means left shifts and window changes
                left += 1
            if nums[right] in window:
                return True
            window.add(nums[right]) # Keep adding whatever is on the right pointer to the set
            # Hash set ensure there's no duplicates inside so if you see it that means its a dupe
        return False
            