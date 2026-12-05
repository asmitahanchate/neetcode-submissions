class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        
        # Bottom up approach
        # n = len(stones)
        # total = sum(stones)
        # min_diff = float("inf")
        # dp = [[False] * (total+1) for i in range(n+1)]

        # for i in range(n+1):
        #     dp[i][0] = True
        # def subsetsum(n,total,dp):
        #     if n == 0:
        #         return False
        #     if total == 0:
        #         return True
        #     for i in range(1,n+1):
        #         for j in range(1,total+1):
        #             if stones[i-1] <= j:
        #                 # To include or not to include
        #                 dp[i][j] = dp[i-1][j-stones[i-1]] or dp[i-1][j]
        #             else:
        #                 dp[i][j] = dp[i-1][j]
        #     return dp[n][:(total//2)+1]
        # last_row = subsetsum(n,total,dp)
        # for idx,if_true in enumerate(last_row):
        #     if if_true:
        #         min_diff = min(min_diff,total-2*idx)
        # return min_diff

        # Time complexity - O(n*total) for going through the grid we built
        # Space complexity - O(n*total) for building the grid

        # Top down
        total = sum(stones)
        capacity = sum(stones)// 2
        n = len(stones)
        cache = [[-1] * (capacity+1) for i in range(n+1)]
        min_diff = float("inf")

        def knapsack(n,capacity):
            if capacity == 0 or n == 0:
                return 0
            if cache[n][capacity] != -1:
                return cache[n][capacity]
            # We process from the end of the array
            if stones[n-1] <= capacity:
                # To include or not to include
                # if we include then 
                cache[n][capacity] = max(stones[n-1] + knapsack(n-1,capacity-stones[n-1]), knapsack(n-1,capacity))
            else:
                cache[n][capacity] = knapsack(n-1,capacity)
            return cache[n][capacity]
        best = knapsack(n,capacity)
        return (total - best*2)


        