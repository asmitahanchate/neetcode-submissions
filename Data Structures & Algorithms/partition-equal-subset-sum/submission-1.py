class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Mmeoized Top down solution
        target = sum(nums) // 2
        n = len(nums)
        memo = {}
        def knapsack(target,n):
            if n == 0:
                return False
            if target == 0:
                return True
            if (target,n) in memo:
                return memo[(target,n)]
            last = nums[n-1] # Because we are making n smaller everytime
            if last <= target:
                memo[(target,n)] = knapsack(target-nums[n-1], n-1) or knapsack(target,n-1)
            else:
                memo[(target,n)] = knapsack(target,n-1)
            return memo[(target,n)]

        return False if sum(nums) %2 != 0 else knapsack(target,n)

        # Time complexity - O(n)
        # Space complexity - O(n)