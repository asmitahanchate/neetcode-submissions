class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # Bottom up approach
        n = len(nums)
        # Here target is the difference
        # So s1-s2 = target and s1+s2 = sum(nums) hence 2s1= target+total
        total = sum(nums)
        if (total+target) % 2 != 0 or abs(target) >total:
            return 0
        t = (total+target) // 2
        dp = [[0] * (t+1) for i in range(n+1)]
        # Why? becuase when target is 0 and array size can be whatever]
        # Null subset will always count to 0 hence 1 way 
        for i in range(n+1):
            dp[i][0] = 1
        for i in range(1,n+1):
            # Not starting from 1 because not boolean
            for j in range(t+1):
                if nums[i-1] <= j:
                    # Num of ways so we count + otherwise knapsack has
                    # max and boolen has OR
                    dp[i][j] = dp[i-1][j-nums[i-1]] + dp[i-1][j] 
                else:
                    dp[i][j] = dp[i-1][j] 
        return dp[n][t]