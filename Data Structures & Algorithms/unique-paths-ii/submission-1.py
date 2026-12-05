class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])
         # Building the cache grid
         # Make everything an obstacle at first
        cache = [[-1]*cols for _ in range(rows)]
        # Dyanmic programming Top down
        def memoization(r,c,cache):
            if r == rows or c == cols or obstacleGrid[r][c] == 1:
                return 0 
            if cache[r][c] !=  -1:
                return cache[r][c]
            if r == rows-1 and c == cols-1:
                return 1
            
            cache[r][c] = memoization(r+1, c, cache) + memoization(r,c+1, cache)
            return cache[r][c]
        return memoization(0,0,cache)
        # Time complexity - O(n*m)
        # Space complexity - O(n*m)

        


       
        
