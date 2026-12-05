class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        # Brute Force - O(n)
        if target in nums:
            return True
        else:
            return False
