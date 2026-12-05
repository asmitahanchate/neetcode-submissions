class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # O(1) space so can't have a Counter 
        # The challenge is to not modify nums
        # How do we not have a set 
        seen = set()
        for n in nums:
            if n in seen:
                return n 
            seen.add(n)
        