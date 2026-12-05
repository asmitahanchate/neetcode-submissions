class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        
        # Bottom up approach
        n = len(stones)
        total = sum(stones)
        min_diff = float("inf")
        dp = [[False] * (total+1) for i in range(n+1)]

        for i in range(n+1):
            dp[i][0] = True
        def subsetsum(n,total,dp):
            if n == 0:
                return False
            if total == 0:
                return True
            for i in range(1,n+1):
                for j in range(1,total+1):
                    if stones[i-1] <= j:
                        # To include or not to include
                        dp[i][j] = dp[i-1][j-stones[i-1]] or dp[i-1][j]
                    else:
                        dp[i][j] = dp[i-1][j]
            return dp[n][:(total//2)+1]
        last_row = subsetsum(n,total,dp)
        for idx,if_true in enumerate(last_row):
            if if_true:
                min_diff = min(min_diff,total-2*idx)
        return min_diff
