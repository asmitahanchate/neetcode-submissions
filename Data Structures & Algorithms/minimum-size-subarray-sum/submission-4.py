class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left, running_total = 0,0
        length = float("inf") #Assign this to some very big value

        for right in range(len(nums)):
            running_total += nums[right] # Running total is always total + that very num in array
            while running_total >= target: # If that is greater than the target then we calc the len
            # of the subarray
                length = min(right -left + 1, length)
                # Then we try to reduce values from the left to see if the total is still >= target
                running_total = running_total - nums[left]
                # We then increment the left pointer and have a new shorter length is above works
                left += 1
        return 0 if length == float("inf") else length


        