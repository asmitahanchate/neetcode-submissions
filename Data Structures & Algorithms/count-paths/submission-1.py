class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Dyanmic programming Top down
        # m * n grid where we can go down or right
        # def memoization(r, c, cache):
        #     if r == m or c == n:
        #         return 0
        #     if cache[r][c] > 0:
        #         return cache[r][c]
        #     # We are at the last position
        #     if r == m-1 and c == n-1:
        #         return 1
        #     cache[r][c] = memoization(r+1,c, cache) + memoization(r,c+1, cache)
        #     return cache[r][c]
        # return memoization(0,0,[[0] * n for i in range(m)])
        # Time complecity - O(m*n)
        # Space complexity - O(m*n)

        # Dyanmic programming Bottom up

        prevRow = [0] * n
        for r in range(m-1, -1, -1):
            currRow = [0] * n
            currRow[n-1] = 1
            for c in range(n-2, -1, -1):
                currRow[c] = prevRow[c] + currRow[c+1]
            prevRow= currRow
        return prevRow[0]
        # Time complecity - O(m*n)
        # Space complexity - O(m*n)


