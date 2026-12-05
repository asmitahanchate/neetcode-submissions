class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # all approaches on Github
        # Bottom up

        n = len(coins)
        dp = [[float("inf")] * (amount + 1) for _ in range(n+1)]
        # Count and not number of ways so j runs from 0. In this one we also fill the second row 
        for i in range(n+1):
            dp[i][0] = 0
        
        for i in range(1,n+1):
            for j in range(amount+1):
                # Exclude the coin
                dp[i][j] = dp[i-1][j]
                if coins[i-1] <= j:
                    # To include or not to include
                    # If not included then ele is processed n-1
                    dp[i][j] = min(dp[i][j],1+dp[i][j-coins[i-1]])
        ans =  dp[n][amount]
        return -1 if ans == float('inf') else ans
