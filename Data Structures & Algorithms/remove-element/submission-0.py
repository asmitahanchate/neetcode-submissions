class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for n in nums:
            if n != val:
                nums[k] = n # Overwriting in place
                k += 1 # Count the number of times you overwrote things
        return k
