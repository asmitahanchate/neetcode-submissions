class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # m * n grid where we can go down or right
        def memoization(r, c, cache):
            if r == m or c == n:
                return 0
            if cache[r][c] > 0:
                return cache[r][c]
            # We are at the last position
            if r == m-1 and c == n-1:
                return 1
            cache[r][c] = memoization(r+1,c, cache) + memoization(r,c+1, cache)
            return cache[r][c]
        return memoization(0,0,[[0] * n for i in range(m)])