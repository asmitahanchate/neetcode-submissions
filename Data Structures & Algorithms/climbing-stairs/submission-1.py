class Solution:
    def climbStairs(self, n: int) -> int:
        # Lets start with 0 steps. Now len(result) will be the count
        # result will be the sum of counts that will sum up to n
        # Base case (Recursion)

        # def dfs(i):
        #     if i > n: # If you overshoot, that is not a valid step
        #         return 0
        #     elif i == n: # If you exactly reach the top that is a valid way
        #         return 1 
        #     return dfs(i+1) + dfs(i +2)
        # return dfs(0)

        # Time complecity - O(2^n)
        # Space complexity - O(n)

        # Dyanmic programming top down
        def memoization(i, cache):
            if i > n:
                return 0
            if i == n:
                return 1
            if i not in cache:
                cache[i] = memoization(i+1, cache) + memoization(i+2, cache)
            return cache[i]
        return memoization(0, {})
        




        