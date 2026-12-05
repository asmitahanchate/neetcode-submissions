class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # Bottom up

        n = len(coins)
        dp = [[0] * (amount+1) for _ in range(n+1)]
        for i in range(n + 1):
            # One way or empty subset also equals target ways
            dp[i][0] = 1
        for i in range(1,n+1):
            for j in range(amount+1):
                if coins[i-1] <= j:
                    # Include 
                    include = dp[i][j-coins[i-1]] 
                    exclude = dp[i-1][j]
                    dp[i][j] = include + exclude
                else:
                    dp[i][j] = dp[i-1][j]
        return dp[n][amount]
        