class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        # Why dynamic problem?
         # Top down
        dp = {}
        def dfs(i):
            if i == len(days):
                # 0 cost for o days
                return 0
            if i in dp:
                return dp[i]
            dp[i] = float("inf")
            # Let j start with idx 0
            j = i
            for cost,duration in zip(costs,[1,7,30]):
                while j < len(days) and days[j] < days[i] + duration:
                    j += 1
                dp[i] = min(dp[i],cost + dfs(j))
            return dp[i]
        return dfs(0)

        # Time complexity - O(n)